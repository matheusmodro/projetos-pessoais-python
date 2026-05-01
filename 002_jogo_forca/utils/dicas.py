import random

from jogo_forca.utils.design import cores


def revelar_dicas(foc,acer):
    while True:
        try:
            ajuda = int(input(f'Quantas dicas você quer, escolha até [{len(foc) // 2:}] dicas: '))
            if ajuda > len(foc) // 2:
                raise ValueError
            break
        except ValueError:
            print(f'{cores[1]}ERRO! Insira outra quantidades de dicas!{cores[4]}')
    print('Dicas:')
    co = 0
    while co < ajuda:
        dica = random.choice(foc).upper()
        if dica in foc:
            for caractere in range(len(foc)):
                if foc[caractere] == dica:
                    acer[caractere] = dica

            co += 1
            print(f'{cores[2]}{dica}{cores[4]}', end=' ')
            dica = ''
    print()