# Este script é para ser executado linha por linha em um terminal Python interativo.
# Para iniciar o terminal, digite `python` ou `ipython` no seu terminal.

# 1. Importar as bibliotecas necessárias
import requests
import pandas as pd

# 2. Fazer a requisição para a API
url = 'https://api.rawg.io/api/games?key=a8d881fe00b74040a74b8959e7cefc54'
response = requests.get(url)
data = response.json()

# 3. Verificar se a requisição foi bem sucedida e carregar os dados em um DataFrame
if response.status_code == 200:
    games = data['results']
    df = pd.DataFrame(games)
    print("DataFrame criado com sucesso. Aqui estão as primeiras 5 linhas:")
    print(df.head())
else:
    print(f"Erro na requisição: {response.status_code}")

# 4. Selecionar e preparar as colunas de interesse
df_use = df[["name","released","ratings_count"]].copy()
df_use["released"] = pd.to_datetime(df_use["released"], errors="coerce")
df_use["year"] = df_use["released"].dt.year
print("\nDataFrame após a seleção e preparação das colunas:")
print(df_use.head())

# 5. Mostrar as informações do DataFrame final
print("\nInformações do DataFrame final:")
df_use.info()

# 6. Mostrar estatísticas descritivas
print("\nEstatísticas descritivas:")
print(df_use.describe())
