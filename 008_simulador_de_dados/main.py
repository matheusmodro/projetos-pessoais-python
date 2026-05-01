import re
from random import randint
from time import sleep


DADOS = [4,6,8,10,12,20,100]
ROLAGENS = []

#funções para auxiliar no sistema
def valida_entrada( msg, tipo = str, condicao = None, erro = 'Entrada inválida!'):
    while True:
        try:
            entrada = tipo ( input ( msg ) )
            if condicao and not condicao ( entrada ):
                raise ValueError ( erro )
        except ValueError as e:
            print ( f"Erro: {e}. Tente novamente!" )
        else:
            return entrada


def obter_parametros():
    qtd = valida_entrada('Quantos dados você quer rodar? ', int)
    c = 0
    for d in DADOS:
        print ( f'Opção {c} = d{d}', end=' | ' )
        c += 1
    print ()
    escolha = valida_entrada('Qual dado você quer rolar? ', int)
    lados = int ( DADOS[escolha])
    bonus = valida_entrada ( 'Qual é o bônus da rolagem? ', int )
    return qtd, lados, bonus


def obter_parametros_extenso():
    padrao = re.compile ( r'^(\d+)d(\d+)([+-]\d+)?$' )
    while True:
        expr = str(input('Digite quantos dados você quer rolar e o bonus: [1d6+3]')).strip().lower()
        match = padrao.match(expr)
        if match:
            qtd = int(match.group(1))
            lados = int(match.group(2))
            bonus = int(match.group(3)) if match.group(3) else 0
            break
        else:
            print( f'Entrada Inválida')
    return qtd, lados, bonus


def rolar_dado(lados):
    print('Rolando dado...')
    sleep(0.5)
    rolagem = randint(1, lados)
    print( f'{rolagem}')
    return rolagem


def critico_falha(maxi, resul):
    if resul == maxi:
        return 'Dano Critico!'
    elif resul == 1:
        return 'Falha Critica!'
    else:
        return None


def salvar_rolagem(quantidade, dado, resultado, total, bonus, critico):
    rolagem = {'quantidade':quantidade,
               'dado': dado ,
               'resultado':resultado,
               'bonus':bonus,
               'total': total,
               'critico': critico}
    ROLAGENS.append(rolagem)


#funções para rodar no sistema
def jogar_dado(parametros):
    qtd, lado, bonus = parametros()
    resultado = []
    res = 0
    critico = []
    for jogada in range(qtd):
        rolagem = rolar_dado ( lado )
        res += rolagem
        resultado.append(rolagem)
        critico.append(critico_falha ( lado, rolagem ))
    res+=bonus
    salvar_rolagem ( qtd, lado, resultado, res, bonus, critico )
    exibir_jogadas()


def dado_ux():
    jogar_dado(obter_parametros())

def dado_ext():
    jogar_dado(obter_parametros_extenso())


def exibir_jogadas():
    c= 1
    for chave in ROLAGENS:
        print(f'Jogada nº: {c}')
        c+= 1
        for key, value in chave.items():
            print(f'{key.upper()}: {value}')
    print()

MENU = {
    "1": ("Jogar dado por Extenso", dado_ext),
    "2": ("Jogar dado UX", dado_ux),
    "3": ("Exibir Jogadas", exibir_jogadas),
    "4": ("Sair", None)
}

def menu():
    for chave, valor in MENU.items ():
        print ( f'{chave} - {valor[0]}' )
    entrada_menu = input ( 'Escolha uma opção acima: ' ).strip ()
    return entrada_menu

def main():
    # aqui dentro vai o loop principal do programa
    while True:
        opcao = menu()
        acao = MENU.get(opcao)

        if acao:
            if acao[0] == "Sair":   # descrição
                break
            elif acao[1]:           # função
                acao[1]()
        else:
            print("Opção inválida! Tente novamente.")

    print("Obrigado por usar o sistema!")


if __name__ == "__main__":
    main()