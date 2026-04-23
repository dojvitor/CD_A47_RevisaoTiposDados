import pandas as pd
# Sempre que envolver manipulação de dados, importar o pandas

df_excel = pd.read_excel("tipos_dados\dadosEstruturados.xlsx", sheet_name=["Planilha Estruturada"])
print(df_excel)