import numpy as np
from PIL import Image
def carregar_imagem(caminho, tamanho):
    img =Image.open(caminho).convert('RGB')
    img = img.resize(tamanho)
    return np.array(img)/255.0

def salvar_imagem(array_normalizado, nome_arquivo):
    array_bytes = (array_normalizado*255).astype(np.uint8)
    img = Image.fromarray(array_bytes)
    img.save(nome_arquivo)
    print(f'Imagem Salva:{ nome_arquivo}')

def mode_multiply(base, blend):
    return base*blend

def mode_screen(base, blend):
    return 1-(1-base)*(1-blend)

def mode_overlay(base, blend):
    mask = base <0.5
    resultado_low = 2 *base*blend
    resultado_high = 1 - 2 * (1 -base) * (1-blend)
    return np.where(mask,resultado_low,resultado_high)

tamanho = (800,800)
print('Processando imagens...')
img_base = carregar_imagem('base.jpg', tamanho)
img_blend = carregar_imagem('blend.jpg', tamanho)

res_multiply = mode_multiply(img_base,img_blend)
res_screen = mode_screen(img_base,img_blend)
res_overlay = mode_overlay(img_base,img_blend)

salvar_imagem(res_multiply,'resultado_multiply.jpg')
salvar_imagem(res_screen,'resultado_screen.jpg')
salvar_imagem(res_overlay,'resultado_overlay.jpg')

print('Processo finalizado, Confira na pasta!')
