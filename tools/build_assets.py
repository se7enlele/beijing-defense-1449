"""Deterministic CC0 component composition + hand-coded Ming drawings. No image-generation service.
Requires Pillow; FFMPEG env points to a local FFmpeg executable. Never reads data.js or old SWF art.
"""
from pathlib import Path
import json, math, os, hashlib, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]; SRC=ROOT/'art-source'; ASSETS=ROOT/'kingdomrush/web/assets'
LAYOUT=json.loads((SRC/'static-sprite-layout.json').read_text(encoding='utf-8'))
C={'ink':'#302c26','wood':'#805637','gold':'#c39a50','stone':'#b4aa8a','red':'#943f32','roof':'#4b5150','blue':'#384e61'}
SOURCES=json.loads((SRC/'sources.json').read_text(encoding='utf-8')); manifest=[]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def component(name,size,tone=None):
 p=SRC/'kenney-tower-defense-kit'/name;im=Image.open(p).convert('RGBA');im=im.crop(im.getbbox())
 if tone:
  color=tuple(bytes.fromhex(tone.lstrip('#')));pixels=[]
  for r,g,b,a in im.getdata():
   light=(r*.3+g*.55+b*.15)/180;pixels.append(tuple(min(255,int(v*light)) for v in color)+(a,))
  im.putdata(pixels)
 im.thumbnail(size,Image.Resampling.LANCZOS);return im

def paste(im,name,box,tone=None):
 x,y,w,h=box;part=component(name,(w,h),tone);im.alpha_composite(part,(int(x+(w-part.width)/2),int(y+h-part.height)))

def roof(d,x,y,w):
 # Curved eaves, raised corners, repeated tile runs: new Ming-inspired construction.
 d.polygon([(x-12,y-14),(x+8,y+3),(x+w/2,y-24),(x+w-8,y+3),(x+w+12,y-14),(x+w+4,y+17),(x+w/2,y+28),(x-4,y+17)],fill=C['roof'],outline=C['ink'],width=3)
 d.line([(x-10,y-12),(x+7,y+9),(x+w/2,y+20),(x+w-7,y+9),(x+w+10,y-12)],fill='#c0b391',width=3)
 for i in range(1,9):
  px=x+i*w/9;d.line([(px,y-3-18*(1-abs(i-4.5)/4.5)),(px,y+13+9*(1-abs(i-4.5)/4.5))],fill='#737772',width=2)
 d.line([(x+w/2,y-28),(x+w/2,y-20)],fill=C['gold'],width=4)

def flag(d,x,y,color=C['red'],large=False):
 d.line([(x,y),(x,y+72 if large else y+48)],fill='#58462e',width=4)
 d.polygon([(x+2,y+3),(x+29 if large else x+20,y+8),(x+22 if large else x+15,y+27),(x+2,y+22)],fill=color,outline=C['gold'],width=2)
 d.line([(x+9,y+8),(x+9,y+19)],fill='#efd69a',width=3)

