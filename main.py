import cv2
import numpy as np
import os

def visualizar_bordas_sobel(caminho_imagem):
    print(f"\n--- Aplicando Filtro Sobel em: {os.path.basename(caminho_imagem)} ---")
    
    # 1. Leitura
    img = cv2.imread(caminho_imagem)
    if img is None:
        print("Erro: Imagem não encontrada.")
        return

    # 2. Pré-processamento (Tons de cinza e Desfoque)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (3, 3), 0)

    # 3. APLICAÇÃO DO FILTRO SOBEL (Aula 3)
    # cv2.CV_64F é usado para aceitar valores negativos durante o cálculo matemático
    # ksize=3 é o tamanho da matriz do filtro (kernel)
    
    # Encontra as bordas na direção X (linhas verticais)
    sobel_x = cv2.Sobel(blurred, cv2.CV_64F, 1, 0, ksize=3)
    
    # Encontra as bordas na direção Y (linhas horizontais)
    sobel_y = cv2.Sobel(blurred, cv2.CV_64F, 0, 1, ksize=3)

    # Converte os resultados matemáticos de volta para o formato de imagem (0 a 255)
    abs_sobel_x = cv2.convertScaleAbs(sobel_x)
    abs_sobel_y = cv2.convertScaleAbs(sobel_y)

    # Combina os dois resultados (50% de peso para o X e 50% de peso para o Y)
    sobel_combinado = cv2.addWeighted(abs_sobel_x, 0.5, abs_sobel_y, 0.5, 0)

    # 4. Exibição para comparação
    cv2.imshow('1. Imagem Original', img)
    cv2.imshow('4. Sobel Combinado (X + Y)', sobel_combinado)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    caminho = os.path.join('data', 'img1.jpg')
    visualizar_bordas_sobel(caminho)