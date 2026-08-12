def run():
    vendas = input('Digite o valor de vendas do funcionário: ').strip()
    try:
        vendas_valor = int(vendas)
    except ValueError:
        print('Entrada inválida. Digite um número inteiro.')
        return

    if vendas_valor > 5000:
        bonus = vendas_valor * 2 + 1000
    elif vendas_valor > 1000:
        bonus = vendas_valor * 2
    else:
        bonus = 0

    print(f'Bônus calculado: R${bonus}')


if __name__ == '__main__':
    run()
