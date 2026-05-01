from random import randint, shuffle

class SerVivo:
    def __init__(self, nome=None, energia=None, energia_max=None, idade=1, idade_max=None,gen=1):
        self.nome = nome or randint(1000,9999)
        self.energia = energia or randint(15,50)
        self.energia_max = energia_max or randint ( 70, 90 )
        self.idade = idade
        self.idade_max = idade_max or randint(75,90)
        self.gen = gen

    def reproduzir(self, parceiro,nova_gen):
        self.energia -= 10
        parceiro.energia -= 10


        filho = SerVivo(
                        nome=randint(1000,9999),
                        energia= randint ( 15, 50 ),
                        energia_max = randint ( 70, 90 ),
                        idade=1,
                        idade_max=randint ( 75, 90 ),
                        gen=nova_gen
                        )
        return filho

    def morreu(self):
        if self.energia == 0 or self.idade == self.idade_max:
            return True
        return False

    def envelhecer(self):
        self.idade += 1
        self.energia -= 5





class Ecossistema:
    def __init__(self):
        self.gen_max = 0
        self.seres_vivos = []
        self.seres_mortos = []
        self.aptos_repro = []
        self.usados = set()
        self.estoque_energia = 0
        self.dias = 0
        self.nascimentos =[]
        self.energia_total = 0


    def populacao_inicial(self, seres):
        for x in range ( seres ):
            x = SerVivo ()
            self.seres_vivos.append ( x )

    def ciclo(self):
        for ser in self.seres_vivos:
            ser.envelhecer()

    def mortos(self, ser):
        self.seres_vivos.remove(ser)
        self.seres_mortos.append(ser)

    def morte(self):
        for ser in self.seres_vivos:
            if ser.morreu():
                self.mortos(ser)

    def reproducao(self):
        self.usados = set ()
        for x in self.seres_vivos:
            if x in self.usados:
                continue
            for y in self.seres_vivos:
                if y in self.usados or x == y:
                    continue
                if x.energia >= 30 and y.energia >= 30 and x.idade >= 5 and y.idade >= 5:
                    if x.gen > y.gen:
                        nova_gen = x.gen + 1
                    else:
                        nova_gen = y.gen + 1

                        filho = x.reproduzir(y,nova_gen)
                        self.seres_vivos.append(filho)
                        self.nascimentos.append(filho)
                        self.usados.add(x)
                        self.usados.add(y)
                        break



    def energia_dispo(self):
        energia_reciclada = 0
        energia_eco = randint(15,50)
        energia_reciclada = sum(m.energia for m in self.seres_mortos)
        self.estoque_energia = energia_reciclada + energia_eco
        self.energia_total += energia_eco


    def alimentar(self):
        shuffle(self.seres_vivos)
        for ser in self.seres_vivos:
            if self.estoque_energia == 0:
                break
            energia_consumida = randint (0,10)
            if energia_consumida > self.estoque_energia:
                energia_consumida = self.estoque_energia
            ser.energia += energia_consumida
            if ser.energia > ser.energia_max:
                sobra_energia = ser.energia_max - ser.energia
                ser.energia = ser.energia_max
                self.estoque_energia += sobra_energia #para não haver disperdicio de energia no sistema
            self.estoque_energia -= energia_consumida


    def gen_max_r(self):
        self.gen_max = max(ser.gen for ser in self.seres_vivos)
        return self.gen_max



    def media(self):
        media = 0
        for ser in self.seres_vivos:
            media += ser.idade
        media = media / len(self.seres_vivos)
        return media


    def diario(self, dia):
        print(f'Se passaram {dia} dias na simulação')
        #print(f'Energia disponível -> {self.estoque_energia}')
        print(f'Seres vivos -> {len(self.seres_vivos)}')
        #print(f'Média de idade {self.media()} anos!')
        print(f'Geração atual {self.gen_max_r()}ª')
        print(f'Mortos -> {len(self.seres_mortos)}')
        print(f'Nasceram no Ecossistema -> {len(self.nascimentos)}')
        print(f'Ao decorrer dos ciclos foram geradas {self.energia_total} de energia')
