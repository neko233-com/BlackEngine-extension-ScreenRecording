"""Independent finite RIFF structure, exact prior JPEG payloads and own nonmusical transient PCM."""
import hashlib,json,pathlib,struct,sys
p=pathlib.Path(sys.argv[1]);prior=pathlib.Path(sys.argv[2])
sha=lambda b:hashlib.sha256(b).hexdigest()
def chunks(b,start,end):
    while start<end:
        assert end-start>=8
        tag,n=struct.unpack_from('<4sI',b,start);a=start+8;z=a+n
        assert z<=end and z+(n&1)<=end
        yield tag,b[a:z],a,z
        start=z+(n&1)
    assert start==end
def top(b):
    assert len(b)<=32768 and b[:4]==b'RIFF' and b[8:12]==b'AVI ' and struct.unpack_from('<I',b,4)[0]+8==len(b)
    t=list(chunks(b,12,len(b)));assert [x[0] for x in t]==[b'LIST',b'LIST',b'idx1'] and t[0][1][:4]==b'hdrl' and t[1][1][:4]==b'movi'
    return t
priorb=prior.read_bytes();assert sha(priorb)=='cb2547ee46726874109b66a7a84607d620eea00b553753e206c9ee2a119695a5'
pt=top(priorb);old=list(chunks(priorb,pt[1][2]+4,pt[1][3]));assert [x[0] for x in old]==[b'00dc',b'00dc']
media=p/'mixed.avi';meta=p/'mixed.json'
assert media.is_file() and not media.is_symlink() and meta.is_file() and not meta.is_symlink()
assert not (p/'gap.avi').exists() and not (p/'gap.json').exists()
b=media.read_bytes();t=top(b)
hd=list(chunks(b,t[0][2]+4,t[0][3]));assert hd[0][0]==b'avih' and struct.unpack_from('<I',hd[0][1],0)[0]==50000 and struct.unpack_from('<I',hd[0][1],16)[0]==2
streams=[x for x in hd if x[0]==b'LIST' and x[1][:4]==b'strl'];assert len(streams)==2
v=list(chunks(b,streams[0][2]+4,streams[0][3]));a=list(chunks(b,streams[1][2]+4,streams[1][3]))
assert [x[0] for x in v]==[b'strh',b'strf'] and v[0][1][:8]==b'vidsMJPG' and struct.unpack_from('<II',v[0][1],20)==(1,20) and struct.unpack_from('<ii',v[1][1],4)==(1,2)
assert [x[0] for x in a]==[b'strh',b'strf'] and a[0][1][:4]==b'auds' and struct.unpack_from('<HHIIHH',a[1][1],0)==(1,2,48000,192000,4,16)
m=list(chunks(b,t[1][2]+4,t[1][3]));assert [x[0] for x in m]==[b'00dc',b'01wb',b'00dc',b'01wb']
assert [m[i][1] for i in (0,2)]==[x[1] for x in old]
expected=b''.join(struct.pack('<hh',s,s) for s in (-16384 if i==10 else 16384 if i==2400 else -32768 if i==2401 else 0 for i in range(4800)))
assert len(m[1][1])==len(m[3][1])==9600 and m[1][1]+m[3][1]==expected
idx=t[2][1];assert len(idx)==64
for k,x in enumerate(m):
    tag,flags,offset,size=struct.unpack_from('<4sIII',idx,16*k)
    assert tag==x[0] and size==len(x[1]) and t[1][2]+offset==x[2]-8
doc=meta.read_bytes();assert len(doc)<=16384;j=json.loads(doc)
for k,v in {'mediaSha256':sha(b),'mediaBytes':len(b),'mediaState':'published-new-only','frameCount':2,'feed':'hud','sourceId':'OwnGame/CaptureAudio','sessionGeneration':'9','sourceGeneration':'7','epochCaptureUs':'8000000','sourceStartUs':'0','sourceEndUs':'100000','outputDurationUs':'100000','encodedAudioFrames':'4800','sourceAudioStartFrame':'0','sourceAudioEndFrame':'4800','tailTrimFrames':'0','audioChannels':2,'width':1,'height':2}.items():assert j[k]==v,(k,j[k],v)
print(json.dumps({'avi_bytes':len(b),'avi_sha256':sha(b),'manifest_bytes':len(doc),'manifest_sha256':sha(doc),'pcm_bytes':len(expected),'pcm_sha256':sha(expected),'jpeg_sha256':[sha(m[i][1]) for i in (0,2)],'event_frames':[10,2400,2401]},sort_keys=True))
