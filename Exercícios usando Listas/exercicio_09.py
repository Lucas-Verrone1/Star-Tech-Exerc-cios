def run():
    produtos = ['computador', 'livro', 'celular', 'fone de ouvido', 'tv']
    produtos_ecommerce = [
        [8000, 3000],
        [45000, 35],
        [12000, 1800],
        [9000, 250],
        [4200, 2200],
    ]

    if 'livro' in produtos:
        indice_livro = produtos.index('livro')
        quantidade, preco_antigo = produtos_ecommerce[indice_livro]
        preco_novo = preco_antigo * 1.12
        produtos_ecommerce[indice_livro][1] = preco_novo
        impacto = quantidade * (preco_novo - preco_antigo)
        print(f"Novo preço do livro: R${preco_novo:.2f}")
        print(f"Impacto financeiro total: R${impacto:.2f}")
    else:
        print('Não há livro na lista de produtos.')


if __name__ == '__main__':
    run()
