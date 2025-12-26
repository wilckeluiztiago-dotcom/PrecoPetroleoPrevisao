"""
Módulo: modelo_garch.py
Autor: Luiz Tiago Wilcke
Descrição: Modela a volatilidade condicional usando GARCH(1,1).
"""

from arch import arch_model
import matplotlib.pyplot as plt
from configuracao import Configuracao
import os

class ModeloGARCH:
    
    def __init__(self, p=1, q=1):
        self.p = p
        self.q = q
        self.modelo_fit = None
        
    def treinar(self, retornos):
        # Multiplicar por 100 melhora convergência do GARCH
        print(f"Treinando GARCH({self.p},{self.q}) nos retornos...")
        retornos_scaled = retornos * 100
        modelo = arch_model(retornos_scaled, vol='Garch', p=self.p, q=self.q)
        self.modelo_fit = modelo.fit(disp='off')
        print(self.modelo_fit.summary())
        return self.modelo_fit
        
    def prever_volatilidade(self, horizonte=30):
        previsao = self.modelo_fit.forecast(horizon=horizon)
        # Retornar volatilidade prevista (raiz da variância)
        return previsao.variance.values[-1, :] ** 0.5
