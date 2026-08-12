def run():
    produtos = ['mouse', 'teclado', 'monitor']
    novo_produto = input('Digite o nome de um novo produto: ').strip()
    if novo_produto:
        produtos.append(novo_produto)
    print('Lista de produtos atualizada:')
    print(produtos)


if __name__ == '__main__':
    run()
