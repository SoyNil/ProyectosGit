from PIL import Image, ImageFilter, ImageOps
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Cargar imagen
image_path = "Imagen de WhatsApp 2025-08-31 a las 13.58.56_d6f7be05.jpg"
img = cv2.imread(image_path)

# Convertir a escala de grises
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detectar bordes con Canny
edges = cv2.Canny(gray, 80, 200)

# Invertir para que se vea blanco sobre negro
edges_inv = cv2.bitwise_not(edges)

# Mostrar resultado
plt.imshow(edges_inv, cmap="gray")
plt.axis("off")
plt.show()
