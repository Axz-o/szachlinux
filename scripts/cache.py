"""Populate the locked, unprivileged x86_64 build cache."""
import concurrent.futures, hashlib, os, shutil, subprocess
from pathlib import Path
source=Path(__file__).resolve().parents[1]/'src'
curl='curl.exe' if shutil.which('curl.exe') else 'curl'
def download(row):
    digest,local,url=row
    f=Path(local)
    def valid(p):
        return p.is_file() and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==digest
    if valid(f):return
    if os.getenv('OFFLINE'):raise SystemExit('Missing or invalid cached file '+local)
    f.parent.mkdir(parents=True,exist_ok=True)
    tmp=f.with_suffix('.partial')
    with tmp.open('wb') as out:
        subprocess.run([curl,'-fsSL','--retry','3',url],stdout=out,stdin=subprocess.DEVNULL,check=True)
    if not valid(tmp):raise SystemExit('SHA256 mismatch for '+local)
    tmp.replace(f)
tools=[(h,f,'https://archive.ubuntu.com/ubuntu/'+u) for h,f,u in map(str.split,(source/'tools.lock').read_text().splitlines())]
apks=[(h,f,'https://dl-cdn.alpinelinux.org/alpine/v3.23/'+f.removeprefix('packages/')) for h,f in map(str.split,(source/'apk.sha256').read_text().splitlines())]
if os.getenv('PREVIEW_ONLY'):
    tools.extend((h,f,'https://archive.ubuntu.com/ubuntu/'+u) for h,f,u in map(str.split,(source/'gui.lock').read_text().splitlines()))
    apks=[]
with concurrent.futures.ThreadPoolExecutor(8) as pool:list(pool.map(download,tools+apks))
for _,f,_ in tools:subprocess.run(['dpkg-deb','-x',f,'host'],check=True)
print('Verified',len(apks),'Alpine archives and',len(tools),'build and test tool archives')
