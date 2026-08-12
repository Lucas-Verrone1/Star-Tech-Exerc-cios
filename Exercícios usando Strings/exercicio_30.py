def run():
    nome_completo = input('Digite o nome completo: ').strip().lower()
    partes = nome_completo.split()
    if len(partes) >= 2:
        username = partes[0][0] + partes[-1]
        print(username)
    else:
        print('Digite o nome completo com pelo menos primeiro nome e sobrenome.')


if __name__ == '__main__':
    run()
