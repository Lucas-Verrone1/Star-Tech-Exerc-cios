def run():
    placa = input('Digite a placa (padrão antigo): ').strip()
    if len(placa) == 7 and placa[:3].isalpha() and placa[3:].isnumeric():
        print('Placa válida.')
    else:
        print('Placa inválida.')


if __name__ == '__main__':
    run()
