"""
Módulo: processamento_dados.py
Autor: Luiz Tiago Wilcke
Descrição: Realiza limpeza, imputação e transformações iniciais nos dados (retornos log).
"""

import pandas as pd
import numpy as np

class ProcessadorDados:
    
    @staticmethod
    def limpar_dados(df):
        """Remove valores nulos e garante a frequência."""
        df_clean = df.copy()
        df_clean = df_clean.dropna()
        # Preencher dias faltantes (frequência de dias úteis) se necessário, 
        # mas yfinance já vem indexado por data. Vamos apenas forward fill se houver buracos pequenos.
        df_clean = df_clean.asfreq('B') # Business Day
        df_clean = df_clean.ffill()
        return df_clean

    @staticmethod
    def calcular_retornos(df):
        """Adiciona colunas de Retorno Simples e Retorno Logarítmico."""
        df_proc = df.copy()
        df_proc['Retorno_Simples'] = df_proc['Fechamento'].pct_change()
        df_proc['Retorno_Log'] = np.log(df_proc['Fechamento'] / df_proc['Fechamento'].shift(1))
        df_proc['Volatilidade_Movel_21'] = df_proc['Retorno_Log'].rolling(window=21).std() * np.sqrt(252) # Anualizada
        df_proc.dropna(inplace=True)
        return df_proc

    @staticmethod
    def dividir_treino_teste(df, test_size=0.2):
        """Divide temporalmente em treino e teste."""
        split_idx = int(len(df) * (1 - test_size))
        treino = df.iloc[:split_idx]
        teste = df.iloc[split_idx:]
        return treino, teste
