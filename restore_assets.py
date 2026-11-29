from pathlib import Path
import json,urllib.request,hashlib
for x in json.loads(Path('BUILD_ASSETS.json').read_text()):
 p=Path(x['path']);p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():urllib.request.urlretrieve(x['url'],p)
 if hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:raise RuntimeError('Asset checksum mismatch: '+str(p))
