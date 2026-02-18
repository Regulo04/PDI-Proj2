import sys
import timeit
import numpy as np
import cv2

INPUT_IMAGE =  'b01 - Original.bmp'
TAM_JANELA = 7
def blurIntegral(img):
    copImg = np.copy(img)
    imgBuffer = np.copy(img)
    row, col, cor =copImg.shape
    tam = int(TAM_JANELA/2)
    for ch in range (cor):
        for y in range (row):
            imgBuffer [y,0,ch] = img[y,0,ch]
            for x in range (1, col):
                imgBuffer[y,x,ch] += imgBuffer[y,x-1,ch]
        for y in range (1, row):
            for x in range (col):
                imgBuffer[y,x,ch] += imgBuffer[y-1,x,ch]
        for y in range(row):
            for x in range(col):         
                cima = max(y - tam, 0)
                baixo = min(y + tam, row - 1)
                esquerda = max(x - tam, 0)
                direita = min(x + tam, col - 1) 
                
                p1 = imgBuffer[baixo, direita, ch]
                if esquerda > 0:
                    p2 = imgBuffer[baixo, esquerda - 1, ch]
                else:
                    p2=0    
                if cima > 0:
                    p3 = imgBuffer[cima - 1, direita, ch]
                else :
                    p3=0
                if cima > 0 and esquerda > 0:
                    p4 = imgBuffer[cima - 1, esquerda - 1, ch]
                else:
                    p4=0
                   
                soma = p1 - p2 - p3 + p4
                
                area = (baixo - cima + 1) * (direita - esquerda + 1)
                copImg[y, x, ch] = soma / area           
    return copImg
def blurSeparado(img):
    copImg = np.copy(img)
    imgBuffer = np.copy(img)
    row, col, cor =copImg.shape
    tam = int(TAM_JANELA/2) 
    for c in range(cor):
        for y in range(tam, row - (tam) ):
            for x in range(tam, col - (tam)):
                #print(f"row {y} col {x}")
                soma=0
                for y1 in range(y-tam, y+tam+1):           
                    
                        soma += img[y1,x,c]
                imgBuffer[y, x,c] = soma / (2 * tam + 1)
                
    for c in range(cor):
        for y in range(tam, row - (tam) ):
            for x in range(tam, col - (tam)):
                #print(f"row {y} col {x}")
                soma=0
                for x1 in range(x-tam, x+tam+1):           
                        soma += imgBuffer[y,x1,c]
                copImg[y, x,c] = soma / (2 * tam + 1)            
    return copImg
    
def blurIngenuo(img):
    copImg = np.copy(img)
    row, col, cor =copImg.shape
    tam = int(TAM_JANELA/2) 
    
    print(TAM_JANELA)
    for c in range(cor):
        for y in range(tam, row - (tam) ):
            for x in range(tam, col - (tam)):
                #print(f"row {y} col {x}")
                soma=0
                for y1 in range(y-tam, y+tam+1):           
                    for x2 in range(x -tam, x + tam+1):
                        soma += img[y1,x2,c]
                copImg[y, x,c] = soma / ((2 * tam + 1) ** 2)
    return copImg
def main ():
    # Abre a imagem em escala de cinza.
    img = cv2.imread (INPUT_IMAGE, cv2.IMREAD_COLOR)
    if img is None:
        print ('Erro abrindo a imagem.\n')
        sys.exit ()
      
    img = img.reshape ((img.shape [0], img.shape [1], img.shape[2])) 
    img = img.astype (np.float32) / 255  
    #imgBlur = blurIngenuo(img)
    #imgBlur = blurSeparado(img)  
    imgBlur = blurIntegral(img)
    iblur = cv2.blur(img, (7,7))
    cv2.imwrite ('01 - .png', imgBlur*255)
    cv2.imwrite ('02 - .png', iblur*255)


if __name__ == '__main__':
    main ()        