# Inverter Cor - Conversor de Imagens Escuras para Claras

Programa para inverter cores de imagens, convertendo fundos escuros em fundos brancos puros. Ideal para uso em documentos comerciais quando se utiliza o modo escuro do Windows.

## 🎯 Funcionalidades

- Inverte cores de imagens automaticamente
- Converte fundos escuros (preto/cinza) para branco puro (#FFFFFF)
- Remove perfis de cor ICC que causam variações indesejadas
- Processa múltiplas imagens em lote
- Preserva qualidade com saída em formato PNG

## 📋 Formatos Suportados

- PNG
- JPG/JPEG
- BMP
- GIF
- TIFF

## 🚀 Como Usar

### Executável (Windows)

1. Baixe o arquivo `InversaoCorImagem.exe` da pasta `dist`
2. Coloque o executável na mesma pasta das imagens que deseja processar
3. Execute o programa
4. As imagens invertidas serão salvas com o prefixo `INVERTIDO_`

### Python (Código Fonte)

```bash
# Instale as dependências
pip install pillow numpy

# Execute o script
python InversaoCorImagem.py
```

## 🛠️ Compilar Executável

Para gerar o executável a partir do código fonte:

```bash
pip install pyinstaller
pyinstaller --onefile --name InversaoCorImagem InversaoCorImagem.py
```

O executável será gerado na pasta `dist/`

## 📝 Exemplo de Uso

```
Pasta antes:
- documento.png
- imagem.jpg

Execute o programa

Pasta depois:
- documento.png
- imagem.jpg
- INVERTIDO_documento.png
- INVERTIDO_imagem.png
```

## 🔧 Tecnologias Utilizadas

- **Python 3.12**
- **PIL (Pillow)** - Processamento de imagens
- **NumPy** - Manipulação de arrays para detecção precisa de cores
- **PyInstaller** - Geração do executável

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 👤 Autor

Desenvolvido para facilitar a conversão de imagens com fundo escuro para uso em propostas comerciais.

## 🐛 Problemas Conhecidos / Soluções

### Fundo cinza ao invés de branco
✅ **Resolvido** - Implementada detecção dupla:
- Luminosidade alta (> 220)
- Cinza uniforme (variação RGB < 15)

Ambas as condições forçam o fundo para branco puro (#FFFFFF)
