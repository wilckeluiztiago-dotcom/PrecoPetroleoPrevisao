"""
Módulo: visualizacao.py
Autor: Luiz Tiago Wilcke
Descrição: Gera todos os gráficos complexos do sistema.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from configuracao import Configuracao
import os

class Visualizador:
    
    def __init__(self):
        plt.style.use(Configuracao.STYLE_PLOT)
        
    def plotar_comparacao_modelos(self, teste, resultados_dict, nome="comparacao_modelos"):
        """Plota previsões de múltiplos modelos contra os dados reais."""
        plt.figure(figsize=Configuracao.FIG_SIZE_LARGE)
        
        plt.plot(teste.index, teste, label='Real (Teste)', color='black', linewidth=2)
        
        cores = ['red', 'blue', 'green', 'orange', 'purple']
        for i, (modelo_nome, previsao) in enumerate(resultados_dict.items()):
            cor = cores[i % len(cores)]
            plt.plot(teste.index, previsao, label=modelo_nome, linestyle='--', color=cor)
            
        plt.title('Comparação de Modelos de Previsão')
        plt.xlabel('Data')
        plt.ylabel('Preço (USD)')
        plt.legend()
        plt.grid(True)
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
        print(f"Gráfico salvo: {caminho}")

    def plotar_retornos(self, df):
        plt.figure(figsize=Configuracao.FIG_SIZE_MEDIUM)
        plt.plot(df.index, df['Retorno_Log'], label='Retorno Log', alpha=0.7)
        plt.title('Retornos Logarítmicos Diários')
        plt.legend()
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, 'retornos_log.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()

    def plotar_histograma_retornos(self, df):
        plt.figure(figsize=Configuracao.FIG_SIZE_MEDIUM)
        sns.histplot(df['Retorno_Log'], kde=True, bins=50)
        plt.title('Distribuição dos Retornos')
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, 'hist_retornos.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
        
    def plotar_heatmap_correlacao(self, df):
        """Heatmap de correlação entre variáveis (Open, High, Low, Close, Volume)."""
        plt.figure(figsize=(8, 6))
        sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
        plt.title('Matriz de Correlação')
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, 'heatmap_corr.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()

    def plotar_fan_chart(self, historico, previsao, desvio, nome="fan_chart"):
        """Gráfico de leque (probabilístico)."""
        plt.figure(figsize=Configuracao.FIG_SIZE_LARGE)
        
        # Histórico recente
        hist_recente = historico.iloc[-100:]
        plt.plot(hist_recente.index, hist_recente, color='black', label='Histórico')
        
        # Previsão Média
        plt.plot(previsao.index, previsao, color='red', label='Previsão Central')
        
        # Intervalos de Confiança (Fan)
        alphas = [0.1, 0.2, 0.3, 0.4, 0.5]
        for a in alphas:
            fator = 1.0 / a # Simplificação visual
            upper = previsao + desvio * fator * 0.5 # Apenas ilustrativo da dispersão
            lower = previsao - desvio * fator * 0.5
            plt.fill_between(previsao.index, lower, upper, color='red', alpha=0.1)
            
        plt.title(f'Previsão Probabilística (Fan Chart) - {nome}')
        plt.legend()
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
