def run():
    cnpj = input('Digite o CNPJ: ').strip()
    cnpj_limpo = cnpj.replace('.', '').replace('/', '').replace('-', '')
    if len(cnpj_limpo) == 14 and cnpj_limpo.isdigit():
        print(f'CNPJ limpo: {cnpj_limpo}')
    else:
        print('CNPJ inválido. Deve conter 14 números após a limpeza.')


if __name__ == '__main__':
    run()
