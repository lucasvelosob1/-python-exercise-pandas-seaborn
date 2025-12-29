import os
import time
import json
import random
from datetime import datetime
from sys import argv

import requests
import pandas as pd
import seaborn as sns

# 1. Extração
URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4392/dados'

try:
    response = requests.get(url=URL)
    response.raise_for_status()
except requests.HTTPError as exc:
    print("Dado não encontrado, continuando.")
    cdi = None
except Exception as exc:
    print("Erro, parando a execução.")
    raise exc
else:
    dado = json.loads(response.text)[-1]['valor']

for _ in range(0, 10):
    data_e_hora = datetime.now()
    data = data_e_hora.strftime('%Y/%m/%d')
    hora = data_e_hora.strftime('%H:%M:%S')

    cdi = float(dado) + (random.random() - 0.5)

    if os.path.exists('./taxa-cdi.csv') == False:
        with open(file='./taxa-cdi.csv', mode='w', encoding='utf8') as fp:
            fp.write('data,hora,taxa\n')

    with open(file='./taxa-cdi.csv', mode='a', encoding='utf8') as fp:
        fp.write(f'{data},{hora},{cdi}\n')

    time.sleep(1)

print("Extração concluída com sucesso.")

# 2. Visualização
df = pd.read_csv('./taxa-cdi.csv')

grafico = sns.lineplot(x=df['hora'], y=df['taxa'])
_ = grafico.set_xticklabels(labels=df['hora'], rotation=90)
grafico.get_figure().savefig(f"{argv[1]}.png")

print(f"Gráfico {argv[1]}.png gerado com sucesso.")
