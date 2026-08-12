def run():
    telefone = input('Digite o telefone (apenas números): ').strip()
    if len(telefone) == 11 and telefone.isdigit():
        print('Telefone válido.')
    else:
        print('Telefone inválido. Deve conter exatamente 11 dígitos numéricos.')


if __name__ == '__main__':
    run()
