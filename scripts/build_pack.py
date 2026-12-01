import json, zipfile, pathlib, hashlib, struct, zlib, random
root=pathlib.Path(__file__).resolve().parents[1]; pack=root/'resourcepack'; ns=pack/'assets'/'advancedcrates'
def write(p,d):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2),encoding='utf-8')
write(pack/'pack.mcmeta',{'pack':{'description':'AdvancedCrates | Medieval','min_format':[88,0],'max_format':[88,0]}})
def png(p,base,metal):
 p.parent.mkdir(parents=True,exist_ok=True); rng=random.Random(12); raw=b''
 for y in range(32):
  raw+=b'\0'
  for x in range(32):
   c=metal if x in (0,1,7,8,23,24,30,31) or y in (0,1,15,16,30,31) else base
   d=rng.randint(-9,9)-(15 if y%5==0 else 0);raw+=bytes(max(0,min(255,v+d)) for v in c)+b'\xff'
 def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
 p.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',32,32,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b''))
for name,base,metal in [('common',(111,67,35),(130,125,112)),('rare',(49,68,99),(174,184,193)),('epic',(75,39,89),(170,120,190)),('legendary',(101,43,32),(225,170,55))]:
 png(ns/'textures'/'item'/f'{name}.png',base,metal)
 def elem(a,b):return {'from':a,'to':b,'faces':{f:{'texture':'#wood','uv':[0,0,16,16]} for f in ['north','south','east','west','up','down']}}
 write(ns/'models'/'item'/f'{name}.json',{'textures':{'wood':f'advancedcrates:item/{name}','particle':f'advancedcrates:item/{name}'},'elements':[elem([1,0,2],[15,9,14]),elem([1,9,2],[15,12,14]),elem([6,5,0],[10,10,2])],'display':{'gui':{'rotation':[25,45,0],'scale':[0.85]*3},'ground':{'scale':[0.5]*3},'thirdperson_righthand':{'scale':[0.4]*3},'firstperson_righthand':{'scale':[0.5]*3}}})
 write(ns/'items'/f'{name}.json',{'model':{'type':'minecraft:model','model':f'advancedcrates:item/{name}'}})
out=root/'dist';out.mkdir(exist_ok=True); z=out/'ResourcePack.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
 for p in sorted(pack.rglob('*')):
  if p.is_file():f.write(p,p.relative_to(pack))
(out/'ResourcePack.zip.sha1').write_text(hashlib.sha1(z.read_bytes()).hexdigest()+'\n')
print(z)
