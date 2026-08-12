def run():
    primeiro_nome = input('Digite o primeiro nome: ').strip()
    sobrenome = input('Digite o sobrenome: ').strip()
    nome_completo = f'{primeiro_nome} {sobrenome}'.strip()
    print(nome_completo)


if __name__ == '__main__':
    run()
