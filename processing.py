from fastai.vision.all import *
img = PILImage.create()
print(img.size)
img.to_thumb(128)