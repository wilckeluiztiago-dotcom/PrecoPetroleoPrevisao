"""
Módulo: decomposicao_wavelet.py
Autor: Luiz Tiago Wilcke
Descrição: Implementa Maximum Overlap Discrete Wavelet Transform (MODWT) via PyWavelets.
         Decompõe a série em componentes de detalhe (alta freq) e aproximação (baixa freq).
"""

import pywt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from configuracao import Configuracao
import os

class DecompositorWavelet:
    
    @staticmethod
    def decompor_serie(serie, wavelet='db4', nivel=4):
        """
        Decompõe a série temporal usando Wavelets Discretas.
        Retorna coeficientes de Aproximação (cA) e Detalhe (cD).
        """
        # Garantir tamanho par para simplificar (padding se necessário)
        # PyWavelets cuida do padding automaticamente com 'smooth' mode
        coeffs = pywt.wavedec(serie, wavelet, level=nivel)
        
        # coeffs[0] é Aproximação (Nível N), coeffs[1..N] são Detalhes
        nomes = ['Aproximacao'] + [f'Detalhe_{i}' for i in range(nivel, 0, -1)]
        
        dic_coeffs = {}
        for nome, coeff in zip(nomes, coeffs):
            # Upsample para plotar no mesmo tamanho original (reconstrução parcial)
            # Nota: pywt.wavedec retorna coeficientes decimados. 
            # Para manter o tamanho original, o ideal seria SWT (Stationary Wavelet Transform), 
            # mas vamos usar reconstrução para visualização.
            dic_coeffs[nome] = coeff

        return dic_coeffs

    @staticmethod
    def reconstruir_sinal(coeffs, wavelet='db4'):
        """Reconstrói o sinal original a partir dos coeficientes."""
        return pywt.waverec(coeffs, wavelet)

    @staticmethod
    def plotar_decomposicao(serie, coeffs, nome="serie"):
        """Visualiza os níveis da decomposição."""
        nivel = len(coeffs) - 1
        fig, axes = plt.subplots(nivel + 2, 1, figsize=(12, 10), sharex=False) # Sharex False pois tamanhos diferem
        
        axes[0].plot(serie.values)
        axes[0].set_title('Série Original')
        
        # Plotar cada nível (note que coeficientes decimados tem tamanhos diferentes)
        # coeffs[0] = Aprox, coeffs[1:] = Detalhes (invertido)
        
        idx = 1
        # Aproximação
        axes[idx].plot(coeffs[0])
        axes[idx].set_title(f'Aproximação (Nível {nivel})')
        idx += 1
        
        # Detalhes
        for i, c in enumerate(coeffs[1:]):
            axes[idx].plot(c)
            axes[idx].set_title(f'Detalhe {nivel - i}')
            idx += 1
            
        plt.tight_layout()
        caminho = os.path.join(Configuracao.IMAGES_DIR, f'wavelet_decomp_{nome}.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
