# DADOS SEMI ESTRUTURADOS
# JSON

import pandas as pd

dados_json = {
    "Nome": ["Alloan", "Gabriel", "Nicolas", "Ana", "Tayllor"],
    "Idade": [24, 23, 22, 21, 20],
    "Cidade":["Rio de Janeiro", "Mauá", "Diadema", "Diadema", "Diadema"]
}

df_json = pd.DataFrame(dados_json)
df_json.to_json("dadosSemi.json", orient="records", lines=False)
