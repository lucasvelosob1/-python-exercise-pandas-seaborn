# Análise de Dados de Videogames com Pandas e Seaborn

Este projeto demonstra como usar as bibliotecas Python Pandas e Seaborn para buscar, processar e visualizar dados de videogames da API RAWG.

## Descrição

O projeto é dividido em duas partes, conforme solicitado:

1.  **Análise Interativa no Terminal:** Um script com comandos para serem executados passo a passo em um terminal Python, permitindo a exploração interativa dos dados.
2.  **Script de Automação:** Um script que automatiza todo o processo de busca, processamento e geração de um gráfico de dispersão, salvando o resultado em um arquivo de imagem.

## Tecnologias Utilizadas

*   Python 3
*   requests
*   pandas
*   seaborn
*   matplotlib

## Como Utilizar

### 1. Análise Interativa no Terminal

O arquivo `analise_terminal.py` contém os comandos para uma análise de dados passo a passo.

**Instruções:**

1.  Abra um terminal Python interativo (digitando `python` ou `ipython` no seu terminal).
2.  Copie e cole cada comando do arquivo `analise_terminal.py` no terminal Python para ver o resultado de cada etapa.

### 2. Geração Automatizada do Gráfico

O script `gerar_grafico.py` automatiza o processo de análise e gera um gráfico de dispersão.

**Instruções:**

1.  Certifique-se de ter as bibliotecas necessárias instaladas:
    ```bash
    pip install requests pandas seaborn matplotlib
    ```
2.  Execute o script no seu terminal:
    ```bash
    python gerar_grafico.py
    ```
3.  Após a execução, um arquivo de imagem chamado `grafico_dispersao.png` será criado no mesmo diretório, contendo o gráfico de dispersão da relação entre o número de avaliações e o ano de lançamento dos jogos.
