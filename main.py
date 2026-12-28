import cv2
import numpy as np

imagem = cv2.imread('duna.jpg',0)
sobel_x = cv2.Sobel(imagem, cv2.CV_64F,1,0,ksize=3)
sobel_y = cv2.Sobel(imagem, cv2.CV_64F,0,1,ksize=3)
sobel_xy = cv2.Sobel(imagem,cv2.CV_64F,1,1,ksize=3)

cv2.imshow('Dev - Primeira imagem', imagem)
cv2.imshow('Sobel X', sobel_x)
cv2.imshow('Sobel Y', sobel_y)
cv2.imshow('Sobel Completo', sobel_xy)

cv2.waitKey(0)
cv2.destroyAllWindows()