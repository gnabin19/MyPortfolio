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
card=Image.new('RGB',(2400,1600),'#edf0e5');d=ImageDraw.Draw(card)
def photo(id,box):
 im=Image.open(root/f'public/photos/{id}.webp');im=ImageOps.contain(im,(box[2]-box[0],box[3]-box[1]));d.rectangle(box,fill='#dce0d4');card.paste(im,(box[0]+(box[2]-box[0]-im.width)//2,box[1]+(box[3]-box[1]-im.height)//2))
photo(42,(30,30,970,1570));d.rectangle((30,1280,970,1570),fill='#111912');d.text((75,1310),'NG',font=f(125),fill='#dfeeae');d.text((320,1350),'NABIN GUPTA',font=f(50),fill='#edf0e5');d.text((325,1425),'LEEDS / UNITED KINGDOM',font=f(24),fill='#bbc4ad')
d.text((1030,55),'NG / NABIN GUPTA',font=f(43),fill='#111912');d.text((1030,120),'FASHION  /  EDITORIAL  /  COMMERCIAL',font=f(23),fill='#56614d')
for id,box in zip([10,4,34,29],[(1030,200,1660,710),(1700,200,2330,710),(1030,750,1660,1260),(1700,750,2330,1260)]):photo(id,box)
d.text((1030,1310),'HEIGHT 173 CM   CHEST 36″   WAIST 31″   HIPS 35″',font=f(27),fill='#111912');d.text((1030,1360),'SHOE UK 7.5   CLOTHING M / L   HAIR BLACK   EYES DARK BROWN',font=f(24),fill='#111912');d.line((1030,1420,2330,1420),fill='#aab09f',width=2);d.text((1030,1460),'gnabin979@gmail.com   /   +44 7344 847656',font=f(28),fill='#111912');d.text((1030,1510),'instagram.com/i_am_nabin',font=f(25),fill='#56614d')
card.save(root/'public/downloads/NG-casting-card.jpg',quality=86,optimize=True,progressive=True)
