"""Independent bounded RIFF/MJPEG+PCM structure and exact audio oracle."""
import hashlib,pathlib,struct,sys
root=pathlib.Path(sys.argv[1])
def chunks(b,start,end):
    while start<end:
        assert start+8<=end
        tag,n=struct.unpack_from('<4sI',b,start);p=start+8;q=p+n
        assert q<=end;yield tag,b[p:q],p,q
        start=q+(n&1)
    assert start==end
for name,pcm in [('video-proof.avi',False),('audio-proof.avi',True)]:
    p=root/name;assert p.is_file() and not p.is_symlink() and p.stat().st_size<=16384;b=p.read_bytes()
    assert b[:4]==b'RIFF' and b[8:12]==b'AVI ' and struct.unpack_from('<I',b,4)[0]+8==len(b)
    top=list(chunks(b,12,len(b)));assert len(top)==3 and [x[0] for x in top]==[b'LIST',b'LIST',b'idx1']
    assert top[0][1][:4]==b'hdrl' and top[1][1][:4]==b'movi'
    hd=list(chunks(b,top[0][2]+4,top[0][3]));assert hd[0][0]==b'avih' and struct.unpack_from('<I',hd[0][1],16)[0]==2
    streams=[x for x in hd if x[0]==b'LIST' and x[1][:4]==b'strl'];assert len(streams)==(2 if pcm else 1)
    video=list(chunks(b,streams[0][2]+4,streams[0][3]));assert video[0][0]==b'strh' and video[0][1][:8]==b'vidsMJPG';assert struct.unpack_from('<II',video[0][1],20)==(1001,30000)
    assert video[1][0]==b'strf' and struct.unpack_from('<ii',video[1][1],4)==(2,2)
    movi=list(chunks(b,top[1][2]+4,top[1][3]));frames=[x[1] for x in movi if x[0]==b'00dc'];assert len(frames)==2 and all(f[:2]==b'\xff\xd8' and f[-2:]==b'\xff\xd9' for f in frames)
    if pcm:
        audio=list(chunks(b,streams[1][2]+4,streams[1][3]));assert audio[0][1][:4]==b'auds';assert struct.unpack_from('<HHI',audio[1][1],0)==(1,1,48000)
        assert [x[0] for x in movi]==[b'00dc',b'01wb',b'00dc',b'01wb'];samples=b''.join(x[1] for x in movi if x[0]==b'01wb');assert len(samples)==6406 and samples==bytes((i*31+7)%256 for i in range(6406))
    else:assert [x[0] for x in movi]==[b'00dc',b'00dc']
    idx=top[2][1];assert len(idx)==16*len(movi)
    for k,x in enumerate(movi):
        tag,flags,offset,size=struct.unpack_from('<4sIII',idx,16*k);assert tag==x[0] and size==len(x[1]);assert b[top[1][2]+offset:top[1][2]+offset+4]==tag
    print(name,len(b),hashlib.sha256(b).hexdigest(),len(frames),3203 if pcm else 0)
