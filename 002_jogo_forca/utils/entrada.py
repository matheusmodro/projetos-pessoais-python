from jogo_forca.utils.design import cores

def escolha(tent,acer):
    while True:
        try:
            escolha = str(input('Digite uma letra: ')).upper()
            if escolha in tent:
                raise ValueError
            if escolha in acer:
                raise ValueError
            break
        except ValueError:
            print(f'{cores[1]}{escolha} já está sendo exibida ou já foi tentada!{cores[4]}')
    tent.append(escolha)
    return escolha

def chute(foc):
    palpite = ''
    while True:
        try:
            chut = str(input('Deseja chutar? [S/N]')).upper().strip()[0]
            if chut not in "SN":
                raise ValueError
            break
        except ValueError:
            print(f'{cores[1]}Opção errada! digite novamente{cores[4]}')
    if chut == 'N':
        return None
    if chut == 'S':
        palpite = str(input('Digite a palavra: ')).upper().strip()
        if foc == palpite:
            print(f'{cores[2]}Parabéns, Você acertou!{cores[4]}'.upper())
            print(f'{cores[2]}A palavra é: {foc}{cores[4]}')
            return "Vitória"
        else:
            print('Você errou!')
            return "Derrota"




def continuar(msg):
    while True:
        try:
            resposta = str(input(f'{msg} [S/N]')).upper()
            if resposta not in 'SN':
                raise ValueError
            break
        except ValueError:
            print(f'{cores[1]}Digite novamente!{cores[4]}')

    if resposta == 'S':
        return True
    else:
        return False