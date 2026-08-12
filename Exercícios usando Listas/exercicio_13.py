def run():
    produtos = ['celular', 'câmera', 'fone de ouvido', 'monitor']
    produto = input('Digite o nome do produto para cadastrar: ').strip().lower()
    produtos_lower = [item.lower() for item in produtos]

    if produto in produtos_lower:
        print('Produto já existente, tente novamente')
    else:
        produtos.append(produto)
        print(f'Produto {produto} cadastrado com sucesso')
        print(produtos)


if __name__ == '__main__':
    run()
