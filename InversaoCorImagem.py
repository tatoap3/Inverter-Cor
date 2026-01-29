"""
Inversor de Cores de Imagens
Converte imagens com fundo escuro para fundo branco, ideal para uso em 
documentos comerciais mantendo o Windows no modo escuro.
"""
import os
import sys
import numpy as np
from PIL import Image, ImageOps


def get_app_path():
    """
    Detecta o diretório do aplicativo.
    Retorna o diretório do executável se congelado, caso contrário o diretório do script.
    """
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def inverter_cores_imagem(img):
    """
    Inverte as cores de uma imagem garantindo fundo branco puro.
    Remove perfis de cor e força fundos escuros a se tornarem branco puro.
    
    Args:
        img: Objeto PIL.Image
        
    Returns:
        PIL.Image com cores invertidas e fundo branco puro
    """
    # Remove perfil ICC que pode causar problemas de cor
    if 'icc_profile' in img.info:
        del img.info['icc_profile']
    
    # Converte para RGB se necessário
    if img.mode == 'RGBA':
        # Para imagens com transparência
        r, g, b, a = img.split()
        rgb_img = Image.merge('RGB', (r, g, b))
        # Converte para array numpy para processamento
        img_array = np.array(rgb_img, dtype=np.float32)
        canal_alpha = a
    elif img.mode in ('L', 'P', 'CMYK', '1'):
        rgb_img = img.convert('RGB')
        img_array = np.array(rgb_img, dtype=np.float32)
        canal_alpha = None
    else:
        if img.mode != 'RGB':
            img = img.convert('RGB')
        img_array = np.array(img, dtype=np.float32)
        canal_alpha = None
    
    # Inverte as cores (255 - valor)
    img_invertida = 255.0 - img_array
    
    # CORREÇÃO DO FUNDO: Detecta e força fundos claros para branco puro
    # Calcula a luminosidade de cada pixel (média dos canais RGB)
    luminosidade = np.mean(img_invertida, axis=2)
    
    # Mascara 1: Pixels muito claros (> 220) - fundos escuros invertidos
    mascara_muito_claro = luminosidade > 220
    
    # Mascara 2: Pixels com variação de cor muito baixa (tons de cinza)
    # Calcula desvio padrão dos canais RGB - se for baixo, é cinza uniforme
    std_rgb = np.std(img_invertida, axis=2)
    mascara_cinza_uniforme = (std_rgb < 15) & (luminosidade > 200)
    
    # Combina as máscaras: se é muito claro OU cinza uniforme claro, vira branco
    mascara_fundo = mascara_muito_claro | mascara_cinza_uniforme
    img_invertida[mascara_fundo] = [255, 255, 255]
    
    # Converte de volta para uint8
    img_invertida = np.clip(img_invertida, 0, 255).astype(np.uint8)
    
    # Cria a imagem PIL
    img_final = Image.fromarray(img_invertida, mode='RGB')
    
    # Reaplica canal alpha se existir
    if canal_alpha is not None:
        img_final = Image.merge('RGBA', (*img_final.split(), canal_alpha))
    
    return img_final


def processar_pasta_local():
    """
    Processa todas as imagens na pasta do executável/script,
    invertendo suas cores e salvando com prefixo 'INVERTIDO_'.
    """
    caminho_pasta = get_app_path()
    extensoes_suportadas = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff')
    
    print(f"Buscando imagens em: {caminho_pasta}")
    print("-" * 60)
    
    # Lista arquivos que não foram previamente invertidos
    arquivos = [
        f for f in os.listdir(caminho_pasta) 
        if f.lower().endswith(extensoes_suportadas) 
        and not f.startswith('INVERTIDO_')
    ]

    if not arquivos:
        print("Nenhuma imagem nova encontrada para processar.")
        return

    contador_sucesso = 0
    contador_erro = 0

    for nome_arquivo in arquivos:
        caminho_entrada = os.path.join(caminho_pasta, nome_arquivo)
        nome_base, extensao = os.path.splitext(nome_arquivo)
        caminho_saida = os.path.join(caminho_pasta, f"INVERTIDO_{nome_base}.png")
        
        try:
            with Image.open(caminho_entrada) as img:
                # Inverte as cores da imagem
                img_final = inverter_cores_imagem(img)
                
                # Salva como PNG para preservar qualidade e fundo branco puro
                img_final.save(caminho_saida, 'PNG', quality=100, optimize=False)
                print(f"✓ Sucesso: {nome_arquivo} -> INVERTIDO_{nome_base}.png")
                contador_sucesso += 1
        except Exception as e:
            print(f"✗ Erro ao processar {nome_arquivo}: {e}")
            contador_erro += 1
    
    print("-" * 60)
    print(f"Processadas: {contador_sucesso} imagens com sucesso")
    if contador_erro > 0:
        print(f"Erros: {contador_erro} imagens")


if __name__ == "__main__":
    processar_pasta_local()
    print("\nProcessamento concluído!")
    input("Pressione Enter para sair...")
    