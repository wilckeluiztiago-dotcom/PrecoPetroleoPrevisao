"""
Módulo: analise_espectral.py
Autor: Luiz Tiago Wilcke
Descrição: Realiza análise no domínio da frequência utilizando Transformada Rápida de Fourier (FFT).
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq
from configuracao import Configuracao
import os

class AnalisadorEspectral:
    
    @staticmethod
    def analisar_frequencia(serie, amostragem=1.0):
        """
        Executa FFT e plota o espectro de potência.
        amostragem: intervalo de tempo entre amostras (1 dia = 1.0)
        """
        N = len(serie)
        yf = fft(serie.values)
        xf = fftfreq(N, amostragem)[:N//2]
        
        # Amplitude da magnitude
        magnitude = 2.0/N * np.abs(yf[0:N//2])
        
        plt.figure(figsize=Configuracao.FIG_SIZE_MEDIUM)
        plt.plot(xf, magnitude)
        plt.title('Espectro de Frequência (FFT)')
        plt.xlabel('Frequência (ciclos/dia)')
        plt.ylabel('Magnitude')
        plt.grid(True)
        
        caminho = os.path.join(Configuracao.IMAGES_DIR, 'analise_espectral_fft.png')
        plt.savefig(caminho, dpi=Configuracao.DPI)
        plt.close()
        print(f"Gráfico espectral salvo em: {caminho}")
        
        return xf, magnitude
