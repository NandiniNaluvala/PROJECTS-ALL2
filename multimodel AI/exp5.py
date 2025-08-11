import pytesseract
from google.colab import files
uploaded=files.upload()
#upload the image
import cv2
import numpy as np 
from PIL import Image
image=Image.open("image.jpg")
text=pytesseract.image_to_string(image)
print(text)