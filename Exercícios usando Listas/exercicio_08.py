def run():
    vendas_vendedores = [15000, 8700, 23000, 4300, 19800]
    vendas_ordenadas = vendas_vendedores.copy()
    vendas_ordenadas.sort()
    print('Vendas do menor para o maior:')
    print(vendas_ordenadas)
    vendas_ordenadas.sort(reverse=True)
    print('Vendas do maior para o menor:')
    print(vendas_ordenadas)


if __name__ == '__main__':
    run()
