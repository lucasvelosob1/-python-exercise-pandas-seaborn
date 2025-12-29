import requests
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def gerar_grafico_dispersao():
    """
    Busca dados de jogos da API RAWG, processa-os e gera um gráfico de dispersão
    mostrando a relação entre o número de avaliações e o ano de lançamento.
    O gráfico é salvo como 'grafico_dispersao.png'.
    """
    sns.set_theme(style="dark")
    url = 'https://api.rawg.io/api/games?key=a8d881fe00b74040a74b8959e7cefc54'
    data = None

    print("Buscando dados da API RAWG...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print("Dados obtidos com sucesso.")
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar dados da API: {e}")
        return

    print("Processando os dados...")
    try:
        games = data['results']
        df = pd.DataFrame(games)

        df_use = df[["name", "released", "ratings_count"]].copy()
        df_use["released"] = pd.to_datetime(df_use["released"], errors="coerce")
        df_use["year"] = df_use["released"].dt.year

        # Remove jogos sem data de lançamento para evitar erros no gráfico
        df_use.dropna(subset=['year'], inplace=True)
        df_use['year'] = df_use['year'].astype(int)
        print("Dados processados com sucesso.")
    except (KeyError, TypeError) as e:
        print(f"Erro ao processar os dados: {e}")
        return

    print("Gerando o gráfico...")
    plt.figure(figsize=(12, 8))

    ax = sns.scatterplot(
        data=df_use,
        x="ratings_count",
        y="year",
        hue="year",  # Adiciona cor baseada no ano
        palette="viridis",
        size="ratings_count",  # Tamanho baseado na contagem de avaliações
        sizes=(20, 200),
        legend=False
    )

    for _, row in df_use.iterrows():
        ax.text(
            row["ratings_count"],
            row["year"],
            row["name"],
            fontsize=8,
            alpha=0.8
        )

    plt.xlabel("Quantidade de Avaliações")
    plt.ylabel("Ano de Lançamento")
    plt.title("Relação entre Avaliações e Ano de Lançamento dos Jogos")
    plt.grid(True)

    try:
        plt.savefig('grafico_dispersao.png')
        print("Gráfico salvo com sucesso como 'grafico_dispersao.png'")
    except Exception as e:
        print(f"Erro ao salvar o gráfico: {e}")

if __name__ == "__main__":
    gerar_grafico_dispersao()
