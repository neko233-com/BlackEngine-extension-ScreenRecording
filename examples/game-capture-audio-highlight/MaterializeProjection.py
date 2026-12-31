"""Copy only exact public Engine PCM source into a new caller-owned test scratch."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys
if not __debug__:raise SystemExit("assertions required")
assert len(sys.argv)==3,"usage: MaterializeProjection.py <existing Engine Git clone> <new scratch path>"
D=Path(__file__).resolve().parent;repo=Path(sys.argv[1]).resolve(strict=True);out=Path(sys.argv[2]).absolute()
assert not out.exists() and not out.is_symlink()
sha=lambda b:hashlib.sha256(b).hexdigest()
source=json.loads((D/'SourceAuthority.json').read_text())
auth=json.loads((D/'EngineAuthority.json').read_text())
assert auth['base']=='1558e4e68275c2cbeeebab86e145c3b45819e302' and auth['tree']=='4bc6c57d9acc8bcc2c743fa51954e71f0d5356e0'
git=lambda *a:subprocess.check_output(['/usr/bin/git','-C',str(repo),*a],timeout=30)
assert git('rev-parse',auth['base']+'^{tree}').decode().strip()==auth['tree']
rows=auth['rows'];assert [r['path'] for r in rows]==['src/audio/AudioSystem.wang','src/audio/Mixer.wang']
staged={}
for r in rows:
    p=r['path'];data=git('show',auth['base']+':'+p)
    assert len(data)==r['bytes'] and sha(data)==r['sha256']==source[p]
    assert git('rev-parse',auth['base']+':'+p).decode().strip()==r['git_blob']
    staged[p]=data
for p,v in source.items():
    if p not in staged:
        data=(D/p).read_bytes();assert sha(data)==v;staged[p]=data
assert set(staged)==set(source)
for p in ('SourceAuthority.json','Acquire.py','RunActual.py'):
    staged[p]=(D/p).read_bytes()
out.mkdir(exist_ok=False)
for p,data in staged.items():
    dst=out/p;dst.parent.mkdir(parents=True,exist_ok=True);assert not dst.exists();dst.write_bytes(data)
assert all(sha((out/p).read_bytes())==v for p,v in source.items())
print("Exact developer projection materialized; no named PCM module or product source changed.")
