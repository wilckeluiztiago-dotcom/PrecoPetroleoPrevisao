"""
Módulo: analise_exploratoria.py
Autor: Luiz Tiago Wilcke
Descrição: Gera gráficos de autocorrelação (ACF/PACF) e decomposição sazonal simples.
"""

import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.seasonal import seasonal_decompose
from configuracao import Configuracao
import os

class AnalisadorExploratorio:
    
    @staticmethod
    def plotar_acf_pacf(serie, lags=40, nome="serie"):
        """Plota Funções de Autocorrelação e Autocorrelação Parcial."""
        fig, ax = plt.subplots(2, 1, figsize=Configuracao.FIG_SIZE_MEDIUM)
        
        plot_acf(serie, lags=lags, ax=ax[0], title=f'Autocorrelação (ACF) - {nome}')
        plot_pacf(serie, lags=lags, ax=ax[1], title=f'Autocorrelação Parcial (PACF) - {nome}')
        
        plt.tight_layout()
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'acf_pacf_{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
        print(f"Gráfico ACF/PACF salvo em: {caminho}")

    @staticmethod
    def decomposicao_classica(serie, periodo=252):
        """Realiza decomposição aditiva clássica da série temporal."""
        try:
            res = seasonal_decompose(serie, model='additive', period=periodo)
            
            fig = res.plot()
            fig.set_size_inches(Configuracao.FIG_SIZE_LARGE)
            
            caminho = os.path.join(Configuracao.IMAGES_DIR, 'decomposicao_classica.png')
            fig.savefig(caminho, dpi=Configuracao.DPI)
            plt.close()
            print(f"Gráfico de decomposição salvo em: {caminho}")
            return res
        except Exception as e:
            print(f"Erro na decomposição clássica: {e}")
            return None
