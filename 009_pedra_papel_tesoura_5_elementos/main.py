from random import randint
from time import sleep

ELEMENTOS = ['fogo', 'agua', 'terra', 'ar', 'raio']
REGRAS = {
    'fogo': {
        'vence': ['terra', 'ar'],
        'perde': ['agua', 'raio']
    },
    'agua': {
        'vence': ['fogo', 'raio'],
        'perde': ['terra', 'ar']
    },
    'terra': {
        'vence': ['agua', 'raio'],
        'perde': ['fogo', 'ar']
    },
    'ar': {
        'vence': ['terra', 'agua'],
        'perde': ['fogo', 'raio']
    },
    'raio': {
        'vence': ['fogo', 'ar'],
        'perde': ['agua', 'terra']
    }
}
#estatísticas
maquina = dict ( elemento='', escolhas=[], vitorias=0, derrotas=0 )
jogador = dict ( elemento='', escolhas=[], vitorias=0, derrotas=0 )

def comparar(elemento1, elemento2, ):
    #empate
    if elemento1 == elemento2:
        return None

    #Validação de segurança
    if elemento1 not in REGRAS or elemento2 not in REGRAS:
        print ( f'Erro: "{elemento1}" ou "{elemento2}" não é um elemento válido.' )

    vence = REGRAS[elemento1]['vence']
    perde = REGRAS[elemento1]['perde']

    #Resultado
    if elemento2 in vence:
        return elemento1
    elif elemento2 in perde:
        return elemento2
    else:
        return None


def vitoria(resultado, escolha1, escolha2):
    if resultado == escolha1:
        maquina['vitorias'] += 1
        jogador['derrotas'] += 1
    elif resultado == escolha2:
        jogador['vitorias'] += 1
        maquina['derrotas'] += 1


def torneio(vitoria1, vitoria2, total):
    if vitoria1 >= total:
        print ( 'Fim de jogo - Jogador 1 Venceu!' )
        return False
    elif vitoria2 >= total:
        print ( 'Fim de jogo - Jogador 2 Venceu!' )
        return False
    return True


def lista_formatada(lista):
    c = 1
    for item in lista:
        print ( f'{c} - {item}', end=' | ' )
        c += 1
    print ()


def escolha():
    lista_formatada ( ELEMENTOS )
    while True:
        try:
            usuario_str = str ( input ( 'Escolha um elemento: ' ) )
            usuario_int = int(usuario_str)

            if 1 <= usuario_int <= 5:
                continue

            break
        except ValueError:
            print ( 'Digite um número de 1 a 5.' )
            print ( 'Elemento inválido' )

    elemento = ELEMENTOS[usuario_int-1]
    return elemento


def rodadasimples():
    maquina['elemento'] = ELEMENTOS[randint ( 0, 4 )]
    jogador['elemento'] = escolha ()
    print ( 'Preparando campo de batalha!' )
    c = 0
    for espera in range ( 3 ):
        print ( f'{c}...', end=' ' )
        sleep ( 1 )
    print ( f'Você escolheu - {jogador['elemento']}' )
    print ( f'A máquina escolheu - {maquina['elemento']}' )

    # elementos por rodada
    maquina["escolhas"].append ( maquina['elemento'] )
    jogador["escolhas"].append ( jogador['elemento'] )

    # vencedor da rodada
    vencedor = comparar ( maquina['elemento'], jogador['elemento'] )
    vitoria ( vencedor, maquina['elemento'], jogador['elemento'] )
    if vencedor == None:
        print('A partida foi empate')
    else:
        print ( f'O vencedor foi : {vencedor}' )


def campeonato():
    partida = True
    while partida:
        rodadasimples()
        #controle da MD5
        partida = torneio ( maquina['vitorias'], jogador['vitorias'], 3 )
    print ( 'Fim de Jogo' )


def stat():
    pass
    print('Estáticas da Máquina!')
    for item, valor  in maquina.items():
        print(f'{item} : {valor}' )
    print ( 'Estáticas do Jogador!' )
    for item, valor in jogador.items ():
        print ( f'{item} : {valor}' )




MENU = {
        "1":('Rodada Simples', rodadasimples),
        "2":('Melhor de 5', campeonato),
        "3":('Estátistica', stat),
        "4":('Sair', 'sair'),
     }
def menu():
    for chave, valor in MENU.items ():
        print ( f'{chave} - {valor[0]}' )
    entrada_menu = input ( 'Escolha uma opção acima: ' ).strip ()
    return entrada_menu

def main():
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
