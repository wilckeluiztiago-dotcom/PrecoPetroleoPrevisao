"""
Módulo: regressao_quantilica.py
Autor: Luiz Tiago Wilcke
Descrição: Realiza regressão quantílica para estimar intervalos de confiança (VaR).
"""

import statsmodels.formula.api as smf
import pandas as pd
import numpy as np

class RegressaoQuantilica:
    
    @staticmethod
    def estimar_intervalos(df, target='Fechamento', quantis=[0.05, 0.5, 0.95]):
        """
        Calcula regressão quantílica usando o tempo como variável explicativa (trend).
        df deve ter indice temporal datetime.
        """
        df_work = df.copy()
        df_work['t'] = np.arange(len(df_work))
        
        form = f"{target} ~ t"
        resultados = {}
        
        for q in quantis:
            mod = smf.quantreg(form, df_work)
            res = mod.fit(q=q)
            resultados[f'q{int(q*100)}'] = res.predict(df_work)
            
        df_res = pd.DataFrame(resultados, index=df.index)
        return df_res
