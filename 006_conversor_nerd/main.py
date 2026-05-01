unidades = {
    1: {"nome": "parsec", "real": "km", "fator": 3.086e13},
    2: {"nome": "força do Hulk", "real": "toneladas", "fator": 500},
    3: {"nome": "super saiyajin (nível 1)", "real": "kgf", "fator": 5000}, # 100 * 50
    4: {"nome": "anel do Sauron", "real": "anos de corrupção", "fator": 1000},
    5: {"nome": "lightsaber", "real": "MJ", "fator": 3},
    6: {"nome": "mithril (1kg)", "real": "kg de aço", "fator": 10000},
    7: {"nome": "star destroyer", "real": "toneladas", "fator": 4e6},
    8: {"nome": "kamehameha", "real": "joules", "fator": 1e9},
    9: {"nome": "vibranium (1kg)", "real": "joules absorvidos", "fator": 5e6},
    10: {"nome": "mjolnir", "real": "kg", "fator": 42}
}
conversoes = dict ()



def conversao():
    escolha = int ( input ( 'Escolha uma unidade: ' ) )
    print ( f'Você escolheu {unidades[escolha]["nome"].upper ()}' )
    quantidade = int ( input ( f'Quanto {unidades[escolha]["real"].upper ()} você quer converter? ' ) )
    resultado = unidades[escolha]["fator"] * quantidade
    print ( f'Convertendo para unidade: {unidades[escolha]["real"].capitalize ()}' )
    print ( f'A conversão é: {resultado} {unidades[escolha]["real"]}' )

    conversao_id = contador
    conver = dict (
        escolha=unidades[escolha]["nome"], quantidade=quantidade, resultado=resultado, real=unidades[escolha][
            "real"]
    )
    conversoes[conversao_id] = conver

def historico():
    print ( 'Histórico de Conversão' )
    for key, value in conversoes.items ():
        print (
            f'Conversão nº{key} - Converteu {value["quantidade"]} {value["escolha"]} para: {value["resultado"]}{value["real"]}' )

def exibir_unidades():
    for key, value in unidades.items():
        print(
            f'Unidade nº{key} - {value["nome"]}'
        )



itens_menu = {'1' : exibir_unidades,
              '2' : conversao,
              '3' : historico,}
itens_menu_lista = ('1 - exibir unidades', '2 - conversão', '3 - histórico', '4 - Sair do sistema')
def menu():
    for chave in itens_menu_lista:

        print(f'{chave.upper()}')

    entrada_menu = str (input('Escolha uma opção acima: '))
    return entrada_menu
contador = 1
#programa principal
while True:

    opcao = menu()
    if opcao == '4':
        break
    acao = itens_menu.get(opcao)
    if acao:
        acao()
    contador += 1

print('Obrigado por usar o sistema!')






