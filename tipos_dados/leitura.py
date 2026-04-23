import pandas as pd

df_excel = pd.read_excel(r"C:\Users\17547236758\Desktop\Estrutura de Dados\tipos_dados\dadosEstruturados.xlsx")
#OU df_excel = pd.read_excel("tipos_dados/dadosEstruturados.xlsx", sheet_name="Planilha Estruturada") #caminho relativo
print(df_excel)
