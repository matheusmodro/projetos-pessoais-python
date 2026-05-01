from random import randint

from random import randint
seres_vivos = []
apto_repro = []
kid = []

pares = []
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

def repro_ser(pai,mae):
    nome = randint ( 1000, 9999)
    #sub_id = (pai['id'][2], mae['id'][3])

    if pai['gen'] > mae['gen']:
        nova_gen = pai['gen'] + 1
    else:
        nova_gen = mae['gen'] + 1
    ser = dict ( id=str(nome),
                 #sub_id = sub_id,
                 energia=randint ( 15, 50 ),
                 energia_max=randint ( 100, 150 ),
                 idade=1,
                 idade_max=randint ( 70, 90 ),
                 gen=nova_gen,
                 pai=pai['id'],
                 mae=mae['id']
                 )
    return ser



criar_seres(2)

#quem pode reproduzir
for x in seres_vivos:
    if x['energia'] >= 30:
        apto_repro.append(x)


#novos seres
usados = set() #resete de var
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
            kid.append(repro_ser(pai,mae))

#verifica morte natural
energia_reciclada = 0
for vivo in seres_vivos:
    if vivo['vida'] == 0 or vivo['energia'] == 0:
        energia_reciclada = vivo['energia']
        seres_vivos.remove(vivo)

energia_dispo = randint(10, len(seres_vivos)) + energia_reciclada

