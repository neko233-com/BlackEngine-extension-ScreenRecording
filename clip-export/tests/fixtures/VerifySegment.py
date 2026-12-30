import pathlib,struct,hashlib,sys
p=pathlib.Path(sys.argv[1]);b=p.read_bytes();assert b[:4]==b"RIFF" and b[8:12]==b"AVI " and struct.unpack_from('<I',b,4)[0]+8==len(b)
def chunks(start,end):
    while start<end:
        tag,n=struct.unpack_from('<4sI',b,start);a=start+8;z=a+n;assert z<=end;yield tag,a,z;start=z+(n&1)
    assert start==end
r=list(chunks(12,len(b)));m=next((a,z) for t,a,z in r if t==b"LIST" and b[a:a+4]==b"movi");seq=list(chunks(m[0]+4,m[1]));assert [t for t,a,z in seq]==[b"00dc",b"01wb"];video=b[seq[0][1]:seq[0][2]];assert video[:2]==b"\xff\xd8" and video[-2:]==b"\xff\xd9";pcm=b[seq[1][1]:seq[1][2]];assert len(pcm)==3202 and pcm==struct.pack('<h',100)*399+struct.pack('<h',-100)*1202
print(len(b),hashlib.sha256(b).hexdigest(),1601,"exact cross-packet PCM, explicit1 tail trim")
