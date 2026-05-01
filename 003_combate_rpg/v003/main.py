from random import randint
from time import sleep
import copy
cores = ('\033[0:30m',  #0 - branco
         '\033[0:31m',  #1 - vermelho
         '\033[0:32m',  #2 - verde
         '\033[0:33m',  #3 - amarela
         '\033[0m'  #4 - reset
         )

#do simples pro complexo
d4 = randint(1,4)
d6 = randint(1,6)
d12 = randint(1,12)
d20 = randint(1,20)



ataque_basico = dict(nome= 'Ataque basico', duracao = 0,bonus = 0, efeito = 0, tipo = 'atk')
stun = dict(nome= 'Stun', duracao = randint(1,4), bonus = 0, efeito = 'turno', tipo = 'controle')
burn = dict(nome= 'burn', duracao = 4, bonus = 20, efeito = 'dano', tipo = 'debuff')
cura = dict(nome= 'cura', duracao = 0, bonus = d12, efeito = 'vida', tipo = 'buff' )
escudo = dict(nome= 'Escudo de Fé', duracao = 2, bonus = d6, efeito = 'ca', tipo = 'buff' )
magias = [ataque_basico, stun, burn, cura, escudo]

jogador1 = dict (nome = 'Onça',vida = 200, atk = 15, ca = 25, )
efeitos_jogador1 =[]

jogador2 = dict (nome = 'Macaco',vida = 200, atk = 15, ca = 25, efeitos =[])
efeitos_jogador2 = []

#combate = True
combate = 4
turno = 1

while combate:
    print ( f'=== Turno {turno} ===' )
    print('Turno do Onça')
    #selecionando magia ou efeito
    acao = randint ( 0, 4 )
    magia = magias[acao]


    print(f'{jogador1['nome']} escolheu {magias[acao]["nome"]}')

    if magia["tipo"] == 'buff':
       vantagem1 = magia["bonus"]
       print(f'O jogador {jogador1['nome']} usou a habilidade {magia["nome"]}')
       print(f'E recebeu {vantagem1} em {magia['efeito']}')
       if magia['efeito'] == 'vida':
            jogador1['vida'] += magia["bonus"]
            print(f'O {jogador1['nome']} está com {jogador1['vida']} de Vida!')
       if magia['efeito'] == 'ca':
            jogador1['ca'] += magia["bonus"]
            print ( f'O {jogador1['nome']} está com {jogador1['ca']} de CA - durante {magia['duracao']} turnos!' )


    elif magia["tipo"] == 'debuff':
        print ( f'O jogador {jogador1['nome']} aplicou a habilidade {magia["nome"]} durante {magia['duracao']} turnos!' )
        print ( f'E o {jogador2['nome']} recebeu {magia["bonus"]} em {magia['efeito']}' )
        if magia['efeito'] == 'dano':
            jogador2['vida'] -= magia["bonus"]
            efeitos_jogador2.append(magia.copy())

    elif magia["tipo"] == 'controle':
        duracao = magia["duracao"]
        for i in range (duracao):
            print ( f'{jogador2['nome']} Stunado ...' )
            print ( f'Rolando dados...' )
            sleep ( 0.5 )

            bonus = randint ( 1, 20 )
            ataque1 = jogador1['atk'] + bonus
            print ( f'Onça tirou {bonus} no d20 e atacou com {ataque1}' )
            print ()


    elif magia["tipo"] == 'atk':
        print ( f'Rolando dados...' )
        sleep ( 0.5 )

        bonus = randint ( 1, 20 )
        ataque1 = jogador1['atk'] + bonus
        print ( f'Onça tirou {bonus} no d20 e atacou com {ataque1}' )
        print()

        if ataque1 > jogador2['ca']:
            jogador2['vida'] -= ataque1
            print (f'O ataque passou.A defesa do Macaco é {jogador2["ca"]} ')
            print ( f'vida atual Macaco é {jogador2["vida"]}' )
        else:
            print ( f'A defesa do Macaco é {jogador2["ca"]} ' )
            print (f'{jogador2['nome']} conseguiu defender')
        print()

    #controle de status
    efeitos_ativos = []
    for efeito in efeitos_jogador2:
        if efeito['efeito'] == 'dano':
            print(f'{jogador2['nome']} está sob efeito de {magia['nome']} e perdeu {magia['bonus']} de vida...')
        elif efeito['efeito'] == 'ca':
            print ( f'{jogador1['nome']} está sob efeito de {magia['nome']} e aumentou {magia['bonus']} de CA...' )
        duracao = magia["duracao"]

        efeito["duracao"] -= 1
        if duracao > 0:
            jogador2['vida'] -= magia["bonus"]
            efeitos_ativos.append(efeito)
        else:
            print(f'O efeito{efeito['nome']} no jogador {jogador2['nome']} acabou')

    efeitos_jogador2 = efeitos_ativos
    sleep(5)
    # controle de combate
    if jogador1['vida'] <= 1 or jogador2['vida'] <= 1:
        if jogador1['vida'] <= 1:
            print('Onça Morreu!')
        if jogador2['vida'] <= 1:
            print ( 'Macaco Morreu!' )
        print ( 'Fim de combate' )
        combate = False
        break


    '''sleep ( 1 )
    print ( 'Turno Macaco' )
    print(f'Rolando dados...')
    sleep ( 0.5 )
    bonus2 = randint(1,20)
    ataque2 = jogador2['atk'] + bonus2
    print ( f'Macaco tirou {bonus2} no d20 e atacou com {ataque2}' )
    if ataque2 > jogador1['ca']:
        jogador1['vida']-= ataque2
        print ( f'O ataque passou. A defesa do Onça é {jogador2["ca"]} ' )
        print ( f'vida atual Onça  {jogador2["vida"]}' )
    else:
        print ( f'A defesa do Onça 1 é {jogador1["ca"]} ' )
        print(f'Jogador 1 conseguiu defender')
    sleep ( 1 )
    print ()'''



    #controle de combate
    if jogador1['vida'] <= 0 or jogador2['vida'] <= 0:
        print('Fim de combate')
        combate = False
        break


    turno += 1
    combate +=1