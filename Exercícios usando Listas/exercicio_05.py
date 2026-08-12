def run():
    produtos = ['tv', 'celular', 'tablet', 'notebook', 'fone de ouvido', 'geladeira']
    if 'tablet' in produtos:
        produtos.remove('tablet')
    print('Produtos após remover o tablet:')
    print(produtos)


if __name__ == '__main__':
    run()
