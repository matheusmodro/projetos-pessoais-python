alfabeto = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")
corte = 3
novo_alfabeto = alfabeto[corte:] + alfabeto[:corte]
palavra = str('Arroz')
#iterar o alfabeto, se der match adiciona a nova palavra o indicie correspondente do alfabeto alterado.