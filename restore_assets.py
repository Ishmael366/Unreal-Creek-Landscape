from pathlib import Path
import hashlib,json,urllib.request
base=Path(__file__).resolve().parent
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as file:
  for block in iter(lambda:file.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
for x in json.loads((base/'BUILD_ASSETS.json').read_text()):
 p=base/x['path'];p.resolve().relative_to(base.resolve());p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():
  if digest(p)==x['sha256']:continue
  with p.open('rb') as file:pointer=file.read(100).startswith(b'version https://git-lfs.github.com/spec/v1')
  if not pointer:raise RuntimeError('Existing asset differs: '+x['path']+'. Back it up before removing it and retrying.')
 temp=p.with_name(p.name+'.download')
 try:
  urllib.request.urlretrieve(x['url'],temp)
  if digest(temp)!=x['sha256']:raise RuntimeError('Asset checksum mismatch: '+x['path'])
  temp.replace(p)
 finally:
  if temp.exists():temp.unlink()
 print('Restored '+x['path'])
print('All original release assets are present and verified.')
