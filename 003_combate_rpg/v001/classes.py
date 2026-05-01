def bonus_pn(atri):
    return (atri - 8) // 2 -1
class Personagem:
    def __init__(self,nome,forc, agil, const, inte, sabe ):
        #ficha
        self.nome=nome.upper()
        self.const = const
        self.forc = forc
        self.inte = inte
        self.sabe = sabe
        self.agil = agil

        #inventário e status
        self.itens = []
        self.equipado = 0
        self.status = []

        #nivel
        self.nivel = int (1)     #pontos totais por nivel == 5
        self.xp = 0         #variavel temporaria
        self.pontos = 0     #variavel temporaria
        self.ponto_total = 60
        pontos = self.const + self.forc + self.inte + self.sabe + self.agil
        if pontos < self.ponto_total:
            raise ValueError
        if self.nivel == 1:
            self.ponto_total = 60
        elif self.nivel > 1:
            for n in self.nivel:
                self.ponto_total += 5


    def ganho_xp(self,quantidade):
        self.xp += quantidade
        print(f'{self.nome} ganhou {quantidade} XP!')
        self.verficar_lv_up()


    def verficar_lv_up(self):
        fator_level = 100
        for x in range (self.nivel):
            if x < 1:
                fator_level += 50
        xp_per_level = self.xp * fator_level
        if self.xp <= xp_per_level:
            self.level_up(self.xp)


    def level_up(self, xp_atual):
        self.nivel += 1
        self.xp -= xp_atual
        print(f'{self.nome} Subiu de nivel, agora está no {self.nivel} nível!')
        self.pontos += 5
        self.points()


    def points(self):
        while True:
            atributo = input ( 'Qual atributo você quer upar? [forc, agil, const, inte, sabe]: ' )
            quantidade = int ( input ( f'Quantos pontos você deseja adicionar a {atributo}: ' ) )
            if quantidade <= self.pontos:
                setattr(self, atributo, getattr(self,atributo) + quantidade)
            self.pontos -= quantidade
            if self.pontos == 0:
                break


    def inventario(self, item):
        self.itens.append(item)


    def abrir_inv(self):
        if not self.itens:
            print('Inventário Vazio!')
        else:
            print(f'Inventário do {self.nome}')
            for item in self.itens:
                print ( f"- {item['nome_item']} Tipo: {item['tipo']} (Status: {item['status']}) " )


    def equipar(self,item):
        if item in self.itens:
            self.equipado = item['status']
        else:
            print('Item não encontrado')
        print(f'Você equipou o {item['nome_item'].upper()} e tem o efeito de {self.equipado}')


    def desquipar(self,item):
        if item in self.itens:
            self.equipado = []


    def pv(self, bonus = 0):
        if self.nivel == 1:
            pv = 10 + bonus_pn ( self.const )
        else:
            pv = 10 + ( bonus * self.nivel + bonus_pn ( self.const ) )
        print(f'{pv} Pontos de Vida')
        return pv


    def ca(self, atributo):
        ca = 10 + bonus_pn ( atributo )
        bonusCA = 0
        for item in self.itens:
            if item['tipo'] == 'DEF':
                bonusCA = item['status']
        #print( f'CA = {ca , bonusCA}')
        return ca + bonusCA


    def atk(self, atributo):
        atk = bonus_pn( atributo )
        bonusATK = 0
        for item in self.itens:
            if item['tipo'] == 'ATK':
                bonusATK = item['status']
        #print( f'ATK = {atk ,  bonusATK}')
        return atk + bonusATK


    def dano(self, dano):
        life = self.pv() + dano
        if life == 0:
            self.morte()
        print(f'dano sofrido {dano}')
        print(f'PV Atual {life}')


    def morte(self):
        print(f'O personagem: {self.nome} morreu...')
        print('lamentamos')
        return True


    def adicionar_status(self, status, turnos):
        self.status.append ( status )
        for efeito in status:
            print(f' O efeito {efeito['nome']} que: {efeito['descricao']} foi aplicado em {self.nome} e tem duração'
                  f' {turnos} turnos')


    #ler turnos do status e virar o range do laço de 





#herdeiros
class Guerreiro(Personagem):
    def pv(self,bonus=6):
        return  super().pv ( bonus = 6 )


    def atk(self, atributo):

        return  super().atk( atributo = self.forc )


    def ca(self, atributo):
        return super().ca( self.agil )



    def ficha(self):
        print()
        print(f'{self.nome}: Guerreiro')
        print(f'Nível: {self.nivel}')
        print(f'Pontos de Vida {self.pv ()}' )
        print(f'CA: {self.ca(self.agil)}  | ATK: {self.atk(self.forc)}' )
        print(f'Atributos:')
        print(f'Força: {self.forc:.>}')
        print(f'Agilidade: {self.agil:.>}')
        print(f'Constituição: {self.const:.>}')
        print(f'inteligencia: {self.inte:.>}')
        print(f'Sabedoria: {self.sabe:.>}')



class Mago(Personagem):
    def PV(self):
        if self.nivel == 1:
            pv =  6 + bonus_pn ( self.const )
        else:
            pv = 6 + ( 4 * bonus_pn( self.const ) )
        return pv


    def ca(self):
        return 10 + bonus_pn ( self.agil )


    def ficha(self):
        print()
        print(f'{self.nome}')
        print(f'{Mago}')
        print(f'Nível: {self.nivel}')
        print(f'Pontos de Vida {self.PV()}')
        print(f'CA: {self.ca}' )
        print(f'Atributos:')
        print(f'Força: {self.forc:.>}')
        print(f'Agilidade: {self.agil:.>}')
        print(f'Constituição: {self.const:.>}')
        print(f'inteligencia: {self.inte:.>}')
        print(f'Sabedoria: {self.sabe:.>}')



class Curandeiro(Personagem):
    def PV(self):
        if self.nivel == 1:
            pv = 8 + bonus_pn ( self.const )
        else:
            pv = 8 + (5 * self.nivel + bonus_pn ( self.const ))
        return pv


    def ca(self):
        return 10 + bonus_pn ( self.agil )


    def ficha(self):
        print()
        print(f'{self.nome}')
        print(f'{Curandeiro}')
        print(f'Nível: {self.nivel}')
        print(f'Pontos de Vida {self.PV()}')
        print(f'CA: {self.ca}' )
        print(f'Atributos:')
        print(f'Força: {self.forc:.>}')
        print(f'Agilidade: {self.agil:.>}')
        print(f'Constituição: {self.const:.>}')
        print(f'inteligencia: {self.inte:.>}')
        print(f'Sabedoria: {self.sabe:.>}')



class Tank(Personagem):
    def PV(self):
        if self.nivel == 0:
            pv = 12 + bonus_pn ( self.const )
        else:
            pv = 12 + ( 7 * self.nivel + bonus_pn( self.const ))
        return pv


    def ca(self):
        return 10 + bonus_pn ( self.agil )


    def ficha(self):
        print()
        print(f'{self.nome}')
        print(f'{Tank}')
        print(f'Nível: {self.nivel}')
        print(f'Pontos de Vida {self.PV()}')
        print(f'CA: {self.ca}' )
        print(f'Atributos:')
        print(f'Força: {self.forc:.>}')
        print(f'Agilidade: {self.agil:.>}')
        print(f'Constituição: {self.const:.>}')
        print(f'inteligencia: {self.inte:.>}')
        print(f'Sabedoria: {self.sabe:.>}')