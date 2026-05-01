missoes = {'caça': {'objetivo': 'caçar Demonio', 'prazo': 1, 'emissor': 'guilda', 'recompensa': 'espada'},
           'resgate': {'objetivo': 'salvar princesa', 'prazo': 0, 'emissor': 'rei', 'recompensa': 'titulo de nobreza'},
           'exercito': {'objetivo': 'alistamento', 'prazo': 10, 'emissor': 'brigada', 'recompensa': 0}
           }


andamento = dict ()
concluida = dict ()
expirada = dict ()
menu_item = [
            '001 - Missões disponíveis.',
            '002 - Missões em andamento.',
            '003 - Missões concluidas.',
            '004 - Missões expiradas.',
            '005 - Criar Missão.'
            ]
status = ['andamento', 'concluida']

def menu():
    global menu_item
    print(f'{"PAINEL DE MISSÕES!":^30}')
    print('-'*30)
    for i in menu_item:
        print(f'{i}')
    print ( '-' * 30 )
    resp = int(input('Selecione a opção: '))
    print(f'Você selecionou:{menu_item[resp-1][5:]} ')
    print( '-' * 30 )
    return resp


def diagrama_missao(m):
    for chave, valor in m.items():
        print(f'Missão: {chave.upper()}')
        for key, value in valor.items():
            print(f'{key.capitalize()}: {value}')
        print('-'*40)



def criar_missao():
    print ( 'Crie a sua Missão!' )
    titulo = str ( input ( 'Qual o titulo da sua missão? ' ) ).strip ().lower (),
    missao = dict (
        objetivo=str ( input ( 'Objetivo: ' ) ).lower (),
        prazo=str ( input ( 'Prazo: [Dias] ' ) ).lower (),
        emissor=str ( input ( 'Emissor:   ' ) ).lower (),
        recompensa=str ( input ( 'Recompensa: ' ) ),
        status = '' )
    missoes[titulo] = missao


def selecionar_missao(m):
    select = input('Selecione a missão: ').lower()


    missao = m.get(select) #selecionar missão
    # atualizar status


    return missao

def atualiza_missao(missao):
    sts = input ( 'Você concluiu a missão? ' ).lower ().strip ()[0]
    if missao:
        if sts == 's':
            missao['status'] = 'Concluida'
            print ( f'Missão atualizada para: Concluida!' )
        else:
            missao['status'] = 'Andamento'
            print ( f'Missão atualizada para: Em Andamento...' )




def listar_missao(missao):
    for key, value in missao.items():
        print(f'{key.capitalize()}: {value}')

#sistema de progresso
for id_missao, dado in missoes.items():
    dado['status'] = ''





#menu()
diagrama_missao(missoes)

missao = selecionar_missao(missoes)
listar_missao(missao)
atualiza_missao(missao)