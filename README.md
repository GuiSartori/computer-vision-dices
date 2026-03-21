# Computer Vision: Dice Face Counter 🎲

Este projeto utiliza técnicas clássicas de Visão Computacional para identificar, agrupar e somar os valores das faces de dados em uma imagem.

## 🎯 Objetivo
Automatizar a contagem de pontos em dados físicos utilizando Python e OpenCV, lidando com desafios de iluminação, reflexos no material translúcido dos dados e posicionamento aleatório.

## 🛠️ Tecnologias e Técnicas Utilizadas
- **Python 3 & OpenCV**
- **Limiarização (Thresholding):** Isolamento das áreas de alto brilho (pontos brancos).
- **Filtros Espaciais (Median Blur):** Remoção de ruídos "sal e pimenta".
- **Morfologia Matemática (Erosão e Dilatação):** Destruição de falsos reflexos e reconstrução das áreas de interesse puras.
- **Extração de Características (FindContours & Moments):** Cálculo do centro de massa de cada ponto detectado.
- **Lógica de Agrupamento Espacial:** Utilização de distância Euclidiana (Teorema de Pitágoras) para agrupar os pontos pertencentes ao mesmo dado.

## 🚀 Como Executar
1. Clone o repositório.
2. Certifique-se de ter as bibliotecas instaladas (`pip install opencv-python numpy`).
3. Execute o script `main.py`. As imagens na pasta `/data` serão processadas sequencialmente. Pressione qualquer tecla para avançar para a próxima imagem.
