#DADOS ESTRUTURADOS
#CRIAÇÃO DE ARQUIVOS ESTRUTURADOS

#pip install pandas (biblioteca para manipulação de dados)
#pip install openpyxl (biblioteca para manipulação de arquivos Excel)

import pandas as pd

#Estrutura de dicionário
dados_planilha = {
    "Nome": ["Ana", "Carlos", "Jessica", "Rodrigo", "Marcelo"],
    "Idade": [23,50,26,35,21],
    "Cidade": ["São Paulo", "Rio de Janeiro", "Diadema", "São Bernardo do Campo", "Santo André"]
}

#Criando um DataFrame a partir do dicionário
df_planilha = pd.DataFrame(dados_planilha)
print(df_planilha)
#Estrutura para criar um arquivo Excel a partir do DataFrame
with pd.ExcelWriter("dadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False) 