def tower(typ,tier,branch):
 im=Image.new('RGBA',(256,224));d=ImageDraw.Draw(im)
 d.ellipse((24,180,236,217),fill='#332b2440')
 paste(im,'tower-square-bottom-a.png',(20,132,216,78),'#a8956f')
 if typ=='mage':
  paste(im,'wood-structure.png',(42,120,172,77),'#8d6338')
  d.polygon([(30,163),(190,136),(232,158),(70,191)],fill='#978365',outline=C['ink'],width=3)
  for i in range(4+tier):
   x=43+i*22;y=156-i*2
   d.line([(x,y-31),(x+18,y+27)],fill='#d6bc87',width=7)
   d.line([(x+20,y-39),(x-8,y+24)],fill=C['wood'],width=7)
   d.polygon([(x+17,y-44),(x+25,y-29),(x+15,y-31)],fill='#c5cbbe',outline=C['ink'])
  for i in range(tier+2):
   x=66+i*29;d.line([(x,183),(x+4,142)],fill='#51473c',width=3);d.line([(x-7,158),(x+11,167)],fill='#51473c',width=3)
  flag(d,202,61,large=True)
  if branch:d.rectangle((185,111,208,147),fill=C['red'],outline=C['gold'],width=3)
  if branch=='necromancer':flag(d,36,69,C['red'])
 elif typ=='artillery':
  paste(im,'wood-structure.png',(44,136,168,66),'#805633')
  d.polygon([(25,182),(47,163),(173,151),(227,178),(206,197),(74,208)],fill='#afa17d',outline=C['ink'],width=3)
  for x,y in [(37,173),(61,182),(190,174),(172,187),(90,196)]:d.ellipse((x,y,x+35,y+16),fill='#bca978',outline='#6f6343',width=2)
  paste(im,'weapon-cannon.png',(43,77,167,108),'#53554c')
  if tier>1:
   d.line([(92,143),(49,102)],fill='#353a35',width=12);d.ellipse((41,95,58,111),fill='#222721',outline='#b9b491',width=3)
  if tier>2:d.line([(147,145),(108,102)],fill='#353a35',width=12)
  if branch=='mech':
   for x in [130,146,162]:d.line([(x,147),(x-30,104)],fill='#292e2a',width=8)
  flag(d,216,55,large=True)
  for x,y in [(201,196),(216,190),(191,185)]:d.ellipse((x,y,x+12,y+12),fill='#3e4540',outline='#918d73',width=2)
 else:
  # CC0 timber scaffold remains under a newly drawn Ming gatehouse facade.
  paste(im,'wood-structure.png',(41,97,178,101),'#805232')
  tall=typ=='archer';top=84-(tier-1)*12 if tall else 108
  d.polygon([(54,top),(145,top-18),(204,top+6),(204,175),(110,196),(54,177)],fill='#c2af87',outline=C['ink'],width=3)
  d.polygon([(145,top-18),(204,top+6),(204,175),(145,190)],fill='#8d8066',outline=C['ink'],width=2)
  for x in [67,103,139]:d.line([(x,top+19),(x,179)],fill=C['red'],width=8)
  if typ=='barracks':
   d.rounded_rectangle((77,135,119,190),radius=18,fill='#403a30',outline='#79513a',width=5)
   d.line([(98,146),(98,183)],fill='#a38351',width=3)
   flag(d,38,60);flag(d,215,72)
   if tier>=2:d.line([(164,129),(188,117),(192,174)],fill=C['wood'],width=5)
   if tier>=3:roof(d,70,top-30,106)
   if branch:
    d.rounded_rectangle((145,133,178,175),radius=5,fill='#494e49',outline=C['gold'],width=3)
  else:
   for x in [82,120,158]:
    d.rectangle((x,top+18,x+18,top+40),fill='#3b3c32',outline='#735b41',width=3)
    d.line([(x+8,top+32),(x-12,top+21)],fill='#373d37',width=7)
   flag(d,216,34,large=True)
   if branch=='crossbow':paste(im,'weapon-ballista.png',(50,44,127,89),'#765533')
  roof(d,37,top,175)
  if tall and tier>=3:roof(d,59,top-33,126)
  if branch=='totem':
   d.line([(197,top+15),(197,163)],fill='#67503b',width=6)
   d.polygon([(184,top+27),(210,top+27),(207,top+54),(187,top+54)],fill=C['red'],outline=C['gold'],width=2)
  d.rectangle((106,top+29,137,top+43),fill='#4c4c3d',outline=C['gold'],width=2)
 return im

