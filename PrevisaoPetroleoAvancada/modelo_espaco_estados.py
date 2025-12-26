"""
Módulo: modelo_espaco_estados.py
Autor: Luiz Tiago Wilcke
Descrição: Implementa modelo de Componentes Não Observados (Unobserved Components Model - UCM).
         Separa tendência estocástica e ciclo.
"""

from statsmodels.tsa.statespace.structural import UnobservedComponents
import matplotlib.pyplot as plt
from configuracao import Configuracao
import os

class ModeloEspacoEstados:
    
    def __init__(self, nivel='local linear trend', ciclo=True):
        self.nivel = nivel
        self.ciclo = ciclo
        self.modelo_fit = None
        
    def treinar(self, serie):
        print("Treinando Modelo de Espaço de Estados (UCM)...")
        modelo = UnobservedComponents(serie, level=self.nivel, cycle=self.ciclo)
        self.modelo_fit = modelo.fit(disp=False)
        return self.modelo_fit
    
    def plotar_componentes(self, nome="UCM"):
        fig = self.modelo_fit.plot_components(figsize=Configuracao.FIG_SIZE_LARGE)
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'componentes_{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
        print(f"Componentes UCM salvos em: {caminho}")

    def prever(self, passos=30):
        return self.modelo_fit.forecast(steps=passos)
