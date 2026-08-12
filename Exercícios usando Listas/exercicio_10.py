def run():
    meses = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']
    vendas_1sem = [22000, 26500, 19800, 15200, 17650, 21000]
    vendas_2sem = [18500, 24000, 16200, 13800, 31200, 9200]
    vendas_ano = vendas_1sem + vendas_2sem

    melhor_venda = max(vendas_ano)
    pior_venda = min(vendas_ano)
    melhor_mes = meses[vendas_ano.index(melhor_venda)]
    pior_mes = meses[vendas_ano.index(pior_venda)]
    faturamento_total = sum(vendas_ano)
    percentual_melhor = (melhor_venda / faturamento_total) * 100 if faturamento_total else 0

    print(f"O melhor mês do ano foi {melhor_mes} com {melhor_venda} vendas")
    print(f"O pior mês do ano foi {pior_mes} com {pior_venda} vendas")
    print(f"Faturamento total do ano: {faturamento_total}")
    print(f"O melhor mês representou {percentual_melhor:.2f}% do faturamento total")


if __name__ == '__main__':
    run()
