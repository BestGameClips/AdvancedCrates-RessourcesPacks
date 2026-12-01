import json, zipfile, pathlib, hashlib, struct, zlib, random
root=pathlib.Path(__file__).resolve().parents[1]; pack=root/'resourcepack'; ns=pack/'assets'/'advancedcrates'
def write(p,d):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2),encoding='utf-8')
write(pack/'pack.mcmeta',{'pack':{'description':'AdvancedCrates | Medieval','min_format':[88,0],'max_format':[88,0]}})
def png(p,base,metal,kind):
 p.parent.mkdir(parents=True,exist_ok=True); rng=random.Random(12); raw=b''
 for y in range(32):
  raw+=b'\0'
  for x in range(32):
   if kind=='metal': c=metal; d=(18 if x%8==0 or y%8==0 else -12 if x%8==7 or y%8==7 else 0)
   elif kind=='gem': c=base; d=45-4*abs(x-10)-2*abs(y-8)
   else:
    c=base; d=rng.randint(-8,8)+(12 if y%8==1 else -26 if y%8==0 else 0)+int(6*((x+2*y)%13)/13)
   raw+=bytes(max(0,min(255,v+d)) for v in c)+b'\xff'
 def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
 p.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',32,32,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b''))
def elem(a,b,t):
 return {'from':a,'to':b,'faces':{f:{'texture':'#'+t,'uv':[0,0,16,16]} for f in ['north','south','east','west','up','down']}}
def model(name,tex,parts):
 write(ns/'models'/'item'/f'{name}.json',{'textures':tex,'elements':parts,'display':{'gui':{'rotation':[25,40,0],'scale':[0.85]*3},'ground':{'scale':[0.5]*3},'thirdperson_righthand':{'scale':[0.4]*3},'firstperson_righthand':{'scale':[0.5]*3}}})
 write(ns/'items'/f'{name}.json',{'model':{'type':'minecraft:model','model':f'advancedcrates:item/{name}'}})
for name,base,metal,gem in [('common',(111,67,35),(130,125,112),(99,190,115)),('rare',(35,59,91),(174,184,193),(48,172,244)),('epic',(75,39,89),(170,120,190),(201,72,255)),('legendary',(101,43,32),(225,170,55),(255,211,61))]:
 tex={}
 for kind,col in [('wood',base),('metal',metal),('gem',gem)]:
  path=f'{name}_{kind}';png(ns/'textures'/'item'/f'{path}.png',col,metal,kind);tex[kind]=f'advancedcrates:item/{path}'
 lining=f'{name}_lining'
 png(ns/'textures'/'item'/f'{lining}.png',tuple(max(15,int(v*.48)) for v in gem),metal,'wood')
 tex['lining']=f'advancedcrates:item/{lining}'
 tex['particle']=tex['wood']
 parts=[elem([1,0,2],[15,9,14],'wood'),elem([1,9,2],[15,12,14],'wood'),elem([2,12,3],[14,14,13],'wood')]
 for x in [1,12]:
  parts.extend([elem([x,0,1.5],[x+3,12,2.2],'metal'),elem([x,0,13.8],[x+3,12,14.5],'metal'),elem([x,12,2],[x+3,14.4,14],'metal')])
 for y in [0,8.5]:
  parts.append(elem([.7,y,1.7],[15.3,y+1,14.3],'metal'))
 parts.extend([elem([6,5,0.5],[10,10,2],'metal'),elem([7,6,0],[9,8,1],'gem'),elem([6,12.5,6],[10,15,10],'gem')])
 model(name,tex,parts)
 # Separate body and lid. Lid coordinates are relative to the rear hinge at (8,9,14).
 body=[elem([1,0,2],[15,2,14],'wood'),
       elem([1,2,2],[2.5,9,14],'wood'),
       elem([13.5,2,2],[15,9,14],'wood'),
       elem([2.5,2,2],[13.5,9,3.5],'wood'),
       elem([2.5,2,12.5],[13.5,9,14],'wood'),
       elem([2.5,2,3.5],[13.5,2.25,12.5],'lining'),
       elem([2.5,2.25,3.5],[2.75,8,12.5],'lining'),
       elem([13.25,2.25,3.5],[13.5,8,12.5],'lining'),
       elem([2.75,2.25,3.5],[13.25,8,3.75],'lining'),
       elem([2.75,2.25,12.25],[13.25,8,12.5],'lining')]
 for x in [1,12]:
  body.extend([elem([x,0,1.5],[x+3,9,2.2],'metal'),elem([x,0,13.8],[x+3,9,14.5],'metal')])
 body.extend([elem([.7,0,1.7],[15.3,1,14.3],'metal'),elem([.7,8,1.7],[15.3,9,14.3],'metal'),elem([6,5,.5],[10,9,2],'metal')])
 lid=[elem([2.5,8.75,3.5],[13.5,9,12.5],'lining'),elem([1,9,2],[15,12,14],'wood'),elem([2,12,3],[14,14,13],'wood'),elem([6,12.5,6],[10,15,10],'gem')]
 for x in [1,12]:lid.append(elem([x,12,2],[x+3,14.4,14],'metal'))
 model(name+'_body',tex,body)
 model(name+'_lid',tex,lid)
 key=[elem([7,1,7],[9,10,9],'metal'),elem([4,10,6],[12,12,10],'metal'),elem([4,12,6],[6,15,10],'metal'),elem([10,12,6],[12,15,10],'metal'),elem([4,15,6],[12,16,10],'metal'),elem([9,2,7],[12,4,9],'metal'),elem([9,5,7],[11,7,9],'metal'),elem([7,12,7],[9,14,9],'gem')]
 model('key_'+name,tex,key)
 model('tag_'+name,tex,[elem([1,5,7],[15,11,9],'metal'),elem([2,6,6.8],[14,10,7],'gem')])
