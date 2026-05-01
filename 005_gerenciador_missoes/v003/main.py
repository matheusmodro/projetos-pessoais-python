status = ['disponivel', 'andamento', 'concluida', 'expirada']
menu_item = [
            '001 - Missões disponíveis.',
            '002 - Missões em andamento.',
            '003 - Missões concluidas.',
            '004 - Missões expiradas.',
            '005 - Criar Missão.',
            '006 - Relatório.'
            '000 - Sair do Sistema.'
            ]
missoes = {
        'caça': {'objetivo': 'caçar demonio', 'prazo': 1, 'emissor': 'guilda', 'recompensa': 'espada',
                 'status': status[0]},
        'resgate': {'objetivo': 'salvar princesa', 'prazo': 0, 'emissor': 'rei', 'recompensa': 'titulo de nobreza', 'status': status[1]},
        'exercito': {'objetivo': 'alistamento', 'prazo': 10, 'emissor': 'brigada', 'recompensa': 0, 'status': status[2]},
        'roubo': {'objetivo': 'roubar joia', 'prazo': 5, 'emissor': 'guilda', 'recompensa': 3, 'status': status[3]}
           }
data = 1



#funções bases
def listar_missao(repositorio, stts):
    for id_missao, dado in repositorio.items():
        if dado['status'] == stts:
            print ( f'{id_missao.upper()}' )
            for chave, valor in dado.items():
                print(f'{chave.capitalize()}: {valor}', end=' | ')
            print()


def select_missao():
    select = input ( 'Selecione a missão: ' ).lower ()
    missao = missoes.get ( select )  # selecionar missão
    print ( f'Missão {select.upper ()} selecionada' )
    return missao


def control_missao(repositorio):
    missao = select_missao()
    resp = input('Você concluiu a missão? ')
    if missao:
        if resp == 's':
            missao['status'] = status[2]
            print ( f'Missão atualizada para: {status[2].upper()}' )
        else:
            missao['status'] = 'andamento'
            print ( f'Missão atualizada para: {status[1].upper()}' )


def expira_missao():
    for id_missao, dado in missoes.items():
        if dado['prazo'] - data <= 0:
            dado['status'] = status[3]
            print(f'{id_missao.upper()} Expirada! Acabou o prazo para concluir...')


#funções do menu

def missoes_disp():
    listar_missao(missoes,status[0])
    controle = input('Você deseja selecionar uma missão? ').lower()
    if controle == 's':
        missao = select_missao()
        if missao:
            missao['status'] = status[1]
            print ( f'Missão atualizada para: {status[1].upper()}' )


def missoes_anda():
    listar_missao(missoes,status[1])
    controle = input ( 'Você deseja selecionar uma missão? ' ).lower ()
    if controle == 's':
        control_missao(missoes)


def missoes_conc():
    listar_missao(missoes, status[2])


def missoes_expi():
    listar_missao ( missoes, status[3] )

def criar_missao():
    global status
    print ( 'Crie a sua Missão!' )
    titulo = str ( input ( 'Qual o titulo da sua missão? ' ) ).strip ().lower ()
    missao = dict (
        objetivo=str ( input ( 'Objetivo: ' ) ).lower (),
        prazo=str ( input ( 'Prazo: [Dias] ' ) ).lower (),
        emissor=str ( input ( 'Emissor: ' ) ).lower (),
        recompensa=str ( input ( 'Recompensa: ' ) ),

        status = status[0]
    )
    missoes[titulo] = missao


def relatorio_missao():
    print('Relatório de Missões')
    print('-'*30)
    total = len ( missoes )
    disponiveis = sum ( 1 for m in missoes.values () if m['status'] == status[0] )
    andamento = sum ( 1 for m in missoes.values () if m['status'] == status[1] )
    concluidas = sum ( 1 for m in missoes.values () if m['status'] == status[2] )
    expiradas = sum ( 1 for m in missoes.values () if m['status'] == status[3] )
    print(f'Total: {len(missoes)}')
    print(f'Disponiveis: {disponiveis}')
    print(f'Em Andamento: {andamento}')
    print(f'Concluídas: {concluidas}')
    print(f'Expiradas: {expiradas}')



menu_nav = {1 : missoes_disp, 2: missoes_anda, 3: missoes_conc, 4: missoes_conc, 5: criar_missao, 6: relatorio_missao,
            0: 'sair_sist'}

def menu():
    global menu_item
    print()
    print(f'{"PAINEL DE MISSÕES!":^30}')
    print('-'*30)
    for i in menu_item:
        print(f'{i}')
    print ( '-' * 30 )
    resp = int(input('Selecione a opção: '))
    print(f'Você selecionou:{menu_item[resp-1][5:]} ')
    print( '-' * 30 )
    print ()
    return resp


while True:
    opcao = menu()
    if opcao == 0:
        print ( 'Saindo do sistema...' )
        break
    acao = menu_nav.get(opcao)
    if acao:
        acao()

    else:
        print('Opção inválida!')
    expira_missao()