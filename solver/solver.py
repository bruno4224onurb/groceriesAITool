import pandas as pd
from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpBinary
from thefuzz import process

data = {
    'mercado': ['Carrefour', 'Carrefour', 'Pão de Açúcar', 'Pão de Açúcar', 'Dalben', 'Dalben'],
    'produto_loja': ['Arroz Tio João 5kg', 'Feijão Camil 1kg', 'Arroz T. Joao 5kg', 'Feijão Tipo 1 Camil', 'Arroz Tio Joao', 'Feijão Camil'],
    'preco': [25.90, 8.50, 27.90, 7.90, 24.50, 9.10]
}

df_precos = pd.DataFrame(data)
minha_lista = ['Arroz', 'Feijão']

def solver(lista_compras, base_precos):
    mercados = base_precos['mercado'].unique()
    prob = LpProblem("Otimizacao_Campinas", LpMinimize)
    choices = LpVariable.dicts("comprar", [(item, m) for item in lista_compras for m in mercados], cat=LpBinary)
    total_cost = []

    for item in lista_compras:
        for m in mercados:
            itens_mercado = base_precos[base_precos['mercado'] == m]
            match, score, idx = process.extractOne(item, itens_mercado['produto_loja'])
            if score > 70: 
                preco = base_precos.loc[idx, 'preco']
                total_cost.append(choices[(item, m)] * preco)
            else:
                total_cost.append(choices[(item, m)] * 99999) 
    prob += lpSum(total_cost)
    for item in lista_compras:
        prob += lpSum(choices[(item, m)] for m in mercados) == 1

    prob.solve()

    print(f"--- Resultado da Otimização em Campinas ---")
    for item in lista_compras:
        for m in mercados:
            if choices[(item, m)].varValue == 1:
                itens_mercado = base_precos[base_precos['mercado'] == m]
                match, _, _ = process.extractOne(item, itens_mercado['produto_loja'])
                preco_final = itens_mercado[itens_mercado['produto_loja'] == match]['preco'].values[0]
                print(f"Item: {item:10} -> {match:20} | {m:15} | R$ {preco_final:.2f}")

solver(minha_lista, df_precos)