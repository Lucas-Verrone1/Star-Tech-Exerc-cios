def run():
    email = 'lira@gmail.com'
    usuario, dominio = email.split('@')
    print(f'Usuário: {usuario}')
    print(f'Domínio: {dominio}')


if __name__ == '__main__':
    run()
