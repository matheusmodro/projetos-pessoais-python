import random
from random import randint

from random import randint
from time import sleep

seres_vivos = []
seres_mortos = []
apto_repro = []
energia_total = maior_gen = nascimento = mortes = nascimento_total= 0



def criar_ser():
    nome = randint ( 1000, 9999 )
    ser = dict ( id=str(nome),
                 energia= randint ( 15, 50 ),
                 energia_max=randint ( 100, 150 ),
                 idade=1,
                 idade_max=randint ( 70, 90 ),
                 gen=1
                 )
    return ser


def criar_seres(ser):
    for ser in range(ser):
        seres_vivos.append(criar_ser())


def repro_ser(pai2,mae2):
    nome = randint ( 1000, 9999)
    #sub_id = (pai['id'][2], mae['id'][3])

    if pai2['gen'] > mae2['gen']:
        nova_gen = pai2['gen'] + 1
    else:
        nova_gen = mae2['gen'] + 1
    ser = dict ( id=str(nome),
                 #sub_id = sub_id,
                 energia=randint ( 15, 50 ),
                 energia_max=randint ( 100, 150 ),
                 idade=1,
                 idade_max=randint ( 70, 90 ),
                 gen=nova_gen,
                 pai=pai2['id'],
                 mae=mae2['id']
                 )
    return ser


#loop principal
ciclos = int(input(f'Quantos ciclos você deseja experimentar? '))
seres = int (input(f'Com quantos seres você quer testar? [minímo de 2 seres] '))
criar_seres(seres)
ciclo = 1
while True:
    #reset de variaveis
    nascimento = mortes = energia_reciclada = 0
    usados = set ()

    #quem pode reproduzir
    for x in seres_vivos:
        if x['energia'] >= 30:
            apto_repro.append(x)


    #novos seres
    if len(apto_repro) % 2 == 0:
        for x in range (len(apto_repro)):
            if apto_repro[x]['id'] in usados:
                continue
            for y in range (x + 1,len(apto_repro)):
                if apto_repro[y]['id'] in usados:
                    continue
                #monogamia
                pai = apto_repro[x]
                mae = apto_repro[y]
                usados.add(apto_repro[x]['id'])
                usados.add(apto_repro[y]['id'])
                seres_vivos.append(repro_ser(pai,mae))
                nascimento_total += 1
                nascimento += 1


    # consumo de energia / ciclo
    for vivo in seres_vivos:
        vivo['energia'] -= 5


    # envelhecimento
    for vivo in seres_vivos:
        vivo['idade'] += 5


    #verifica morte
    for vivo in seres_vivos:
        if vivo['idade'] == vivo['idade_max'] or vivo['energia'] == 0:
            energia_reciclada += vivo['energia']
            seres_vivos.remove(vivo)
            seres_mortos.append(vivo)
            mortes += 1


    #captura de energia
    energia_dispo = randint(0, 100) + energia_reciclada
    energia_total += energia_dispo
    random.shuffle(seres_vivos)
    while energia_dispo > 0:
        for vivo in seres_vivos:
            energia_consumida = randint(1,10)
            vivo['energia'] += energia_consumida
            energia_dispo -= energia_consumida



    #relatório diario
    print(f'Estamo no {ciclo}º ciclo!')
    print ( f'Quantidade de seres vivos {len ( seres_vivos )}' )
    sleep(0.5)
    print(f'Nasceu {nascimento} seres')
    sleep(0.5)
    print(f'Morreu {mortes} seres')
    sleep(0.5)
    print(f'o ambiente criou {energia_dispo} de energia para os seres')
    sleep(2)
    ciclo += 1
    if ciclo == ciclos:
        break




#gerações
for vivo in seres_vivos:
    if vivo['gen'] > maior_gen:
        maior_gen = vivo['gen']
    else:
        maior_gen = maior_gen

#relatório final
print('-'*60)
print('FIM DO EXPERIMENTO')
print(f'Se passaram {ciclos} ciclos')
print(f'Quantidade de seres vivos {len(seres_vivos)}')
print(f'Foram criadas {maior_gen} gerações')
print(f'Nascimentos: {nascimento_total}')
print(f'Morreram {len(seres_mortos)}')
print(f'ao decorrer dos ciclos foram geradas {energia_total} de energia')
