def run():
    produtos = ['arroz', 'feijão', 'macarrão', 'óleo', 'açúcar', 'café']
    estoque = [25, 8, 40, 5, 12, 3]
    produto = input('Digite o nome do produto para consultar o estoque: ').strip()

    if produto in produtos:
        indice = produtos.index(produto)
        quantidade = estoque[indice]
        print(f"O produto {produto} possui {quantidade} unidades em estoque.")
    else:
        print('Produto não encontrado.')


if __name__ == '__main__':
    run()
