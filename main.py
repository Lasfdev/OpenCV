import cv2
import numpy as np

# imagem = cv2.imread('duna.jpg')

# cv2.imshow('Primeira imagem ', imagem)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# print(imagem.shape)

cap = cv2.VideoCapture("/home/lais/Projetos/portfolio/OpenCV/objetos.avif")

while True:
    ret,frame = cap.read()

    if not ret:
        print('nada')
        break;

    hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    vermelho_escuro = np.array([165,50,50])
    vermelho_claro = np.array([179,255,255])
    mascara = cv2.inRange(hsv,vermelho_escuro,vermelho_claro)
    resultado = cv2.bitwise_and(frame,frame,mask=mascara)

    cv2.imshow('camera com Filtro', resultado)

    cv2.imshow('Camera Original', frame)

    if cv2.waitKey(1) & 0xFF==ord('q'):
        break;

cap.release()
cv2.destroyAllWindows()