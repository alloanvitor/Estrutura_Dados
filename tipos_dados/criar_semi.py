#DADOS SEMI ESTRUTURADOS
#JSON

import pandas as pd

dados_jason = {
    "Nome": ["Ana", "Carlos", "Jessica", "Rodrigo", "Marcelo"],
    "Idade": [23,50,26,35,21],
    "Cidade": ["São Paulo", "Rio de Janeiro", "Diadema", "São Bernardo do Campo", "Santo André"]
}

#Criando um DataFrame a partir do dicionário
df_jason = pd.DataFrame(dados_jason)

df_jason.to_json("dadosSemi.json", orient="records", lines=False)

