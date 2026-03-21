'''
Guilherme Sartori - 4680339
A lógica para desenvolver uma solução foi utilizar o algoritmo de contorno para identificar as bolinhas que constituem os dados,agrupando-as com base na proximidade para determinar quais bolinhas pertencem a cada dado, e então contar o número de bolinhas em cada grupo para obter o valor de cada dado. O resultado final é a soma total dos dados, que é exibida na imagem junto com um retângulo ao redor de cada dado e um contorno vermelho ao redor de cada bolinha para facilitar a visualização.
'''

import cv2
import numpy as np
import os
import math

data_folder = "data"
pictures = []

# Cria a lista de imagens a partir dos arquivos encontrados na pasta "data"
for img in os.listdir(data_folder):
    pictures.append(img)

# Loop para processar cada imagem encontrada na pasta
for nome_img in pictures:
    picture_path = os.path.join(data_folder, nome_img)
    
    # Leitura da imagem
    img = cv2.imread(picture_path)  

    # Redimensionamento para 70% do tamanha - melhoria na visualização sem perder muitos detalhes
    largura_img = int(img.shape[1] * 0.7)
    altura_img = int(img.shape[0] * 0.7)
    img = cv2.resize(img, (largura_img, altura_img), interpolation=cv2.INTER_AREA)

    # Processamento da imagem: conversão para escala de cinza, binarização, mediana, erosão e dilatação. Realizados teste com filtros e ajustes para melhorar a detecção dos pontos, principalmente em imagens com fundo mais claro ou mais escuro
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 230, 255, cv2.THRESH_BINARY)
    median = cv2.medianBlur(binary, 5)
    
    element = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    eroded = cv2.erode(median, element, iterations=4)
    dilated = cv2.dilate(eroded, element, iterations=3)

    # Encontra os contornos na imagem tratada para extrair as formas das bolinhas
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    dice_dots = []
    
    for i in contours:
        if 10 < cv2.contourArea(i) < 300:
            M = cv2.moments(i)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                dice_dots.append((cx, cy, i))

    # Agrupando os pontos nos dados
    dices = [] 
    
    for dot in dice_dots:
        cx, cy, contorno = dot
        group = False
        
        # Verifica se o ponto atual está próximo de algum dado já identificado (distância menor que 60 pixels)
        for dice in dices:
            px, py, _ = dice[0] 
            if math.hypot(cx - px, cy - py) < 60:
                dice.append(dot)
                group = True
                break
        
        # Se o ponto não pertence a nenhum dado existente (ou seja, é um novo dado), cria um novo grupo para ele 
        if not group:
            dices.append([dot])

    # Contagem dos dados
    dices_sum = 0
    color = (255, 0, 0) # Azul
    
    for dice in dices:
        dice_value = len(dice)
        dices_sum += dice_value
        
        # Encontra as coordenadas extremas (X e Y) dos pontos para desenhar o retângulo com uma folga de 20 pixels
        all_x = [b[0] for b in dice]
        all_y = [b[1] for b in dice]
        x_min, x_max = min(all_x) - 20, max(all_x) + 20
        y_min, y_max = min(all_y) - 20, max(all_y) + 20
        
        cv2.rectangle(img, (x_min, y_min), (x_max, y_max), color, 2)
        cv2.putText(img, str(dice_value), (x_min, y_min - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        
        # Desenha um contorno vermelho ao redor de cada bolinha detectada para facilitar a visualização
        for _, _, contorno in dice:
            cv2.drawContours(img, [contorno], -1, (0, 0, 255), 2)

    # Prepara o texto da soma total e as propriedades visuais da fonte
    sum_text = f"SOMA: {dices_sum}"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_size = 1.0
    width = 2
    
    # Calcula o tamanho exato em pixels que o texto ocupará na imagem
    (x_size_text, y_size_text), _ = cv2.getTextSize(sum_text, font, font_size, width)
    
    # Define as coordenadas para posicionar o texto no canto inferior direito com uma margem de 20 pixels
    pos_x = largura_img - x_size_text - 20
    pos_y = altura_img - 20
    
    # Insere o texto final na imagem
    cv2.putText(img, sum_text, (pos_x, pos_y), font, font_size, color, width)

    # Exibe a imagem processada com nome e RU e aguarda pressionar uma tecla para ir para a próxima
    cv2.imshow(f"Guilherme Sartori - RU: 4680339 - {nome_img}", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()