from time import sleep

tab = [['1', '2', '3'],
       ['4', '5', '6'],
       ['7', '8', '9']
       ]
jogador_atual = 'X'


def limpa_tela():
    import os
    os.system ( 'cls' if os.name == 'nt' else 'clear' )


def letab(a, lin, col):  # logica de ler a matriz
    if a[lin][col] in ['X', 'O']:
        return False
    return True


def casa(pos):  # como escolher a casa
    linha = (pos - 1) // 3
    coluna = (pos - 1) % 3
    return linha, coluna


def tabuleiro():
    limpa_tela ()
    print ( '-' * 15 )
    print ( f'{"jogo da velha".center ( 15 )}' )
    print ( '-' * 15 )
    sleep ( 0.3 )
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
    return ''


def jogada(jogador):
    while True:
        try:
            escolha = int ( input ( f'Escolha a casa que deseja Jogar: [JOGADOR {jogador}] ' ) )
            if escolha < 1 or escolha > 9:
                print ( 'Número inválido!' )
            linha, coluna = casa ( escolha )
            if letab ( tab, linha, coluna ):
                tab[linha][coluna] = jogador
                return True
            else:
                print ( 'Casa ocupada. Escolha Outra!' )
        except ValueError:
            print ( 'Digite um  número entre 1 e 9!' )


def vitoria(a):
    # linhas

    for l in range ( 3 ):
        if a[l][0] == a[l][1] and a[l][1] == a[l][2]:
            return a[l][0]

    # colunas
    for c in range ( 3 ):
        if a[0][c] == a[1][c] and a[1][c] == a[2][c]:
            return a[0][c]

    # diagonais
    if a[0][0] == a[1][1] and a[1][1] == a[2][2]:
        return a[0][0]
    if a[0][2] == a[1][1] and a[1][1] == a[2][0]:
        return a[0][2]
    return None


def empate(a):
    for lin in a:
        for cel in lin:
            if cel not in ['O', 'X']:
                return False
    return True


def estado_game():
    vencedor = vitoria ( tab )
    if vencedor:
        tabuleiro ()
        print ( f'Jogador {vencedor} venceu!' )
        return True

    if empate ( tab ):
        tabuleiro ()
        print ( 'Deu velha!' )
        return True

    return False


# loop do game
while True:
    tabuleiro ()

    if estado_game ():
        break
    jogada ( jogador_atual )
    if estado_game ():
        break

    jogador_atual = 'O' if jogador_atual == 'X' else 'X'
