from pathlib import Path
import hashlib,json,os,shutil,subprocess,signal,tomllib
if not __debug__:raise SystemExit("assertions required")
D=Path(__file__).resolve().parent;H=D/'cache';A=D/'app';L=D/'acquisition'
W=Path(os.environ['WANG_OFFICIAL']).resolve(strict=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(W)=='da1e03b7ec26f5a51114ba8cb23aaad987791f16a361fcdc2c4cd2a0422f9f9b'
source=json.loads((D/'SourceAuthority.json').read_text())
assert all(sha(D/k)==v for k,v in source.items())
plan=json.loads((D/'GraphAuthority.json').read_text());assert len(plan)==13
expected=tomllib.loads((D/'wang.lock').read_text());assert expected['version']==3
for p in (H,A,L,D/'home'):p.mkdir(exist_ok=False)
env=dict(os.environ,CWANG='0',WANG_HOME=str(H),HOME=str(D/'home'),PATH='/usr/bin:/bin',GIT_ALLOW_PROTOCOL='https',GIT_TERMINAL_PROMPT='0')
def git(*args):return subprocess.check_output(['/usr/bin/git',*args],env=env,timeout=60,text=True).strip()
# Read-only exact public ref verification. Branch transitive commits are pinned by the prior canonical lock.
for row in plan:
    if 'tag' in row:assert git('ls-remote','--exit-code','--refs',row['git'],'refs/tags/'+row['tag'])==row['commit']+'\trefs/tags/'+row['tag']
def declaration(row):
    k='tag' if 'tag' in row else 'branch';ref=row[k]
    if 'subdir' in row:return f'{row["alias"]} = {{ git_package = {{ origin = "{row["git"]}", {k} = "{ref}", subdir = "{row["subdir"]}" }} }}\n'
    return f'{row["alias"]} = {{ git = "{row["git"]}", {k} = "{ref}" }}\n'
def manifest(name,rows):return '[package]\nname="'+name+'"\nversion="0.1.0"\nentry="Main.wang"\n\n[dependencies]\n'+''.join(declaration(r) for r in rows)
def lock_row(row):
    k='tag' if 'tag' in row else 'branch';q={'name':row['alias'],'git':row['git'],'selector':k,'tag':row[k],'commit':row['commit']}
    if 'subdir' in row:q['subdir']=row['subdir']
    return q
records=[]
def acquire(label,p,rows,expected_rows,reachable=False):
    args=['get','.']
    if reachable:args+=['--reachable']
    for row in rows:args+=['--install',row['alias'],'--commit',row['commit']]
    proc=subprocess.Popen([str(W),*args],cwd=p,env=dict(env,WANG_SANDBOX=str(p)),start_new_session=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    try:o,e=proc.communicate(timeout=240);code=proc.returncode
    except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);o,e=proc.communicate(timeout=5);code=124
    assert len(o)<=2097152 and len(e)<=2097152
    (L/(label+'.out')).write_bytes(o);(L/(label+'.err')).write_bytes(e)
    records.append({'name':label,'exit':code,'stdout_sha256':sha(L/(label+'.out')),'stderr_sha256':sha(L/(label+'.err'))})
    (L/'Progress.json').write_text(json.dumps(records,indent=2)+'\n');print(label,code,flush=True);assert code==0
    b=(p/'wang.lock').read_bytes();q=tomllib.loads(b.decode());expected={r['alias']:lock_row(r) for r in expected_rows}
    assert q['version']==3 and len(q['packages'])==len(expected) and {r['name']:r for r in q['packages']}==expected
    (L/(label+'.lock')).write_bytes(b)
for label,name,rows,allrows,reach in [('transitive','CodecSeeds',plan[:2],plan[:2],True),('media','MediaSeeds',plan[2:4],plan[:4],False)]:
    p=D/(label+'-seed');p.mkdir();(p/'wang.toml').write_text(manifest(name,rows));(p/'Main.wang').write_text('fn main(){}\n');acquire(label,p,rows,allrows,reach)
(A/'wang.toml').write_text(manifest('CaptureHighlightConsumer',plan[4:6]));(A/'Main.wang').write_text('fn main(){}\n')
acquire('root-audio',A,plan[4:6],[plan[0],*plan[4:6]])
for i in range(6,13):
    (A/'wang.toml').write_text(manifest('CaptureHighlightConsumer',plan[4:i+1]));acquire(plan[i]['alias'],A,plan[i:i+1],plan[:i+1])
assert sha(A/'wang.lock')==source['wang.lock'] and (A/'wang.toml').read_bytes()==(D/'wang.toml').read_bytes()
for name in ('Main.wang','wang-toolchain.toml','blackengine-module.toml','src/audio/AudioSystem.wang','src/audio/Mixer.wang'):
    p=A/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(D/name,p)
def generations():
    result=[]
    for p in sorted((H/'pkg/installed-v1').glob('*/repo')):
        g=lambda *args:git('-C',str(p),*args)
        head=g('rev-parse','HEAD');tree=g('rev-parse','HEAD^{tree}');origin=g('remote','get-url','origin')
        rows=[r for r in plan if (r['commit'],r['tree'],r['git'])==(head,tree,origin)];assert len(rows)==1 and not g('status','--porcelain','--untracked-files=all')
        row=rows[0];assert all(sha(p/k)==v for k,v in row.get('files',{}).items())
        result.append(dict(alias=row['alias'],generation=p.parent.name,commit=head,tree=tree))
    assert len(result)==13 and {x['alias'] for x in result}=={x['alias'] for x in plan};return result
g=generations()
assert all(sha(D/k)==v for k,v in source.items())
(L/'Receipt.json').write_text(json.dumps(dict(records=records,generations=g,lockSha256=sha(A/'wang.lock'),sourceAuthority=sha(D/'SourceAuthority.json')),sort_keys=True,indent=2)+'\n')
print('ACQUIRED',sha(L/'Receipt.json'))
