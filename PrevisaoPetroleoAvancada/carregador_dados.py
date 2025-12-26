"""
Módulo: carregador_dados.py
Autor: Luiz Tiago Wilcke
Descrição: Responsável por baixar e salvar dados históricos de preços do petróleo.
"""

import yfinance as yf
import pandas as pd
from configuracao import Configuracao

class CarregadorDados:
    
    def __init__(self):
        self.tickers = {
            'Brent': Configuracao.TICKER_BRENT,
            'WTI': Configuracao.TICKER_WTI
        }
        
    def buscar_dados_online(self):
        """
        Baixa dados do Yahoo Finance para os tickers configurados.
        Retorna um dicionário de DataFrames.
        """
        dados = {}
        print(f"Iniciando download de dados de {Configuracao.DATA_INICIO} até {Configuracao.DATA_FIM}...")
        
        for nome, ticker in self.tickers.items():
            try:
                df = yf.download(ticker, start=Configuracao.DATA_INICIO, end=Configuracao.DATA_FIM, progress=False)
                if df.empty:
                    print(f"AVISO: Nenhum dado encontrado para {nome} ({ticker}).")
                else:
                    print(f"Dados baixados para {nome}: {len(df)} registros.")
                    # Manter apenas Colunas Relevantes e renomear
                    if 'Adj Close' in df.columns:
                         df = df[['Adj Close', 'Open', 'High', 'Low', 'Volume']]
                         df.columns = ['Fechamento', 'Abertura', 'Alta', 'Baixa', 'Volume']
                    elif 'Close' in df.columns:
                         df = df[['Close', 'Open', 'High', 'Low', 'Volume']]
                         df.columns = ['Fechamento', 'Abertura', 'Alta', 'Baixa', 'Volume']
                    
                    dados[nome] = df
            except Exception as e:
                print(f"ERRO ao baixar {nome}: {e}")
                
        return dados

if __name__ == "__main__":
    carregador = CarregadorDados()
    dados = carregador.buscar_dados_online()
    print("Teste de carregamento concluído.")
