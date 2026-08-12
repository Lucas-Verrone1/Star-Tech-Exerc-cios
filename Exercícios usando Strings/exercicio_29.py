def run():
    frase = input('Digite uma frase: ').strip().lower()
    vogais = 'aeiou'
    contador_vogais = 0
    contador_consoantes = 0

    for caractere in frase:
        if caractere.isalpha():
            if caractere in vogais:
                contador_vogais += 1
            else:
                contador_consoantes += 1

    print(f'Vogais: {contador_vogais}')
    print(f'Consoantes: {contador_consoantes}')


if __name__ == '__main__':
    run()
