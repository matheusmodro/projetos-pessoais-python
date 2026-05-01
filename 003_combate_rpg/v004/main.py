import copy

jogador1 = dict(nome='Onça', vida=200, atk=15, ca=25, status=[])
jogador2 = dict(nome='Macaco', vida=200, atk=15, ca=25, status=[])

queimadura = dict(nome='queimadura', efeito='dano', tipo='debuff', bonus=5, duracao=4)

turno = 1
combate = True

while combate:
    print(f'\n ======= TURNO {turno} =======')

    # Aplicando efeito no turno 1
    if turno == 1:
        efeito_copia = copy.deepcopy(queimadura)
        jogador2["status"].append(efeito_copia)
        print(f"{jogador1['nome']} aplicou {efeito_copia['nome']} em {jogador2['nome']}!")

    # Processando efeitos ativos
    if jogador2['status']:
        for efeito in jogador2["status"][:]:
            if efeito['efeito'] == 'dano':
                jogador2['vida'] -= efeito['bonus']
                print(f"{jogador2['nome']} sofre {efeito['bonus']} de {efeito['nome']}! Vida: {jogador2['vida']}")

            efeito['duracao'] -= 1
            if efeito['duracao'] == 0:
                print(f"{efeito['nome']} acabou em {jogador2['nome']}")
                jogador2['status'].remove(efeito)

    # Checar fim de combate
    if jogador2["vida"] <= 0:
        print("Fim do combate!")
        combate = False
        break

    turno += 1

print('fim dos turnos')
