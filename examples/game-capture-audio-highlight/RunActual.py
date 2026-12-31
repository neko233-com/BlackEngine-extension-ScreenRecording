from pathlib import Path
import hashlib,json,os,subprocess,signal,shutil
if not __debug__:raise SystemExit("assertions required")
D=Path(__file__).resolve().parent;A=D/'app';H=D/'cache';L=D/'acquisition';O=D/'actual';O.mkdir(exist_ok=False)
W=Path(os.environ['WANG_OFFICIAL']).resolve(strict=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(W)=='da1e03b7ec26f5a51114ba8cb23aaad987791f16a361fcdc2c4cd2a0422f9f9b'
source=json.loads((D/'SourceAuthority.json').read_text());plan=json.loads((D/'GraphAuthority.json').read_text());acq=json.loads((L/'Receipt.json').read_text())
env=dict(os.environ,CWANG='0',WANG_HOME=str(H),HOME=str(D/'home'),PATH='/usr/bin:/bin',GIT_ALLOW_PROTOCOL='none',GIT_TERMINAL_PROMPT='0',WANG_SANDBOX=str(A))
def custody():
    assert all(sha(D/k)==v for k,v in source.items())
    assert acq['sourceAuthority']==sha(D/'SourceAuthority.json') and acq['lockSha256']==source['wang.lock']
    assert all(sha(A/k)==source[k] for k in ('Main.wang','wang.toml','wang.lock','wang-toolchain.toml','blackengine-module.toml','src/audio/AudioSystem.wang','src/audio/Mixer.wang'))
    for x in acq['records']:
        assert x['exit']==0 and sha(L/(x['name']+'.out'))==x['stdout_sha256'] and sha(L/(x['name']+'.err'))==x['stderr_sha256']
    assert len(list((H/'pkg/installed-v1').glob('*/repo')))==len(acq['generations'])==13
    for x in acq['generations']:
        p=H/'pkg/installed-v1'/x['generation']/'repo';r=next(r for r in plan if r['alias']==x['alias'])
        git=lambda *a:subprocess.check_output(['/usr/bin/git','-C',str(p),*a],env=env,text=True,timeout=30).strip()
        assert git('rev-parse','HEAD')==x['commit']==r['commit'] and git('rev-parse','HEAD^{tree}')==x['tree']==r['tree'] and git('remote','get-url','origin')==r['git'] and not git('status','--porcelain','--untracked-files=all')
        assert all(sha(p/k)==v for k,v in r.get('files',{}).items())
custody();records=[];files=[]
def run(label,args,verify=False):
    if os.getloadavg()[0]>=5:raise SystemExit('load cap')
    cmd=[str(W),*args] if not verify else args
    proc=subprocess.Popen(cmd,cwd=A,env=env,start_new_session=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    try:o,e=proc.communicate(timeout=60);code=proc.returncode
    except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);o,e=proc.communicate(timeout=5);code=124
    assert len(o)<=2097152 and len(e)<=2097152
    (O/(label+'.out')).write_bytes(o);(O/(label+'.err')).write_bytes(e)
    records.append(dict(name=label,exit=code,stdout_sha256=sha(O/(label+'.out')),stderr_sha256=sha(O/(label+'.err'))));print(label,code,o.decode()[-1200:],e.decode()[-1200:],flush=True);assert code==0
    return o
run('locked',['get','.']);s=json.loads(run('strict',['check','.','--ownership','--json']));assert s['ok'] and s['ownership']=='strict' and not s['diagnostics']
first=None
for mode,flags in [('source',[]),('wbc',['--wbc']),('native',['--native','-v'])]:
    args=['test','Main.wang','--strict','-j1',*flags]
    if mode!='native':args+=['--result-jsonl']
    out=run(mode,args)
    if mode=='native':assert b'native: 1 passed, 0 failed, 0 unsupported, 1 file(s)' in out
    else:
        j=json.loads(out.decode().splitlines()[-1]);assert j['ok'] and j['counts']==dict(passed=1,failed=0,skipped=0,unsupported=0,total=1,files=1)
    result=json.loads(run(mode+'-oracle',['/usr/bin/env','python3',str(D/'Verify.py'),str(A),str(D/'PriorVideoOnly.avi')],True))
    if first is None:first=result
    assert result==first
    for name in ('mixed.avi','mixed.json'):
        p=A/name;q=O/(mode+'-'+name);assert not p.is_symlink();p.rename(q);files.append(dict(path=q.name,sha256=sha(q),bytes=q.stat().st_size))
assert run('marker',['run','.']).decode().strip()=='game-capture-audio-highlight-projection-ok'
custody();receipt=dict(scope='test-only exact public Engine PCM source projection plus prior official 13-generation game capture graph; no named PCM module, physical device or external',strict=s,totals=dict(source=1,wbc=1,native=1),oracle=first,records=records,files=files,acquisitionSha256=sha(L/'Receipt.json'),sourceAuthority=sha(D/'SourceAuthority.json'))
(O/'Receipt.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n');print('ACTUAL',sha(O/'Receipt.json'))
