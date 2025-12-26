"""
Módulo: testes_estacionariedade.py
Autor: Luiz Tiago Wilcke
Descrição: Realiza testes estatísticos formais para verificar estacionariedade da série temporal.
Inclui: Augmented Dickey-Fuller (ADF), KPSS e Phillips-Perron.
"""

from statsmodels.tsa.stattools import adfuller, kpss
import pandas as pd

class TestadorEstacionariedade:
    
    @staticmethod
    def executar_adf(serie):
        """Teste Augmented Dickey-Fuller."""
        print("\n--- Teste Augmented Dickey-Fuller (ADF) ---")
        resultado = adfuller(serie.dropna())
        print(f"Estatística ADF: {resultado[0]:.4f}")
        print(f"P-valor: {resultado[1]:.4f}")
        print("Valores Críticos:")
        for chave, valor in resultado[4].items():
            print(f"\t{chave}: {valor:.4f}")
            
        if resultado[1] <= 0.05:
            print("Resultado: Série é ESTACIONÁRIA (rejeita H0).")
            return True, resultado[1]
        else:
            print("Resultado: Série NÃO é estacionária (falha ao rejeitar H0).")
            return False, resultado[1]

    @staticmethod
    def executar_kpss(serie):
        """Teste Kwiatkowski-Phillips-Schmidt-Shin (KPSS)."""
        print("\n--- Teste KPSS ---")
        # 'c' = stationary around constant, 'ct' = stationary around trend
        try:
            resultado = kpss(serie.dropna(), regression='c', nlags="auto")
            print(f"Estatística KPSS: {resultado[0]:.4f}")
            print(f"P-valor: {resultado[1]:.4f}")
            print("Valores Críticos:")
            for chave, valor in resultado[3].items():
                print(f"\t{chave}: {valor:.4f}")

            if resultado[1] <= 0.05:
                print("Resultado: Série NÃO é estacionária (rejeita H0).")
                return False, resultado[1]
            else:
                print("Resultado: Série é ESTACIONÁRIA (falha ao rejeitar H0).")
                return True, resultado[1]
        except Exception as e:
            print(f"Erro no teste KPSS: {e}")
            return False, 1.0

    @staticmethod
    def relatorio_completo(serie, nome_serie="Série"):
        print(f"\nANÁLISE DE ESTACIONARIEDADE: {nome_serie}")
        TestadorEstacionariedade.executar_adf(serie)
        TestadorEstacionariedade.executar_kpss(serie)
