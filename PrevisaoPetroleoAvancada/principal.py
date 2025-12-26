"""
Módulo: principal.py
Autor: Luiz Tiago Wilcke
Descrição: Script de orquestração principal. Conecta todos os módulos.
"""

# Config e Dados
from configuracao import Configuracao
from carregador_dados import CarregadorDados
from processamento_dados import ProcessadorDados

# Análise
from testes_estacionariedade import TestadorEstacionariedade
from deteccao_outliers import DetectorOutliers
from analise_exploratoria import AnalisadorExploratorio
from estatistica_descritiva import EstatisticaDescritiva
from analise_espectral import AnalisadorEspectral

# Modelos
from modelo_arima import ModeloARIMA
from modelo_sarima import ModeloSARIMA
from modelo_garch import ModeloGARCH
from metodo_hibrido_avancado import MetodoHibridoAvancado

# Visualização e Métricas
from metricas_erro import CalculadoraMetricas
from visualizacao import Visualizador
from relatorio_gerador import GeradorRelatorio

import pandas as pd
import warnings

def main():
    warnings.filterwarnings("ignore")
    Configuracao.setup_directories()
    relatorio = GeradorRelatorio()
    relatorio.adicionar_titulo("Sistema Avançado de Previsão de Petróleo")
    
    # 1. Carregamento
    print(">>> 1. Carregando Dados...")
    carregador = CarregadorDados()
    dados_dict = carregador.buscar_dados_online()
    
    if not dados_dict:
        print("Erro crítico: Sem dados.")
        return

    # Focar no Brent para análise principal
    df_brent = dados_dict.get('Brent')
    if df_brent is None:
        print("Dados do Brent falharam.")
        return
        
    # 2. Processamento
    print(">>> 2. Processando Dados...")
    df_clean = ProcessadorDados.limpar_dados(df_brent)
    df_proc = ProcessadorDados.calcular_retornos(df_clean)
    
    treino, teste = ProcessadorDados.dividir_treino_teste(df_proc['Fechamento'])
    
    # 3. Análise Estatística Preliminar
    print(">>> 3. Executando Análise Estatística...")
    TestadorEstacionariedade.relatorio_completo(df_proc['Retorno_Log'], "Retorno Log Brent")
    EstatisticaDescritiva.imprimir_resumo(df_proc['Retorno_Log'], "Retorno Log Brent")
    
    # Gráficos de Análise
    analisador = AnalisadorExploratorio()
    analisador.plotar_acf_pacf(df_proc['Retorno_Log'].dropna(), nome="retorno_log_brent")
    analisador.decomposicao_classica(df_proc['Fechamento'], periodo=252)
    
    vis = Visualizador()
    vis.plotar_retornos(df_proc)
    vis.plotar_histograma_retornos(df_proc)
    vis.plotar_heatmap_correlacao(df_proc)
    
    AnalisadorEspectral.analisar_frequencia(df_proc['Fechamento'])

    # 4. Modelagem e Previsão (Benchmark e Avançado)
    print(">>> 4. Executando Modelos de Previsão...")
    horizonte = len(teste)
    # Limitar horizonte para teste visual se for muito grande
    if horizonte > 100:
        horizonte = 30
        teste = teste.iloc[:30]
    
    resultados_previsao = {}
    
    # Modelo Benchmark: ARIMA
    try:
        modelo_arima = ModeloARIMA(ordem=(5,1,0))
        modelo_arima.treinar(treino)
        prev_arima = modelo_arima.prever(passos=horizonte)
        # Realign index
        prev_arima = pd.Series(prev_arima.values, index=teste.index)
        resultados_previsao['ARIMA'] = prev_arima
        
        metricas_arima = CalculadoraMetricas.calcular_todos(teste, prev_arima)
        relatorio.adicionar_metricas("ARIMA(5,1,0)", metricas_arima)
        print(f"ARIMA RMSE: {metricas_arima['RMSE']:.4f}")
    except Exception as e:
        print(f"Erro ARIMA: {e}")

    # Modelo Avançado Híbrido
    try:
        hibrido = MetodoHibridoAvancado()
        # O método híbrido espera prever o futuro desconhecido, aqui vamos fingir que o futuro é o 'teste'
        # Passando 'treino' como histórico conhecido
        prev_hibrida = hibrido.executar_previsao(treino, horizonte=horizonte)
        
        # Ajuste de index
        prev_hibrida.index = teste.index
        resultados_previsao['Híbrido Avançado'] = prev_hibrida
        
        metricas_hibrido = CalculadoraMetricas.calcular_todos(teste, prev_hibrida)
        relatorio.adicionar_metricas("Híbrido (Wavelet+UCM+GARCH)", metricas_hibrido)
        print(f"Híbrido RMSE: {metricas_hibrido['RMSE']:.4f}")
        
    except Exception as e:
        print(f"Erro Método Híbrido: {e}")
        import traceback
        traceback.print_exc()

    # 5. Visualização Final e Relatório
    print(">>> 5. Gerando Resultados Finais...")
    vis.plotar_comparacao_modelos(teste, resultados_previsao)
    
    relatorio.salvar_arquivo("Relatorio_Previsao_Oleo.txt")
    print("\nProcesso Concluído com Sucesso!")

if __name__ == "__main__":
    main()
