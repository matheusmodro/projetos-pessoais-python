missoes = dict()
missoes_disp = dict()
andamento = dict ()
concluida = dict ()
expirada = dict ()


def menu():
    print('Missões')
    return opcao


def criar_missao():
    print('Criando missao!')

def listar_missao(missao, msg):
    print(f'Acesando {msg}')
    print('Listando missão!')

def status_missao(missao): #sistema de progresso
    status = input('Você concluiu a missão? ')
    if missao:
        if status == 's':
            missao['status'] = 'Concluida'
            print ( f'Missão atualizada para: Concluida!' )
        else:
            missao['status'] = 'Andamento'
            print ( f'Missão atualizada para: Em Andamento...' )

    print('Status missão')
    return None


def selecionar_missao(dicionario):
    select = input ( 'Selecione a missão: ' ).lower ()
    missao = dicionario.get ( select )  # selecionar missão
    return missao


def sair():
    print('Saindo do sistema...')
    return False


def missao_andamento():
    listar_missao ( andamento, 'Missões em andamento' )
    controle = input('Deseja alterar uma missão? ').lower()[0]
    if controle == 's':
        status_missao(selecionar_missao(andamento))
        return None
    else:
        return None


def missao_disp():
    listar_missao ( missoes_disp, 'Missões disponiveis' )
    controle = input ( 'Deseja fazer qual missão? ' ).lower()[0]
     #colocar missao em andamento e tirar de disponivel






menu_missoes = [ missao_disp(),       #status disponivel
                 missao_andamento(),  #status andamento
                 listar_missao(concluida,     'concluida'),
                 listar_missao(expirada,      'expiradas'),
                 criar_missao(),
                 sair()
                ]

while True:
   
    opcao = input('Escolha a sua opção!')
    acao = menu_missoes[opcao]
    if acao:
        acao()