# Original Hysteria UI tiles, 32x32 transparent pixel art.
def ui_png(name,kind):
 p=ns/'textures'/'ui'/f'{name}.png';p.parent.mkdir(parents=True,exist_ok=True)
 raw=bytearray()
 for y in range(32):
  raw.append(0)
  for x in range(32):
   edge=min(x,y,31-x,31-y); gold=(188,137,62,255); dark=(38,25,24,255); light=(244,202,111,255)
   c=(0,0,0,0)
   if kind=='frame':
    c=gold if edge in (1,3) else dark if edge>0 else c
    if edge>4:c=(53+(x+y)%5,34,29,255)
    if min(abs(x-4),abs(x-27))+min(abs(y-4),abs(y-27))<4:c=light
   elif kind=='header':
    if 7<=y<=24 and 1<=x<=30:c=gold if y in (7,24) or x in (1,30) else dark
    if abs(x-16)+abs(y-15)<6:c=light
   elif kind=='back':
    if 5<=x<=25 and 13<=y<=18 or 4<=x<=15 and abs(y-15)<=x-4:c=light
   elif kind=='key':
    if 5<=x<=15 and 4<=y<=14 and min(x-5,15-x,y-4,14-y)<=2 or 13<=x<=17 and 12<=y<=27 or 17<=x<=23 and y in range(22,27):c=gold
   else:
    if abs(x-16)+abs(y-16)<=11:c=light if abs(x-16)+abs(y-16)>=9 else gold
   raw.extend(c)
 def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
 p.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',32,32,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b''))
 for_unused=0
for name,kind in [('frame','frame'),('header','header'),('back','back'),('keys','key'),('reward','gem')]:
 ui_png(name,kind)
 write(ns/'models'/'item'/f'ui_{name}.json',{'textures':{'tile':f'advancedcrates:ui/{name}','particle':f'advancedcrates:ui/{name}'},'elements':[elem([0,0,7.9],[16,16,8.1],'tile')],'display':{'gui':{'rotation':[0,0,0],'scale':[1,1,1]}}})
 write(ns/'items'/f'ui_{name}.json',{'model':{'type':'minecraft:model','model':f'advancedcrates:item/ui_{name}'}})
write(ns/'font'/'hysteria.json',{'providers':[{'type':'bitmap','file':'advancedcrates:ui/header.png','ascent':8,'height':10,'chars':['\ue100']}]})
# Original synthetic chimes, encoded as Ogg Vorbis by ffmpeg on CI.
import math, wave, subprocess, shutil
sounds=ns/'sounds';sounds.mkdir(exist_ok=True)
events={}
for name,notes in [('open',[196,294,392]),('rise',[392,494,587,784]),('reveal',[523,659,784,1047]),('close',[196,147]),('menu',[660,880])]:
 wav=sounds/f'{name}.wav';rate=22050;length=.85 if name!='menu' else .22
 with wave.open(str(wav),'wb') as w:
  w.setparams((1,2,rate,0,'NONE','not compressed'))
  samples=[]
  for i in range(int(rate*length)):
   t=i/rate;v=0
   for j,n in enumerate(notes):
    a=t-j*length/(len(notes)+1)
    if a>=0:v+=math.sin(2*math.pi*n*a)*math.exp(-7*a)*min(1,a*100)
   samples.append(struct.pack('<h',int(max(-1,min(1,v*.18))*32767)))
  w.writeframes(b''.join(samples))
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(wav),'-c:a','libvorbis',str(sounds/f'{name}.ogg')],check=True)
 wav.unlink()
 events[name]={'sounds':[{'name':f'advancedcrates:{name}','stream':False}]}
write(ns/'sounds.json',events)
out=root/'dist';out.mkdir(exist_ok=True); z=out/'ResourcePack.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
 for p in sorted(pack.rglob('*')):
  if p.is_file():f.write(p,p.relative_to(pack))
(out/'ResourcePack.zip.sha1').write_text(hashlib.sha1(z.read_bytes()).hexdigest()+'\n')
print(z)
