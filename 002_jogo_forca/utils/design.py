cores = ('\033[0:30m',  #0 - branco
         '\033[0:31m',  #1 - vermelho
         '\033[0:32m',  #2 - verde
         '\033[0:33m',  #3 - amarela
         '\033[0m'  #4 - reset
         )


def lista_formatada(lista, msg):
    print(msg)
    for c in range(len(lista)):
        print(f'{cores[2]}{lista[c]}{cores[4]}', end=' ')
    print()


def title():
    return None