"""
Módulo: modelo_arima.py
Autor: Luiz Tiago Wilcke
Descrição: Ajusta e prevê usando modelo ARIMA (AutoRegressive Integrated Moving Average).
"""

from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
from configuracao import Configuracao
import os

class ModeloARIMA:
    
    def __init__(self, ordem=(1, 1, 1)):
        self.ordem = ordem
        self.modelo_fit = None
        
    def treinar(self, serie):
        print(f"Treinando ARIMA{self.ordem}...")
        modelo = ARIMA(serie, order=self.ordem)
        self.modelo_fit = modelo.fit()
        print(self.modelo_fit.summary())
        return self.modelo_fit
    
    def prever(self, passos=30):
        if not self.modelo_fit:
            raise Exception("Modelo não treinado.")
        previsoes = self.modelo_fit.forecast(steps=passos)
        return previsoes

    def plotar_previsao(self, treino, teste, previsao, nome="ARIMA"):
        plt.figure(figsize=Configuracao.FIG_SIZE_MEDIUM)
        plt.plot(treino.index[-100:], treino[-100:], label='Treino')
        plt.plot(teste.index, teste, label='Teste (Real)')
        plt.plot(teste.index, previsao, label='Previsão', color='red', linestyle='--')
        plt.title(f'Previsão {nome} vs Real')
        plt.legend()
        plt.grid(True)
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'previsao_{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
