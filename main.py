import cv2

imagem = cv2.imread('duna.jpg')

cv2.imshow('Primeira imagem ', imagem)
cv2.waitKey(0)
cv2.destroyAllWindowns()