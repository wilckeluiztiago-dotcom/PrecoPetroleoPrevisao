"""
Módulo: deteccao_outliers.py
Autor: Luiz Tiago Wilcke
Descrição: Identifica anomalias utilizando Z-Score e Intervalo Interquartil (IQR).
"""

import numpy as np
import pandas as pd

class DetectorOutliers:
    
    @staticmethod
    def metodo_zscore(serie, threshold=3):
        """Detecta outliers baseados no desvio padrão (Z > 3)."""
        media = np.mean(serie)
        desvio = np.std(serie)
        z_scores = (serie - media) / desvio
        outliers = serie[np.abs(z_scores) > threshold]
        return outliers

    @staticmethod
    def metodo_iqr(serie):
        """Detecta outliers usando IQR (Boxplot rule)."""
        q1 = serie.quantile(0.25)
        q3 = serie.quantile(0.75)
        iqr = q3 - q1
        limite_inferior = q1 - 1.5 * iqr
        limite_superior = q3 + 1.5 * iqr
        
        outliers = serie[(serie < limite_inferior) | (serie > limite_superior)]
        return outliers, limite_inferior, limite_superior
