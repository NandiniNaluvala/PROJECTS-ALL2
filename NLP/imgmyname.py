from wordcloud import WordCloud
import matplotlib.pyplot as plt 
import numpy as np 
from PIL import Image
name="Spandana"
text=(name+' ') * 10000
mask=np.array(Image.open("heart_img.webp"))
wordcloud=WordCloud(background_color='white',mask=mask,contour_color="black",contour_width=0.5,colormap="Reds").generate(text)
plt.figure(figsize=(8,8))
plt.imshow(wordcloud,interpolation='bilinear')
plt.axis("off")
plt.show()