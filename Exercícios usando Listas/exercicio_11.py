def run():
    vendas_ano = [15000, 22000, 9800, 31000, 27000, 12000, 18500, 26000]
    vendas_disponiveis = vendas_ano.copy()
    top3 = []

    for _ in range(3):
        maior = max(vendas_disponiveis)
        top3.append(maior)
        vendas_disponiveis.remove(maior)

    print('Top 3 maiores valores de vendas:')
    print(top3)


if __name__ == '__main__':
    run()
