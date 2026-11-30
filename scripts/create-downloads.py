from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
import json,zipfile
root=Path(__file__).resolve().parent.parent
photos=json.loads((root/'app/photos.json').read_text())
import io
for category in ['complete-portfolio','Tailoring','Studio','Occasionwear','Beyond the studio']:
 target=root/'public/downloads'/('NG-'+category.lower().replace(' ','-')+'.zip')
 with zipfile.ZipFile(target,'w',zipfile.ZIP_STORED) as z:
  for p in photos:
   if category=='complete-portfolio' or p['category']==category:
    im=Image.open(root/f"public/photos/{p['id']}.webp").convert('RGB');im.thumbnail((1000,1250));buf=io.BytesIO();im.save(buf,'JPEG',quality=78,optimize=True,progressive=True)
    z.writestr(f"NG-{p['category']}-{p['id']}.jpg",buf.getvalue())
import os
font=os.environ.get('NG_FONT_PATH') or next((p for p in ['/System/Library/Fonts/Helvetica.ttc','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','C:/Windows/Fonts/arial.ttf'] if Path(p).exists()),None)
if not font:raise SystemExit('Set NG_FONT_PATH to a TrueType font file.')
def f(size):return ImageFont.truetype(font,size)
# Landscape editorial spread: cover portrait plus six complete-frame studies.
card=Image.new('RGB',(3000,2000),'#ecede5');d=ImageDraw.Draw(card)
def photo(id,box,bg='#ecede5',cover=False):
 im=Image.open(root/f'public/photos/{id}.webp').convert('RGB')
 size=(box[2]-box[0],box[3]-box[1])
 im=ImageOps.fit(im,size,centering=(.5,.15)) if cover else ImageOps.contain(im,size)
 d.rectangle(box,fill=bg)
 card.paste(im,(box[0]+(size[0]-im.width)//2,box[1]+(size[1]-im.height)//2))
photo(42,(0,0,1100,2000),bg='#111912',cover=True)
# A graduated lower caption protects the photograph and keeps the face clear.
overlay=Image.new('RGBA',card.size,(0,0,0,0));od=ImageDraw.Draw(overlay)
for y in range(1250,2000):
 alpha=int(230*(y-1250)/750);od.line((0,y,1099,y),fill=(12,21,14,alpha))
card=Image.alpha_composite(card.convert('RGBA'),overlay).convert('RGB');d=ImageDraw.Draw(card)
d.text((65,70),'NG',font=f(170),fill='#eff0e8');d.text((68,270),'THE MODEL EDIT',font=f(25),fill='#eff0e8')
d.text((65,1600),'NABIN',font=f(125),fill='#eff0e8');d.text((65,1740),'GUPTA',font=f(125),fill='#dfeeae');d.text((70,1900),'LEEDS / UNITED KINGDOM',font=f(27),fill='#d5dccd')
d.text((1190,65),'NABIN GUPTA',font=f(73),fill='#111912');d.text((1195,160),'FASHION / EDITORIAL / OCCASIONWEAR',font=f(24),fill='#59634f');d.line((1190,215,2910,215),fill='#89917c',width=2)
ids=[10,4,34,29,24,48]
for i,id in enumerate(ids):
 col=i%3;row=i//3;x=1190+col*580;y=260+row*650
 photo(id,(x,y,x+540,y+610))
d.line((1190,1580,2910,1580),fill='#89917c',width=2)
for x,label,value in [(1190,'HEIGHT','173 CM'),(1490,'CHEST','36 IN'),(1790,'WAIST','31 IN'),(2090,'HIPS','35 IN'),(2390,'SHOE','UK 7.5'),(2690,'CLOTHING','M / L')]:
 d.text((x,1620),label,font=f(18),fill='#59634f');d.text((x,1660),value,font=f(35),fill='#111912')
d.text((1190,1750),'BLACK HAIR / DARK BROWN EYES / BASED IN LEEDS',font=f(22),fill='#59634f');d.line((1190,1810,2910,1810),fill='#89917c',width=2)
d.text((1190,1850),'gnabin979@gmail.com   /   +44 7344 847656',font=f(29),fill='#111912');d.text((1190,1910),'instagram.com/i__am_nabin',font=f(25),fill='#59634f')
card.save(root/'public/downloads/NG-casting-card.jpg',quality=88,optimize=True,progressive=True)
