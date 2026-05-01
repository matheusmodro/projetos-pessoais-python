import random

from _jogo_forca.dados.palavras import palavras
from _jogo_forca.utils.jogo import game_over, escolha_letra
from _jogo_forca.utils.design import cores, lista_formatada, title
from _jogo_forca.utils.entrada import escolha, continuar, chute
from _jogo_forca.utils.dicas import revelar_dicas


#variaveis
vitorias = derrotas = partida = 0
rodada = controle = True

#programa
while controle:
    forca = random.choice(palavras).upper()

    while rodada:
        #variaveis
        tentativa = []
        acertos = ['_' for _ in forca]
        dica = []
        turno = 0
        print('Forca')
        print(forca)
        revelar_dicas(forca, acertos)
        lista_formatada(acertos, 'Palavra: ')
        while True: #turno_palavra


            resultado = chute(forca)
            if resultado == 'Vitória':
                vitorias += 1
                rodada +=1
                break
            if resultado == 'Derrota':
                derrotas += 1
                rodada += 1
                break
            escolha_letra(escolha(tentativa,acertos),forca,acertos)
            lista_formatada(tentativa, 'Tentativas: ')
            lista_formatada(acertos, 'Palavra: ')

            if game_over(acertos):
                print('Palavra descoberta')
                vitorias += 1
                rodada += 1
                break

            turno +=1
            if turno == 9:
                break

        #rodada = continuar('Quer tentar outra palavra: ')

        #reset de variaveis (creio que seja uma gambiarra)
        forca = random.choice(palavras).upper()
        tentativa = []
        acertos = ['_' for _ in forca]
        dica = []
    controle = continuar('Vamos jogar mais: ')

print(f'O jogo acabou!')
print(f'Foram {partida} rodadas, {vitorias} acertos e {derrotas} erros!')
