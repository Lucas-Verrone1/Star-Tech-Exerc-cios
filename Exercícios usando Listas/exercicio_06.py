def run():
    produtos = ['celular', 'câmera', 'fone de ouvido', 'monitor']
    produto = input('Digite o nome do produto para verificar: ').strip()
    existe = produto in produtos
    if existe:
        print(f"O produto '{produto}' já está cadastrado.")
    else:
        print(f"O produto '{produto}' não está cadastrado.")


if __name__ == '__main__':
    run()
