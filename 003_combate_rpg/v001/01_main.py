from dados import d6, d4, d12, d20
from classes import Personagem, Guerreiro
espada = dict(nome_item = 'Escalibur', tipo = 'ATK', status = 2 )
escudo = dict(nome_item = 'Escudo', tipo = 'DEF', status = 2)
#criando objetos
jogador1 = Guerreiro('Mamaco',20, 15, 15, 8,8)
jogador2 = Guerreiro('Mamaco',20, 15, 20, 8,8)

combate = True
Turno = 1
dano = jogador1.atk(20) - jogador2.ca(15)
jogador2.dano(dano)