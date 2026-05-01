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
sobrenomes = [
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
racas = ['elfo','anão','humano', 'orc','tiefling','draconato']
sexo = ['mas', 'fem']
nomes_gerados = []
while True:
    print(' | '.join([s.upper()for s in sexo]))
    sex = input('Escolha um sexo: ').strip()
    print(' | '.join(racas).upper())
    raca = input('Escolha uma raça: ').strip()

    combinacao = [
        p['nome'] for p in nomes if p['sexo'] == sex and p['raça'] == raca
    ]

    if not combinacao:
        print('Sem combinações!')
    else:
        primeiro = str(random.choice(combinacao))
        sobrenome = str(random.choice(sobrenomes))
        print(f'Nome gerado: {primeiro.capitalize()} {sobrenome.capitalize()}')

        registro = {'nome': primeiro,'sobrenome': sobrenome}
        nomes_gerados.append(registro)

    controle =  input('Deseja gerar outro nome? [s/n]').strip().lower()[0]
    if controle != 's':
        break

with open( 'nomes.txt', 'w', encoding='utf-8' ) as arquivo:
    for item in nomes_gerados:
        linha = f'{item['nome']} {item['sobrenome']}\n'
        arquivo.write(linha)


print('Obrigado por gerar nomes conosco!')
