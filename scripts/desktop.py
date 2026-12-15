"""Generate Openbox bindings, menu and theme marks in the staged tree."""
from pathlib import Path
import xml.etree.ElementTree as ET
import struct,zlib,math
root=Path('stage')
share=root/'usr/share/szach'
conf=root/'home/player/.config/openbox'
conf.mkdir(parents=True,exist_ok=True)
apps=[('Welcome','welcome','space'),('Terminal','terminal','Return'),('Files','files','e'),('Editor','editor','n'),('Calculator','calc','c'),('System','system','i'),('Settings','settings','s'),('Chess','chess','g'),('Power','power','Escape')]
ns='http://openbox.org/3.4/rc'
ET.register_namespace('',ns)
rc=ET.parse(root/'etc/xdg/openbox/rc.xml')
def find(name):return rc.find('.//{*}'+name)
theme=find('theme')
theme.find('{*}name').text='Gambit'
theme.find('{*}titleLayout').text='LIMC'
for f in theme.findall('{*}font'):
    f.find('{*}name').text='Inter'
    f.find('{*}size').text='10'
find('desktops').find('{*}number').text='1'
keys=find('keyboard')
for b in list(keys):
    if b.get('key')=='W-e' or b.find('.//{*}action[@name="Execute"]') is not None:keys.remove(b)
menu=ET.Element('openbox_menu',xmlns='http://openbox.org/3.4/menu')
main=ET.SubElement(menu,'menu',id='root-menu',label='SzachLinux')
ET.SubElement(main,'separator',label='SzachLinux   /   Gambit')
for name,app,key in apps:
    command='/usr/local/bin/'+('terminal' if app=='terminal' else 'szach '+app)
    b=ET.SubElement(keys,'keybind',key='W-'+key)
    if app=='power':ET.SubElement(main,'separator')
    it=ET.SubElement(main,'item',label=name,icon=str('/usr/share/szach/'+('rook' if app in ('welcome','chess') else app)+'.png'))
    for el in (b,it):ET.SubElement(ET.SubElement(el,'action',name='Execute'),'command').text=command
rc.write(conf/'rc.xml',encoding='utf-8')
ET.ElementTree(menu).write(conf/'menu.xml',encoding='utf-8')
# Optical 24-unit grid. Supersample the shared line icons and solid rook.
box=[(4,3),(20,3),(20,21),(4,21),(4,3)]
icons={
'terminal':[[(3,4),(21,4),(21,20),(3,20),(3,4)],[(7,9),(10,12),(7,15)],[(13,15),(17,15)]],
'files':[[(2,6),(2,19),(22,19),(22,8),(12,8),(10,5),(2,5),(2,6)],[(2,10),(22,10)]],
'editor':[box,[(8,8),(16,8)],[(8,12),(16,12)],[(8,16),(13,16)]],
'calc':[box,[(8,8),(16,8)]]+[[(x,y),(x+.25,y)] for x in (8,12,16) for y in (13,17)],
'system':[[(2,12),(7,12),(10,4),(14,20),(17,12),(22,12)]],
'settings':[[(3,y),(21,y)] for y in (6,12,18)]+[[(x,y-2),(x,y+2)] for x,y in [(8,6),(16,12),(10,18)]],
'power':[[(12,2),(12,11)],[(12+9*math.sin(t/10),12+9*math.cos(t/10)) for t in range(-24,25)]]}
def chunk(name,data):return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data))
def draw(name,size):
    grid=size*4
    a=bytearray(grid*grid)
    color=bytes.fromhex({'rook':'f4d36a','power':'f39180'}.get(name,'a5dce5'))
    for line in icons.get(name,[]):
        for (x,y),(u,v) in zip(line,line[1:]):
            dx,dy=u-x,v-y
            for j in range(grid):
                for i in range(grid):
                    p,q=(i+.5)*24/grid-x,(j+.5)*24/grid-y
                    t=min(1,max(0,(p*dx+q*dy)/(dx*dx+dy*dy)))
                    if (p-t*dx)**2+(q-t*dy)**2<1:a[j*grid+i]=1
    if name=='rook':
        for j in range(grid):
            for i in range(grid):
                x,y=abs((i+.5)*24/grid-12),(j+.5)*24/grid
                a[j*grid+i]=(2<=y<9 and x<9 and (y>5.5 or x<1.8 or x>5.4) or 9<=y<10 and x<18-y or 11<=y<18.5 and x<5.2+(y-11)*.19 and (x>1.5 or y<15) or 19.5<=y<22.5 and x<9)
    data=b''
    for j in range(0,grid,4):
        data+=b'\0'
        for i in range(0,grid,4):
            n=sum(sum(a[k*grid+i:k*grid+i+4]) for k in range(j,j+4))
            data+=color+bytes([255*n//16])
    (share/(name+str(size if size>24 else '')+'.png')).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',size,size,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
for icon in [*icons,'rook']:draw(icon,24)
draw('rook',64)
