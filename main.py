import cv2
import numpy as np

# imagem = cv2.imread('duna.jpg')

# cv2.imshow('Primeira imagem ', imagem)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# print(imagem.shape)

cap = cv2.VideoCapture("/home/lais/Projetos/portfolio/OpenCV/bolinhas_coloridas.mp4")

while True:
    ret,frame = cap.read()

    if not ret:
        break;

    # 1. Suaviza ruídos e reflexos bruscos antes de converter
    blur = cv2.GaussianBlur(frame, (11, 11), 0)


    hsv = cv2.cvtColor(blur,cv2.COLOR_BGR2HSV)
    vermelho_escuro = np.array([165,50,50])
    vermelho_claro = np.array([180,255,255])
    mascara = cv2.inRange(hsv,vermelho_escuro,vermelho_claro)
    resultado = cv2.bitwise_and(frame,blur,mask=mascara)

    cv2.imshow('camera com Filtro', resultado)

    cv2.imshow('Camera Original', frame)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break;

cap.release()
cv2.destroyAllWindows()