def escolha_letra(escol,forca,acertos):
    if escol in forca:
        for caractere in range(len(forca)):
            if forca[caractere] == escol:
                acertos[caractere] = escol  # altera o indice da lista
        print('Você descobriu mais uma letra!')
    else:
        print('Letra não encontrada!')


def game_over(acer):
    if '_' not in acer:
        return True
    return None