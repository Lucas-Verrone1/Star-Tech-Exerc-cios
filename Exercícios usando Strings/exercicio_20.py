def run():
    senha = 'hashtag123'
    if len(senha) > 4:
        mascarada = f"{senha[:2]}{'*' * (len(senha) - 4)}{senha[-2:]}"
    else:
        mascarada = senha
    print(mascarada)


if __name__ == '__main__':
    run()
