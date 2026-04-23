# Dados Estruturados
# Criação de dados estruturados

#  pip install pandas
#  pip install openpyxl

import pandas as pd

# Estrutura de Dicionário (estrutura bidimensional similar a uma tabela)
dados_planilha = {
    "Nome": ["Alloan", "Gabriel", "Nicolas", "Ana", "Tayllor"],
    "Idade": [24, 23, 22, 21, 20],
    "Cidade":["Rio de Janeiro", "Mauá", "Diadema", "Diadema", "Diadema"]
}

df_planilha = pd.DataFrame(dados_planilha)

print(df_planilha)

with pd.ExcelWriter("dadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer,sheet_name="Planilha Estruturada", index=False)