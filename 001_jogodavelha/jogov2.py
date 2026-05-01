from time import sleep

tab = [['1', '2', '3'],
       ['4', '5', '6'],
       ['7', '8', '9']
       ]


def jogador1(a, lin, col):
    a[lin][col] = 'O'
    return ''


def jogador2(a, lin, col):
    a[lin][col] = 'X'
    return ''


def letab(a, lin, col):  # logica de ler a matriz
    if a[lin][col] in ['X', 'O']:
        return False
    return True


def tabuleiro():
    print ( '-' * 15 )
    print ( f'{"jogo da velha".center ( 15 )}' )
    print ( '-' * 15 )
    sleep ( 0.5 )
    for lin in range ( len ( tab ) ):
        for col in range ( len ( tab ) ):
            cel = tab[lin][col]
            if cel == 'X':
                print ( f'[\033[1;31mX\033[0m]', end=' ' )  # vermelho
            elif cel == 'O':
                print ( f'[\033[1;34mO\033[0m]', end=' ' )  # azul
            else:
                print ( f'[{cel}]', end=' ' )
        print ( '' )
    sleep ( 0.1 )
    return ''


def simbolo():
    jogador = 'X'
    if jogador == 'X':
        jogador = 'O'
    else:
        jogador = 'X'


def casa(pos):  # como escolher a casa
    linha = (pos - 1) // 3
    coluna = (pos - 1) % 3
    return linha, coluna


def vitoria(a):
    # linhas
    v = False
    for l in range ( 3 ):
        if a[l][0] == a[l][1] and a[l][1] == a[l][2]:
            return a[l][0]
    for c in range ( 3 ):
        if a[0][c] == a[1][c] and a[1][c] == a[2][c]:
            return a[0][c]
    if a[0][0] == a[1][1] and a[1][1] == a[2][2]:
        return a[0][0]
    if a[0][2] == a[1][1] and a[1][1] == a[2][0]:
        return a[0][2]
    return v


def empate(a):
    for lin in a:
        for cel in lin:
            if cel not in ['O', 'X']:
                return False
    return True


def rodada(a, fim=True):
    tabuleiro ()
    vencedor = vitoria ( a )
    if vencedor:
        print ( f'Jogador {vencedor} venceu!' )
        return False
    if empate ( a ):
        print ( 'Deu velha!' )
        return False
    return True


while True:
    if not rodada ( tab ):
        break

    # Jogador X
    while True:
        escolha = int ( input ( 'Escolha a casa que deseja Jogar: [JOGADOR X] ' ) )
        casa ( escolha )
        linha, coluna = casa ( escolha )
        if letab ( tab, linha, coluna ):
            jogador2 ( tab, linha, coluna )
            break
        else:
            print ( 'Casa ocupada, Escolha outra casa que deseja Jogar! ' )

    if not rodada ( tab ):
        break
    # jogador O
    while True:
        escolha = int ( input ( 'Escolha a casa que deseja Jogar: [JOGADOR O] ' ) )
        casa ( escolha )
        linha, coluna = casa ( escolha )
        if letab ( tab, linha, coluna ):
            jogador1 ( tab, linha, coluna )
            break
        else:
            print ( 'Casa ocupada, Escolha outra casa que deseja Jogar! ' )