def person(kind,enemy=False,cavalry=False,heavy=False,hero=False):
 im=Image.new('RGBA',(128,160));d=ImageDraw.Draw(im)
 if cavalry:
  d.ellipse((19,104,109,139),fill='#785337',outline=C['ink'],width=3)
  d.polygon([(94,111),(99,79),(111,65),(119,72),(113,91),(115,116)],fill='#8b6343',outline=C['ink'],width=3)
  for x in [31,47,83,97]:d.line([(x,128),(x-4,151)],fill='#59412e',width=7);d.line([(x-7,152),(x+2,152)],fill=C['ink'],width=5)
  d.line([(23,115),(11,141)],fill='#342b23',width=7)
  d.polygon([(39,108),(76,105),(81,132),(40,134)],fill='#945139',outline=C['gold'],width=3)
  y=0
 else:
  d.polygon([(45,115),(60,115),(58,150),(43,150)],fill='#3f4140',outline=C['ink'],width=3)
  d.polygon([(66,115),(81,115),(85,150),(69,150)],fill='#4d4840',outline=C['ink'],width=3)
  d.rounded_rectangle((38,145,59,157),radius=3,fill='#252b28');d.rounded_rectangle((69,145,91,157),radius=3,fill='#252b28')
  y=23
 coat=C['blue'] if hero else '#927345' if enemy else C['red'];armor=('#8c7452' if kind in ['EnemyBouncer','EnemyDesertWolfSmall'] else '#484f49' if heavy else '#646555') if enemy else '#63716c'
 d.polygon([(42,63+y),(79,63+y),(91,121+y),(34,121+y)],fill=coat,outline=C['ink'],width=3)
 d.line([(40,69+y),(25,102+y)],fill=coat,width=15);d.line([(80,70+y),(97,100+y)],fill=coat,width=15)
 d.ellipse((18,98+y,30,110+y),fill='#bc9870',outline=C['ink'],width=2)
 d.ellipse((91,96+y,105,109+y),fill='#bd9874',outline=C['ink'],width=2)
 if not hero:
  d.polygon([(44,68+y),(79,68+y),(82,107+y),(41,107+y)],fill=armor,outline='#303b36',width=3)
  for row in range(4):
   for col in range(4):
    xx=45+col*8;yy=75+y+row*8;d.arc((xx,yy,xx+6,yy+7),0,180,fill='#a9aa8e',width=2)
  d.ellipse((31,66+y,49,80+y),fill=armor,outline=C['gold'],width=2);d.ellipse((76,66+y,94,80+y),fill=armor,outline=C['gold'],width=2)
 d.rectangle((38,109+y,85,116+y),fill='#393e33',outline=C['gold'],width=2)
 d.ellipse((46,30+y,79,66+y),fill='#c5a17b',outline=C['ink'],width=3)
 d.arc((51,42+y,77,67+y),0,160,fill='#8c633f',width=3)
 d.line([(55,48+y),(58,48+y)],fill=C['ink'],width=2);d.line([(69,48+y),(72,48+y)],fill=C['ink'],width=2)
 if hero:
  d.rounded_rectangle((44,24+y,82,42+y),radius=7,fill='#252e32',outline='#181f21',width=2)
  d.polygon([(44,31+y),(19,27+y),(18,35+y),(44,39+y)],fill='#252e32')
  d.polygon([(82,31+y),(108,27+y),(110,35+y),(82,39+y)],fill='#252e32')
  d.polygon([(57,60+y),(69,60+y),(64,76+y)],fill='#39312c')
  d.rectangle((51,82+y,73,102+y),fill='#d2b05e',outline='#e6d09b',width=2)
  d.arc((54,87+y,70,99+y),180,350,fill='#2d4b56',width=3)
  d.rectangle((90,90+y,104,119+y),fill='#d4c79d',outline='#7e6846',width=2)
 else:
  d.polygon([(42,37+y),(48,25+y),(62,18+y),(78,27+y),(84,40+y)],fill=armor,outline=C['ink'],width=3)
  d.line([(62,19+y),(63,8+y),(72,4+y)],fill='#b56f40' if enemy else '#9f3832',width=5)
  d.line([(42,40+y),(83,40+y)],fill='#bba574' if enemy else '#b85b49',width=5)
  if enemy:d.polygon([(44,39+y),(47,61+y),(40,58+y)],fill='#685444');d.polygon([(80,39+y),(84,58+y),(77,61+y)],fill='#685444')
  if heavy:
   d.rounded_rectangle((14,79+y,44,122+y),radius=8,fill='#685943' if enemy else '#7d3d31',outline=C['gold'],width=4)
   d.line([(29,84+y),(29,116+y)],fill='#c8b78b',width=3);d.line([(18,101+y),(40,101+y)],fill='#c8b78b',width=3)
  else:
   d.line([(99,101+y),(111,27)],fill='#735639',width=4)
   d.polygon([(105,30),(112,11),(117,32)],fill='#b9beb0',outline=C['ink'],width=2)
  if kind=='EnemyDesertWolf':d.line([(45,66+y),(80,66+y)],fill='#b79860',width=6)
  if kind in ['SoldierReinforcementLevel2A','EnemyImmortal']:
   flag(d,16,17,C['red'] if not enemy else '#635033')
  if cavalry:d.line([(92,95),(119,69)],fill='#c4c5b5',width=5)
 return im

def holder():
 im=Image.new('RGBA',(256,140));d=ImageDraw.Draw(im);d.ellipse((22,75,229,131),fill='#b99d68',outline='#75633e',width=4);d.ellipse((41,86,211,121),fill='#9d895e');d.line([(137,37),(137,103)],fill='#5d5039',width=6);d.polygon([(140,32),(184,38),(172,67),(140,62)],fill=C['red'],outline='#dccb96',width=3);d.line([(153,41),(153,56)],fill='#e2d3a2',width=4);return im

