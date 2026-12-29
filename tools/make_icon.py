"""Makes every icon size from art/icon.png (128x128: the Sun in the astronaut's visor. Boss's idea, drawn in Gemini, cleaned up here). Needs Pillow."""
import pathlib
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[1]
i=Image.open(R/'art/icon.png').convert('RGB');b=i.resize((1152,1152),0)
i.resize((512,512),0).save(R/'icons/icon-512.png')
for n,f in((192,'icon-192'),(180,'icon-180'),(32,'favicon-32')):b.resize((n,n),Image.LANCZOS).save(R/f'icons/{f}.png')
