from transformers import BlipProcessor,BlipForQuestionAnswering
from PIL import Image
import requests
url="https://images.unsplash.com/photo-1602491453631-e2a5ad90a131?q"
image=Image.open(requests.get(url,stream=True).raw).convert("RGB")
#create and process model
processor=BlipProcessor.from_pretrained("Salesforce/blip-vqa-base")
model=BlipForQuestionAnswering.from_pretrained("Salesforce/blip-vqa-base").eval()
#Ask question about image
question="what is name of the animal"
inputs=processor(image,question,return_tensors="pt")
output=model,generate(**input)
answer=process.decode(output[0],skip_special_tokens=True)
print(question)
print(answer)
