def run():
    arquivo = input('Digite o nome do arquivo: ').strip().lower()
    if arquivo.endswith('.jpg') or arquivo.endswith('.png'):
        print('Arquivo aceito.')
    else:
        print('Arquivo não aceito. Apenas .jpg ou .png são permitidos.')


if __name__ == '__main__':
    run()
