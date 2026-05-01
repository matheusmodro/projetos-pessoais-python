from time import sleep

from classes import Ecossistema
eco = Ecossistema()
dia = 1

dias = int(input('Quantos dias você quer simular? '))
seres = int (input('Quantas seres você quer simular? [minimo 2]'))

eco.populacao_inicial(seres)
while True:
    #print ( f'Dia {dia}' )
    eco.reproducao()
    eco.energia_dispo()
    eco.alimentar()
    eco.morte()
    eco.ciclo()
    dia += 1

    if dia == dias:
        break
print(f'Carregando dados..')
sleep(2)
print()
eco.diario(dias)