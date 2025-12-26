"""
Módulo: modelo_sarima.py
Autor: Luiz Tiago Wilcke
Descrição: Ajusta modelo SARIMA (Sazonal).
"""

from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.pyplot as plt
from configuracao import Configuracao
import os

class ModeloSARIMA:
    
    def __init__(self, order=(1, 1, 1), seasonal_order=(1, 1, 1, 5)):
        self.order = order
        self.seasonal_order = seasonal_order
        self.modelo_fit = None
        
    def treinar(self, serie):
        print(f"Treinando SARIMA{self.order}x{self.seasonal_order}...")
        modelo = SARIMAX(serie, order=self.order, seasonal_order=self.seasonal_order)
        self.modelo_fit = modelo.fit(disp=False)
        return self.modelo_fit
    
    def prever(self, passos=30):
        return self.modelo_fit.forecast(steps=passos)
