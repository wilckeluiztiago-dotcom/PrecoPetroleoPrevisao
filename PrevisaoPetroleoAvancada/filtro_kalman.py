"""
Módulo: filtro_kalman.py
Autor: Luiz Tiago Wilcke
Descrição: Wrapper simplificado para aplicação de suavização via Filtro de Kalman.
         Utiliza a implementação robusta do statsmodels.
"""

from statsmodels.tsa.statespace.kalman_filter import KalmanFilter
import numpy as np
import pandas as pd

class FiltroKalmanCustom:
    
    @staticmethod
    def suavizar_serie(serie):
        """Aplica suavização básica usando um modelo de nível local."""
        # Configuração simplificada para local level model
        # y_t = alpha_t + epsilon_t
        # alpha_t+1 = alpha_t + eta_t
        
        # Como statsmodels estrutural é melhor, usaremos uma implementação manual simples 
        # para fins didáticos deste módulo, ou wrapper de um modelo strutural.
        
        # Aqui, vamos criar um filtro simples para demonstrar o conceito
        n = len(serie)
        x = np.array(serie)
        
        # Inicialização
        # Estado (nível)
        alpha = np.zeros(n)
        alpha[0] = x[0]
        # Variância do erro de estimação
        P = np.zeros(n)
        P[0] = 1.0
        
        # Parâmetros (assumidos ou estimados)
        Q = 0.001 # Variância do processo
        R = 0.1   # Variância da medição (ruído)
        
        for t in range(1, n):
            # 1. Previsão
            alpha_pred = alpha[t-1]
            P_pred = P[t-1] + Q
            
            # 2. Atualização
            K = P_pred / (P_pred + R) # Ganho de Kalman
            alpha[t] = alpha_pred + K * (x[t] - alpha_pred)
            P[t] = (1 - K) * P_pred
            
        return pd.Series(alpha, index=serie.index)
