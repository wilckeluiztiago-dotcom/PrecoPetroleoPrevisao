"""
Módulo: simulacao_monte_carlo.py
Autor: Luiz Tiago Wilcke
Descrição: Gera múltiplos cenários futuros baseados na deriva e volatilidade histórica.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from configuracao import Configuracao
import os

class SimuladorMonteCarlo:
    
    @staticmethod
    def simular(preco_atual, retorno_medio_diario, vol_diaria, dias=30, simulacoes=1000):
        """Simulação de Movimento Browniano Geométrico."""
        dt = 1 # passo de 1 dia
        simulation_df = pd.DataFrame()
        
        # Matriz de choques aleatórios: [dias, simulacoes]
        shocks = np.random.normal(0, 1, (dias, simulacoes))
        
        # Caminhos de preço
        price_paths = np.zeros((dias + 1, simulacoes))
        price_paths[0] = preco_atual
        
        for t in range(1, dias + 1):
            # S_t = S_{t-1} * exp( (mu - 0.5*sigma^2)*dt + sigma*sqrt(dt)*Z )
            drift = (retorno_medio_diario - 0.5 * vol_diaria**2) * dt
            diffusion = vol_diaria * np.sqrt(dt) * shocks[t-1]
            price_paths[t] = price_paths[t-1] * np.exp(drift + diffusion)
            
        return price_paths

    @staticmethod
    def plotar_simulacao(price_paths, nome='MonteCarlo'):
        plt.figure(figsize=Configuracao.FIG_SIZE_MEDIUM)
        plt.plot(price_paths[:, :50], alpha=0.3, color='blue', linewidth=1) # Plotar apenas 50
        plt.plot(price_paths.mean(axis=1), color='red', linewidth=3, label='Média')
        plt.title(f'Simulação Monte Carlo (50 cenários + Média) - {nome}')
        plt.grid(True)
        plt.legend()
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'simulacao_{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
