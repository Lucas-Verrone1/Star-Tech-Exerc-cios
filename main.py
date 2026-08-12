import sys
from pathlib import Path
import importlib.util

EXERCICIOS_DIR = Path(__file__).parent / 'Exercícios usando Listas'
EXERCICIOS_STRINGS_DIR = Path(__file__).parent / 'Exercícios usando Strings'


def carregar_exercicio(nome_modulo, diretorio):
    caminho = diretorio / f'{nome_modulo}.py'
    spec = importlib.util.spec_from_file_location(nome_modulo, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


run_exercicio_01 = carregar_exercicio('exercicio_01', EXERCICIOS_DIR).run
run_exercicio_02 = carregar_exercicio('exercicio_02', EXERCICIOS_DIR).run
run_exercicio_03 = carregar_exercicio('exercicio_03', EXERCICIOS_DIR).run
run_exercicio_04 = carregar_exercicio('exercicio_04', EXERCICIOS_DIR).run
run_exercicio_05 = carregar_exercicio('exercicio_05', EXERCICIOS_DIR).run
run_exercicio_06 = carregar_exercicio('exercicio_06', EXERCICIOS_DIR).run
run_exercicio_07 = carregar_exercicio('exercicio_07', EXERCICIOS_DIR).run
run_exercicio_08 = carregar_exercicio('exercicio_08', EXERCICIOS_DIR).run
run_exercicio_09 = carregar_exercicio('exercicio_09', EXERCICIOS_DIR).run
run_exercicio_10 = carregar_exercicio('exercicio_10', EXERCICIOS_DIR).run
run_exercicio_11 = carregar_exercicio('exercicio_11', EXERCICIOS_DIR).run
run_exercicio_12 = carregar_exercicio('exercicio_12', EXERCICIOS_DIR).run
run_exercicio_13 = carregar_exercicio('exercicio_13', EXERCICIOS_DIR).run
run_exercicio_14 = carregar_exercicio('exercicio_14', EXERCICIOS_DIR).run
run_exercicio_15 = carregar_exercicio('exercicio_15', EXERCICIOS_DIR).run
run_exercicio_16 = carregar_exercicio('exercicio_16', EXERCICIOS_DIR).run
run_exercicio_17 = carregar_exercicio('exercicio_17', EXERCICIOS_STRINGS_DIR).run
run_exercicio_18 = carregar_exercicio('exercicio_18', EXERCICIOS_STRINGS_DIR).run
run_exercicio_19 = carregar_exercicio('exercicio_19', EXERCICIOS_STRINGS_DIR).run
run_exercicio_20 = carregar_exercicio('exercicio_20', EXERCICIOS_STRINGS_DIR).run
run_exercicio_21 = carregar_exercicio('exercicio_21', EXERCICIOS_STRINGS_DIR).run
run_exercicio_22 = carregar_exercicio('exercicio_22', EXERCICIOS_STRINGS_DIR).run
run_exercicio_23 = carregar_exercicio('exercicio_23', EXERCICIOS_STRINGS_DIR).run
run_exercicio_24 = carregar_exercicio('exercicio_24', EXERCICIOS_STRINGS_DIR).run
run_exercicio_25 = carregar_exercicio('exercicio_25', EXERCICIOS_STRINGS_DIR).run
run_exercicio_26 = carregar_exercicio('exercicio_26', EXERCICIOS_STRINGS_DIR).run
run_exercicio_27 = carregar_exercicio('exercicio_27', EXERCICIOS_STRINGS_DIR).run
run_exercicio_28 = carregar_exercicio('exercicio_28', EXERCICIOS_STRINGS_DIR).run
run_exercicio_29 = carregar_exercicio('exercicio_29', EXERCICIOS_STRINGS_DIR).run
run_exercicio_30 = carregar_exercicio('exercicio_30', EXERCICIOS_STRINGS_DIR).run
run_exercicio_31 = carregar_exercicio('exercicio_31', EXERCICIOS_STRINGS_DIR).run


def mostrar_menu():
    print('\nEscolha um exercício para executar:')
    print('1  - Acessando o Primeiro e o Último Produto')
    print('2  - Contando Produtos Cadastrados')
    print('3  - Somando as Vendas do Trimestre')
    print('4  - Cadastrando um Novo Produto')
    print('5  - Removendo um Produto Descontinuado')
    print('6  - Verificando se um Produto já Existe')
    print('7  - Inserindo um Produto em uma Posição Específica')
    print('8  - Ordenando o Ranking de Vendas')
    print('9  - Reajuste de Imposto sobre Livros')
    print('10 - Melhor e Pior Mês do Ano')
    print('11 - Top 3 Valores de Vendas')
    print('12 - Consulta de Preço de Produto')
    print('13 - Cadastro sem Duplicidade')
    print('14 - Vendedor Campeão')
    print('15 - Bônus por Faixa de Vendas')
    print('16 - Consulta de Estoque Mínimo')
    print('\nExercícios usando Strings:')
    print('17 - Contando Caracteres do Nome')
    print('18 - Padronizando Nomes')
    print('19 - Validando Telefone')
    print('20 - Mascarando uma Senha')
    print('21 - Contando Letras Repetidas')
    print('22 - Validando Nome de Arquivo')
    print('23 - Nome Completo sem Espaços Extras')
    print('24 - Verificando Palíndromo')
    print('25 - Validando CNPJ com Formatação')
    print('26 - Validando E-mail Corporativo')
    print('27 - Extraindo o Domínio do E-mail')
    print('28 - Verificando Força da Senha')
    print('29 - Contando Vogais e Consoantes')
    print('30 - Gerando Nome de Usuário')
    print('31 - Validando Placa de Carro (Padrão Antigo)')
    print('0  - Sair')


EXERCICIOS = {
    '1': run_exercicio_01,
    '2': run_exercicio_02,
    '3': run_exercicio_03,
    '4': run_exercicio_04,
    '5': run_exercicio_05,
    '6': run_exercicio_06,
    '7': run_exercicio_07,
    '8': run_exercicio_08,
    '9': run_exercicio_09,
    '10': run_exercicio_10,
    '11': run_exercicio_11,
    '12': run_exercicio_12,
    '13': run_exercicio_13,
    '14': run_exercicio_14,
    '15': run_exercicio_15,
    '16': run_exercicio_16,
    '17': run_exercicio_17,
    '18': run_exercicio_18,
    '19': run_exercicio_19,
    '20': run_exercicio_20,
    '21': run_exercicio_21,
    '22': run_exercicio_22,
    '23': run_exercicio_23,
    '24': run_exercicio_24,
    '25': run_exercicio_25,
    '26': run_exercicio_26,
    '27': run_exercicio_27,
    '28': run_exercicio_28,
    '29': run_exercicio_29,
    '30': run_exercicio_30,
    '31': run_exercicio_31,
}


def main():
    while True:
        mostrar_menu()
        escolha = input('\nDigite o número do exercício que deseja executar: ').strip()

        if escolha == '0':
            print('Encerrando o programa. Até logo!')
            sys.exit()

        acao = EXERCICIOS.get(escolha)
        if acao:
            print(f'\nExecutando exercício {escolha}:')
            acao()
            input('\nPressione Enter para voltar ao menu...')
        else:
            print('Opção inválida. Tente novamente.')


if __name__ == '__main__':
    main()
