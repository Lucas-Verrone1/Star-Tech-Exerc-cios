def run():
    palavra = input('Digite uma palavra: ').strip().lower()
    inverso = palavra[::-1]
    if palavra == inverso:
        print('A palavra é um palíndromo.')
    else:
        print('A palavra não é um palíndromo.')


if __name__ == '__main__':
    run()
