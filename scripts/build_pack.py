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
def model(name,tex,parts)
 # Separate body and lid. Lid coordinates are relative to the rear hinge at (8,9,14).
 body=[elem([1,0,2],[15,9,14],'wood')]
 for x in [1,12]:
  body.extend([elem([x,0,1.5],[x+3,9,2.2],'metal'),elem([x,0,13.8],[x+3,9,14.5],'metal')])
 body.extend([elem([.7,0,1.7],[15.3,1,14.3],'metal'),elem([.7,8,1.7],[15.3,9,14.3],'metal'),elem([6,5,.5],[10,9,2],'metal')])
 lid=[elem([1,9,2],[15,12,14],'wood'),elem([2,12,3],[14,14,13],'wood'),elem([6,12.5,6],[10,15,10],'gem')]
 for x in [1,12]:lid.append(elem([x,12,2],[x+3,14.4,14],'metal'))
 model(name+'_body',tex,body)
 model(name+'_lid',tex,lid):
 write(ns/'models'/'item'/f'{name}.json',{'textures':tex,'elements':parts,'display':{'gui':{'rotation':[25,40,0],'scale':[0.85]*3},'ground':{'scale':[0.5]*3},'thirdperson_righthand':{'scale':[0.4]*3},'firstperson_righthand':{'scale':[0.5]*3}}})
 write(ns/'items'/f'{name}.json',{'model':{'type':'minecraft:model','model':f'advancedcrates:item/{name}'}})
for name,base,metal,gem in [('common',(111,67,35),(130,125,112),(99,190,115)),('rare',(35,59,91),(174,184,193),(48,172,244)),('epic',(75,39,89),(170,120,190),(201,72,255)),('legendary',(101,43,32),(225,170,55),(255,211,61))]:
 tex={}
 for kind,col in [('wood',base),('metal',metal),('gem',gem)]:
  path=f'{name}_{kind}';png(ns/'textures'/'item'/f'{path}.png',col,metal,kind);tex[kind]=f'advancedcrates:item/{path}'
 tex['particle']=tex['wood']
 parts=[elem([1,0,2],[15,9,14],'wood'),elem([1,9,2],[15,12,14],'wood'),elem([2,12,3],[14,14,13],'wood')]
 for x in [1,12]:
  parts.extend([elem([x,0,1.5],[x+3,12,2.2],'metal'),elem([x,0,13.8],[x+3,12,14.5],'metal'),elem([x,12,2],[x+3,14.4,14],'metal')])
 for y in [0,8.5]:
  parts.append(elem([.7,y,1.7],[15.3,y+1,14.3],'metal'))
 parts.extend([elem([6,5,0.5],[10,10,2],'metal'),elem([7,6,0],[9,8,1],'gem'),elem([6,12.5,6],[10,15,10],'gem')])
 model(name,tex,parts)
 key=[elem([7,1,7],[9,10,9],'metal'),elem([4,10,6],[12,12,10],'metal'),elem([4,12,6],[6,15,10],'metal'),elem([10,12,6],[12,15,10],'metal'),elem([4,15,6],[12,16,10],'metal'),elem([9,2,7],[12,4,9],'metal'),elem([9,5,7],[11,7,9],'metal'),elem([7,12,7],[9,14,9],'gem')]
 model('key_'+name,tex,key)
 model('tag_'+name,tex,[elem([1,5,7],[15,11,9],'metal'),elem([2,6,6.8],[14,10,7],'gem')])
out=root/'dist';out.mkdir(exist_ok=True); z=out/'ResourcePack.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
 for p in sorted(pack.rglob('*')):
  if p.is_file():f.write(p,p.relative_to(pack))
(out/'ResourcePack.zip.sha1').write_text(hashlib.sha1(z.read_bytes()).hexdigest()+'\n')
print(z)
