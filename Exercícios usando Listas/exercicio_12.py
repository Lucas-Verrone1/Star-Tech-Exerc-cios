def run():
    produtos = ['celular', 'câmera', 'fone de ouvido', 'monitor']
    precos = [1500, 1000, 800, 2000]
    produto = input('Digite o nome do produto para consultar o preço: ').strip()

    if produto in produtos:
        indice = produtos.index(produto)
        preco = precos[indice]
        print(f"O produto {produto} custa R${preco}")
    else:
        print('Produto não encontrado. Tente novamente.')


if __name__ == '__main__':
    run()
