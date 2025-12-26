"""
Módulo: estatistica_descritiva.py
Autor: Luiz Tiago Wilcke
Descrição: Calcula métricas estatísticas detalhadas como curtose, assimetria e Jarque-Bera.
"""

import scipy.stats as stats
import pandas as pd

class EstatisticaDescritiva:
    
    @staticmethod
    def gerar_resumo(serie):
        """Calcula estatísticas descritivas completas."""
        desc = serie.describe()
        assimetria = serie.skew()
        curtose = serie.kurtosis()
        
        # Teste de Normalidade (Jarque-Bera)
        jb_stat, jb_p_value = stats.jarque_bera(serie)
        
        resumo_extra = pd.Series({
            'Assimetria (Skewness)': assimetria,
            'Curtose (Kurtosis)': curtose,
            'Jarque-Bera Stat': jb_stat,
            'Jarque-Bera P-valor': jb_p_value
        })
        
        return pd.concat([desc, resumo_extra])
        
    @staticmethod
    def imprimir_resumo(serie, nome="Série"):
        resumo = EstatisticaDescritiva.gerar_resumo(serie)
        print(f"\n--- Estatística Descritiva: {nome} ---")
        print(resumo)