def build_sprites():
 target=ASSETS/'sprites';target.mkdir(parents=True,exist_ok=True);byid={a['id']:n for n,a in LAYOUT['sprites'].items()};roles={}
 for typ,names in LAYOUT['towerNames'].items():
  for i,name in enumerate(names,1):roles[name]=(typ,i,None)
 branches={'crossbow':'archer','totem':'archer','archmage':'mage','necromancer':'mage','dwaarp':'artillery','mech':'artillery','assassin':'barracks','templar':'barracks'}
 for b,id_ in LAYOUT['branchIds'].items():roles[byid[id_]]=(branches[b],4,b)
 metadata={};sheet=Image.new('RGB',(800,650),'#e7e0d0');sd=ImageDraw.Draw(sheet)
 for index,(name,old) in enumerate(LAYOUT['sprites'].items()):
  if name in roles:
   image=tower(*roles[name]);w,h=old['width'],old['height'];origin='CC0 Kenney building/weapon components + new Ming construction drawing'
  elif name=='TowerHolder':image=holder();w,h=old['width'],old['height'];origin='new project drawing'
  else:
   image=person(name,enemy=name.startswith('Enemy'),cavalry=name in ['EnemyDesertWolf','EnemyDesertWolfSmall'],heavy=name in ['EnemyImmortal','SoldierAssassin'],hero=name=='SoldierHeroAlric');w,h=64,80;origin='new project drawing'
  output=ASSETS/old['file'];image.resize((w,h),Image.Resampling.LANCZOS).save(output)
  a={'id':old['id'],'file':old['file'],'width':w,'height':h,'frames':1,'anchorX':.5,'anchorY':1}
  if name not in roles and name!='TowerHolder':a.update(drawWidth=max(23,min(42,round(old['width']*1.3))),drawHeight=max(36,min(48,round(old['height']*1.6))))
  metadata[name]=a;manifest.append({'file':old['file'],'sha256':digest(output),'origin':origin,'license':'CC0-1.0','source_recipe':f'tools/build_assets.py::{name}','sources':[p['local_path'] for p in SOURCES if p['source_pack']=='kenney-tower-defense-kit'] if name in roles else []})
  xx=index%8*100;yy=index//8*160;thumb=image.copy();thumb.thumbnail((90,120));sheet.paste(thumb,(xx+(100-thumb.width)//2,yy),thumb);sd.text((xx+3,yy+123),str(old['id']),fill='#3c3c32')
 (ROOT/'kingdomrush/web/sprites.js').write_text('// CC0 components + project drawings. Static frames only; see docs/ASSET-PROVENANCE.md.\nglobalThis.KR_SPRITES = '+json.dumps(metadata,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
 (ROOT/'docs/static-sprites-preview.png').parent.mkdir(exist_ok=True);sheet.save(ROOT/'docs/static-sprites-preview.png')

AUDIO=[
 ('Sound_GUIButtonCommon','143.m4a','kenney-rpg-audio/metalClick.ogg','volume=0.7'),
 ('Sound_Reinforcements1','110.m4a','kenney-rpg-audio/cloth1.ogg','volume=1.4'),
 ('hero_dragon_fireball_explode','254.m4a','kenney-impact-sounds/impactMetal_heavy_000.ogg','asetrate=22050,aresample=44100,lowpass=f=1900,volume=1.0'),
 ('Sound_TowerArcherTaunt1','80.m4a','kenney-impact-sounds/impactMetal_medium_000.ogg','asetrate=33075,aresample=44100,volume=0.9'),
 ('archmage_attack','385.m4a','kenney-rpg-audio/knifeSlice.ogg','volume=0.9'),
 ('Sound_ArrowRelease2','172.m4a','kenney-impact-sounds/impactMetal_light_000.ogg','volume=0.7'),
 ('music_Desert_Prep','212.mp3','oga-music/exploration.mp3','loudnorm=I=-22:TP=-2:LRA=9'),
 ('music_Desert_Battle','213.mp3','oga-music/battle.ogg','loudnorm=I=-22:TP=-2:LRA=9'),
 ('music_Victory_Theme','202.mp3','kenney-music-jingles/jingles_PIZZI00.ogg','loudnorm=I=-18:TP=-2:LRA=8')]
def build_audio():
 ffmpeg=os.environ.get('FFMPEG','ffmpeg');(ASSETS/'audio').mkdir(exist_ok=True);mapping={}
 for symbol,filename,source,filters in AUDIO:
  out=ASSETS/'audio'/filename;sourcefile=SRC/source;codec='aac' if out.suffix=='.m4a' else 'libmp3lame'
  subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-i',str(sourcefile),'-vn','-af',filters,'-ar','44100','-ac','2','-c:a',codec,'-b:a','128k',str(out)],check=True)
  mapping[symbol]='audio/'+filename;manifest.append({'file':'audio/'+filename,'sha256':digest(out),'origin':'CC0 audio, reencoded/mixed level for game playback','license':'CC0-1.0','sources':['art-source/'+source],'filters':filters,'sound_id':symbol})
 (ROOT/'kingdomrush/web/sounds.js').write_text('// CC0 audio mapping. See docs/ASSET-PROVENANCE.md.\nglobalThis.KR_SOUNDS = '+json.dumps(mapping,separators=(',',':'))+';\n',encoding='utf-8')
if __name__=='__main__':
 build_sprites();build_audio()
 for name in ['2347.png','2344.png','2341.png']:
  p=ASSETS/'images'/name;manifest.append({'file':'images/'+name,'sha256':digest(p),'origin':'user-provided newly made battlefield, explicitly retained','license':'user-provided; not reclassified as CC0'})
 (ASSETS/'provenance.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
 print('Built 30 static sprites and 9 CC0 audio files; retained three map hashes.')
