# Sistema Avançado de Previsão de Preço do Petróleo

**Autor**: Luiz Tiago Wilcke

## Visão Geral
Este é um sistema complexo e modular desenvolvido em Python para prever o preço do barril de petróleo (Brent e WTI). O sistema utiliza uma abordagem estatística avançada denominada **"Decomposição Espectro-Temporal Híbrida"**, que combina múltiplas técnicas sofisticadas para capturar diferentes dinâmicas do mercado.

## Metodologia Híbrida
O método principal (`metodo_hibrido_avancado.py`) integra:
1.  **Decomposição Wavelet (MODWT)**: Separação multiescala de tendência e ruído.
2.  **Espaço de Estados (UCM)**: Modelagem estrutural da tendência de longo prazo.
3.  **ARIMA-GARCH**: Captura de dinâmica linear e volatilidade condicional nos componentes de alta frequência.
4.  **Simulação de Monte Carlo**: Geração de cenários probabilísticos para análise de risco.
5.  **Regressão Quantílica**: Estimação de intervalos de confiança robustos.

## Estrutura do Sistema
O projeto é composto por aproximadamente 20 módulos organizados funcionalmente:

### Dados e Infraestrutura
*   `configuracao.py`: Parâmetros globais.
*   `carregador_dados.py`: Extração automática via `yfinance`.
*   `processamento_dados.py`: ETL e cálculo de retornos.

### Análise Estatística
*   `testes_estacionariedade.py`: Testes ADF, KPSS.
*   `deteccao_outliers.py`: Métodos Z-Score e IQR.
*   `estatistica_descritiva.py`: Curtose, Assimetria, Jarque-Bera.
*   `analise_exploratoria.py`: ACF, PACF, Decomposição Sazonal.
*   `analise_espectral.py`: Transformada de Fourier (FFT).

### Modelagem
*   `decomposicao_wavelet.py`: Transformada Wavelet Discreta.
*   `modelo_arima.py`: Benchmark linear.
*   `modelo_sarima.py`: Benchmark sazonal.
*   `modelo_garch.py`: Modelagem de volatilidade.
*   `modelo_espaco_estados.py`: Componentes não observados.
*   `filtro_kalman.py`: Suavização de séries.
*   `regressao_quantilica.py`: Análise de risco/cauda.
*   `simulacao_monte_carlo.py`: Simulação estocástica.

### Avaliação e Saída
*   `metricas_erro.py`: RMSE, MAE, MAPE.
*   `visualizacao.py`: Geração de gráficos de alta qualidade.
*   `relatorio_gerador.py`: Logs e relatórios textuais.
*   `principal.py`: Orquestrador da execução.

## Instalação e Execução

### Pré-requisitos
*   Python 3.8+
*   Bibliotecas: `yfinance`, `arch`, `PyWavelets`, `statsmodels`, `seaborn`, `pandas`, `numpy`, `matplotlib`.

### Como rodar
1.  Instale as dependências:
    ```bash
    pip install yfinance arch PyWavelets statsmodels seaborn pandas_datareader
    ```
2.  Execute o script principal:
    ```bash
    python principal.py
    ```
3.  Verifique os resultados na pasta `resultados/`:
    *   `graficos/`: Contém todos os PNGs gerados.
    *   `Relatorio_Previsao_Oleo.txt`: Métricas e resumo estatístico.

---
© 2025 Luiz Tiago Wilcke. Todos os direitos reservados.
