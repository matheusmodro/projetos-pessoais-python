from random import randint
from time import sleep
import copy
d4 = randint(1,4)
d6 = randint(1,6)
d12 = randint(1,12)
d20 = randint(1,20)

#magias
ataque_basico = dict(nome= 'Ataque basico', duracao = 0,bonus = 0, efeito = 0, tipo = 'atk')
stun = dict(nome= 'Stun', duracao = randint(1,4), bonus = 0, efeito = 'turno', tipo = 'controle')
burn = dict(nome= 'burn', duracao = 4, bonus = 20, efeito = 'dano', tipo = 'debuff')
cura = dict(nome= 'cura', duracao = 0, bonus = d12, efeito = 'vida', tipo = 'buff' )
escudo = dict(nome= 'Escudo de Fé', duracao = 2, bonus = d6, efeito = 'ca', tipo = 'buff' )

magias = [ataque_basico, stun, burn, cura, escudo]

#jogadores
jogador1 = dict (nome = 'Onça',vida = 50, atk = 15, ca = 25, status =[] )
jogador2 = dict (nome = 'Macaco',vida = 50, atk = 15, ca = 25,status =[] )


#funções auxiliares
def aplicar_status(jogador, magia):
    efeito_copia = copy.deepcopy(magia)
    jogador['status'].append(efeito_copia)


def processar_status(jogador):
    for efeito in jogador['status'][:]:
        if jogador['vida'] == 'dano':
            jogador['vida'] -= efeito['bonus']
            print (f'{jogador['nome']} sofre {efeito['bonus']} de {efeito['nome']}! Vida: {jogador['vida']}')

        if efeito['efeito'] == 'ca':
            print(f'{jogador['nome']} ainda tem {efeito['bonus']} de bonus de Ca por {efeito['duracao']}')

        if efeito['efeito'] == 'controle':
            print(f'{jogador['nome']} está atordoado e perde o turno!')

        efeito['duracao'] -= 1
        if efeito['duracao'] == 0:
            print(f'o efeito {efeito['nome']} acabou em {jogador['nome']}.')
            if efeito['efeito'] == 'ca':
                jogador['ca'] -= efeito['bonus']
                print(f'{jogador['nome']} perdeu o bônus de defsa. CA voltou para {jogador['ca']}')
            jogador['status'].remove(efeito)


def realizar_acao(atacante, defensor):
    magia = copy.deepcopy(magias[randint(0,len(magias)-1)])
    print(f'{atacante['nome']} usou {magia['nome']}')

    if magia['tipo'] == 'atk':
        bonus = randint(1,20)
        ataque = atacante['atk'] + bonus
        print(f'{atacante['nome']} tirou {bonus} no d20 → ataque {ataque}')

        if ataque > defensor['ca']:
            defensor['vida'] -= ataque
            print(f'O ataque passou! {defensor['nome']} ficou com {defensor['vida']} de vida.')
        else:
            print(f'{defensor['nome']} defendeu com sucesso (CA {defensor['ca']})')

    elif magia['tipo'] == 'buff':
        if magia['efeito'] == 'vida':
            atacante['vida'] += magia['bonus']
            print(f'{atacante['nome']} se curou em {magia['bonus']} → Vida{atacante['vida']}')
        elif magia['efeito'] == 'ca':
            atacante['ca'] += magia['bonus']
            aplicar_status(atacante,magia)
            print(f'{atacante['nome']} ganhou +{magia['bonus']} de CA (total {atacante['ca']})')

    elif magia['tipo'] == 'controle':
        aplicar_status(defensor,magia)
        print(f'{defensor['nome']} foi atordoado por {magia['duracao']} turnos!')

#combate = True

turno = 1
while jogador1['vida'] > 0 and jogador2['vida'] > 0:
    print ( f'=== Turno {turno} ===' )
    if not any(ef['efeito']== 'controle' for ef in jogador1['status']):
        realizar_acao(jogador1, jogador2)

    if jogador2['vida']<=0:
        print ( "Macaco caiu! Onça venceu!" )
        break

    processar_status ( jogador2 )
    if not any ( ef['efeito'] == 'controle' for ef in jogador2['status'] ):
        realizar_acao ( jogador2, jogador1 )

    if jogador1['vida'] <= 0:
        print ( "Onça caiu! Macaco venceu!" )
        break



    turno += 1
    sleep(2)