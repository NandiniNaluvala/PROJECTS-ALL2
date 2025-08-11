from transformers import BlipProcessor,BlipForConditionalGeneration
#PIL=pillow
from PIL import Image
import requests
import random
import torch
processor=BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model=BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
url="https://images.unsplash.com/photo-1602491453631-e2a5ad90a131?q"
image=Image.open(requests.get(url,stream=True).raw).convert("RGB")
#create an initialize model and fetch text
inputs=processor(image,return_tensor="pt")
output=model.generate(**inputs)
caption=processor.decode(output[0])
#create hashtags for caption
hashtags=["#tiger","#nature"]
print(caption)
print(random.choice(hashtags))