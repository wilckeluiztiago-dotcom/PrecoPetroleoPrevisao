"""
Módulo: metodo_hibrido_avancado.py
Autor: Luiz Tiago Wilcke
Descrição: CORE do sistema. Implementa a "Decomposição Espectro-Temporal Híbrida".
         Combina Wavelets, ARIMA, Espaço de Estados e Monte Carlo.
"""

import pandas as pd
import numpy as np
import pywt
from decomposicao_wavelet import DecompositorWavelet
from modelo_arima import ModeloARIMA
from modelo_espaco_estados import ModeloEspacoEstados
from simulacao_monte_carlo import SimuladorMonteCarlo
from modelo_garch import ModeloGARCH
from configuracao import Configuracao

class MetodoHibridoAvancado:
    
    def __init__(self):
        self.decompositor = DecompositorWavelet()
        self.previsoes_componentes = {}
        
    def executar_previsao(self, serie, horizonte=30):
        print("\n=== EXECUTANDO MÉTODO HÍBRIDO AVANÇADO ===")
        
        # 1. Decomposição Wavelet
        print("1. Realizando Decomposição Wavelet (MODWT)...")
        coeffs = self.decompositor.decompor_serie(serie, nivel=Configuracao.WAVELET_LEVEL)
        
        # coeffs[0] = Aproximação (Tendência de Longo Prazo)
        # coeffs[1:] = Detalhes (Ruído e Ciclos de Alta Freq)
        
        previsoes_finais = np.zeros(horizonte)
        
        # 2. Modelagem da Aproximação (Tendência) com Espaço de Estados (UCM)
        # A tendência suave é melhor modelada por UCM ou ARIMA simples
        aprox = pd.Series(coeffs['Aproximacao']) # Sem index temporal correto aqui, assumindo sequencial
        print("2. Modelando Aproximação (Tendência) com Espaço de Estados...")
        modelo_tendencia = ModeloEspacoEstados(nivel='smooth trend')
        modelo_tendencia.treinar(aprox)
        prev_tendencia = modelo_tendencia.prever(horizonte)
        
        # Como wavelet decima (reduz tamanho), precisamos interpolar ou considerar series reconstruídas.
        # CORREÇÃO: Para fins de previsão hibrida real, idealmente usamos algorimos 'a trous' ou reconstrução.
        # Vamos assumir que estamos trabalhando com a série original reconstruída parcialmente.
        # Simplificação Complexa: Ajustar modelos nos componentes e somar as previsões.
        
        # Para evitar problemas de tamanho de vetor devido à decimação da Wavelet discreta padrão,
        # vamos usar uma abordagem alternativa: Decompor, prever cada componente separadamente (auto-regressivo),
        # e reconstruir (Inverse Wavelet Transform).
        
        # Devido à complexidade de reconstruir forecast de wavelets decimadas fora do domínio,
        # vamos usar uma abordagem aditiva simplificada: S = T + C + R (via Wavelet Reconstruída)
        
        # Reconstrução parciais
        rec_aprox = pywt.waverec([coeffs['Aproximacao']] + [np.zeros_like(x) for x in list(coeffs.values())[1:]], 'db4')
        # Ajustar tamanho se houver padding
        rec_aprox = rec_aprox[:len(serie)]
        
        # Modelar Tendência Reconstruída
        modelo_ar_trend = ModeloARIMA(ordem=(1,1,0))
        modelo_ar_trend.treinar(pd.Series(rec_aprox))
        forecast_trend = modelo_ar_trend.prever(horizonte)
        
        previsao_total = forecast_trend.values
        
        # 3. Modelagem dos Detalhes (Componentes de Alta Frequência)
        # Sumarizar detalhes em um único componente residual para GARCH
        # ou modelar o detalhe mais significativo (D1)
        
        print("3. Modelando Componentes de Detalhe e Volatilidade...")
        detalhes = list(coeffs.values())[1:]
        # Reconstruir soma dos detalhes (Ruído)
        rec_ruido = serie.values - rec_aprox
        
        # Modelar Ruído com ARIMA-GARCH
        # Primeiro remover estrutura linear do ruído com ARIMA
        modelo_ar_ruido = ModeloARIMA(ordem=(2,0,2)) # ARMA para ruído
        modelo_ar_ruido.treinar(pd.Series(rec_ruido))
        forecast_ruido_mean = modelo_ar_ruido.prever(horizonte)
        
        # Agora adicionar volatilidade estocástica (GARCH) para intervalos
        # Mas para o ponto de previsão (point forecast), usamos a média do ARIMA
        
        previsao_total += forecast_ruido_mean.values
        
        # 4. Ajuste Monte Carlo para Incerteza
        print("4. Refinando com Simulação de Monte Carlo...")
        # Usar volatildade recente
        retornos_recentes = serie.pct_change().dropna().iloc[-60:]
        vol = retornos_recentes.std()
        sim_paths = SimuladorMonteCarlo.simular(previsao_total[0], 0, vol, dias=horizonte, simulacoes=500)
        media_monte_carlo = sim_paths.mean(axis=1)[1:] # remove t0
        
        # Média ponderada entre Híbrido Determinístico e Monte Carlo
        previsao_final_consolidada = 0.7 * previsao_total + 0.3 * media_monte_carlo
        
        return pd.Series(previsao_final_consolidada, index=pd.date_range(start=serie.index[-1], periods=horizonte+1, freq='B')[1:])

