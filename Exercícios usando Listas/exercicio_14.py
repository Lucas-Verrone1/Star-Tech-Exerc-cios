def run():
    vendas_vendedor_1 = [1200, 1500, 980, 2200, 1750]
    vendas_vendedor_2 = [1600, 1100, 2000, 1450, 1300]
    total_1 = sum(vendas_vendedor_1)
    total_2 = sum(vendas_vendedor_2)

    if total_1 > total_2:
        print(f"O vendedor 1 foi o campeão com {total_1} unidades vendidas")
    elif total_2 > total_1:
        print(f"O vendedor 2 foi o campeão com {total_2} unidades vendidas")
    else:
        print(f"Empate técnico: ambos venderam {total_1} unidades")


if __name__ == '__main__':
    run()
