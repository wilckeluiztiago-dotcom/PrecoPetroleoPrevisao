"""
Módulo: relatorio_gerador.py
Autor: Luiz Tiago Wilcke
Descrição: Gera um relatório numérico detalhado em TXT.
"""

import os
from configuracao import Configuracao

class GeradorRelatorio:
    
    def __init__(self):
        self.linhas = []
        
    def adicionar_titulo(self, texto):
        self.linhas.append("\n" + "="*50)
        self.linhas.append(f" {texto.upper()} ")
        self.linhas.append("="*50 + "\n")
        
    def adicionar_texto(self, texto):
        self.linhas.append(texto)
        
    def adicionar_metricas(self, nome_modelo, metricas):
        self.linhas.append(f"\n--- Performance: {nome_modelo} ---")
        for k, v in metricas.items():
            self.linhas.append(f"{k}: {v:.4f}")
            
    def salvar_arquivo(self, nome="relatorio_final.txt"):
        caminho = os.path.join(Configuracao.OUTPUT_DIR, nome)
        with open(caminho, 'w', encoding='utf-8') as f:
            f.write("\n".join(self.linhas))
        print(f"Relatório salvo em: {caminho}")
