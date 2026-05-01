import random
nomes = [
    {'nome': 'ana', 'raça': 'elfo', 'sexo': 'fem'},
    {'nome': 'pedro', 'raça': 'anão', 'sexo': 'mas'},
    {'nome': 'lyra', 'raça': 'humano', 'sexo': 'fem'},
    {'nome': 'doran', 'raça': 'orc', 'sexo': 'mas'},
    {'nome': 'selene', 'raça': 'draconato', 'sexo': 'fem'},
    {'nome': 'kael', 'raça': 'tiefling', 'sexo': 'mas'},
    {'nome': 'miriel', 'raça': 'elfo', 'sexo': 'fem'},
    {'nome': 'torvak', 'raça': 'anão', 'sexo': 'mas'},
    {'nome': 'isolde', 'raça': 'humano', 'sexo': 'fem'},
    {'nome': 'ragnar', 'raça': 'orc', 'sexo': 'mas'},
    {'nome': 'elyra', 'raça': 'elfo', 'sexo': 'fem'},
    {'nome': 'baldric', 'raça': 'humano', 'sexo': 'mas'},
    {'nome': 'seraphine', 'raça': 'draconato', 'sexo': 'fem'},
    {'nome': 'korran', 'raça': 'orc', 'sexo': 'mas'},
    {'nome': 'vaelis', 'raça': 'tiefling', 'sexo': 'fem'},
    {'nome': 'thrain', 'raça': 'anão', 'sexo': 'mas'},
    {'nome': 'althea', 'raça': 'elfo', 'sexo': 'fem'},
    {'nome': 'garruk', 'raça': 'orc', 'sexo': 'mas'},
    {'nome': 'meliora', 'raça': 'humano', 'sexo': 'fem'},
    {'nome': 'cedric', 'raça': 'humano', 'sexo': 'mas'}
]
SOBRENOMES = [
    "Sombrasangue",
    "Cortaferro",
    "Luzdourada",
    "da Lua Cheia",
    "Martelo de Pedra",
    "Chama Eterna",
    "Ventofrio",
    "Olho de Corvo",
    "Coração de Leão",
    "Sussurro Sombrio",
    "Punho de Aço",
    "Filho do Trovão",
    "Laminanegra",
    "Escudoprata",
    "do Vale Oculto",
    "Mão Rubra",
    "da Tempestade",
    "Guardachamas",
    "Quebraossos",
    "Estrela Errante"
]
RACAS = ['elfo','anão','humano', 'orc','tiefling','draconato']
SEXO = ['mas', 'fem']
nomes_gerados = []




while True:
    #escolher sexo
    print ( ' | '.join ( [s.upper () for s in SEXO] ) )
    while True:
        sex = input ( 'Escolha um sexo: ' ).strip ()
        try:
            if not sex:
                raise ValueError('Escolha uma opção!')
            if sex not in SEXO:
                raise ValueError('Opção não disponível')
        except ValueError as e:
            print(f'Erro: {e}. Tente novamente')
        else:
            break

    # escolher raça
    print ( ' | '.join ( RACAS ).upper () )
    while True:
        raca = input ( 'Escolha uma raça: ' ).strip ()
        try:
            if not raca:
                raise ValueError ( 'Escolha uma opção!' )
            if raca not in RACAS:
                raise ValueError ( 'Opção não disponível' )
        except ValueError as e:
            print(f'Erro: {e}. Tente novamente')
        else:
            break

    #combinacao
    combinacao = [
        p['nome'] for p in nomes if p['sexo'] == sex and p['raça'] == raca
    ]
    if not combinacao:
        print ( 'Sem combinações!' )
    else:
        primeiro = str ( random.choice ( combinacao ) )
        sobrenome = str ( random.choice ( SOBRENOMES ) )
        print ( f'Nome gerado: {primeiro.capitalize ()} {sobrenome.capitalize ()}' )

        registro = {'nome': primeiro, 'sobrenome': sobrenome, 'sexo': sex, 'raça': raca}
        nomes_gerados.append ( registro )




    #continuar gerando
    continuar =  input('Deseja gerar outro nome? [s/n]').strip().lower()[0]
    while True:
        try:
            if not continuar:
                raise ValueError ( 'Escolha uma opção!' )
            if continuar != 'sn':
                raise ValueError('Opção Errada!')
        except ValueError as e:
            print(f'Erro: {e}. Tente novamente!')
        else:
            break
    if continuar != 's':
        break



#salvar doc
with open( 'nomes.txt', 'w', encoding='utf-8' ) as arquivo:
    for item in nomes_gerados:
        linha = f'{item['nome']} {item['sobrenome']} {item['raça']} {item['sexo']}\n'
        arquivo.write(linha)


print('Obrigado por gerar nomes conosco!')
