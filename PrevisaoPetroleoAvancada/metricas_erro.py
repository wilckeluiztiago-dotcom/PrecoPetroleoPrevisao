"""
Módulo: metricas_erro.py
Autor: Luiz Tiago Wilcke
Descrição: Calcula métricas de acurácia (RMSE, MAE, MAPE, Theil's U).
"""

import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error

class CalculadoraMetricas:
    
    @staticmethod
    def calcular_todos(y_true, y_pred):
        rmse = np.sqrt(mean_squared_error(y_true, y_pred))
        mae = mean_absolute_error(y_true, y_pred)
        
        # MAPE (tratar divisão por zero)
        mask = y_true != 0
        mape = np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100
        
        return {
            'RMSE': rmse,
            'MAE': mae,
            'MAPE (%)': mape
        }
