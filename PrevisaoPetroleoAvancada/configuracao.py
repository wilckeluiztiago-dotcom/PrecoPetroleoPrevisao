"""
Módulo: configuracao.py
Autor: Luiz Tiago Wilcke
Descrição: Define parâmetros globais e configurações do sistema de previsão de petróleo.
"""

import os

class Configuracao:
    # Configurações de Dados
    TICKER_BRENT = 'BZ=F'
    TICKER_WTI = 'CL=F'
    DATA_INICIO = '2010-01-01'
    DATA_FIM = '2025-12-31' # Ajustar para data atual ou futura
    
    # Configurações de Modelagem
    JANELA_PREVISAO = 30 # Dias para prever à frente
    TEST_SIZE = 0.2
    SEED = 42
    
    # Configurações Wavelet
    WAVELET_FAMILY = 'db4' # Daubechies 4
    WAVELET_LEVEL = 4
    
    # Configurações Gráficas
    STYLE_PLOT = 'seaborn-v0_8-darkgrid'
    FIG_SIZE_LARGE = (14, 8)
    FIG_SIZE_MEDIUM = (10, 6)
    DPI = 300
    
    # Caminhos
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    OUTPUT_DIR = os.path.join(BASE_DIR, 'resultados')
    IMAGES_DIR = os.path.join(OUTPUT_DIR, 'graficos')
    LOGS_DIR = os.path.join(OUTPUT_DIR, 'logs')
    
    @staticmethod
    def setup_directories():
        """Cria diretórios necessários se não existirem."""
        os.makedirs(Configuracao.IMAGES_DIR, exist_ok=True)
        os.makedirs(Configuracao.LOGS_DIR, exist_ok=True)
