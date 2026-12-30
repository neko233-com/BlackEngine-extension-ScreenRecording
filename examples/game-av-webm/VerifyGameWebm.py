#!/usr/bin/env python3
"""Developer-only exact finite game A/V container and independent decoder oracle."""
import hashlib,json,pathlib,re,struct,subprocess,sys,tempfile
ff=pathlib.Path(sys.argv[1]).resolve(strict=True);file=pathlib.Path(sys.argv[2]).resolve(strict=True);sha=lambda b:hashlib.sha256(b).hexdigest();assert sha(ff.read_bytes())=='591260c945d0eef150e3bf82b0ef988bd36a9cecc18ff05d6679617159f0a95e';assert file.is_file() and 0<file.stat().st_size<8192;raw=file.read_bytes()
head=bytes.fromhex('4f707573486561640101000080bb0000000000');opus=bytes.fromhex('f8fffe');expected_video=['3b7b6c264b9b42061988db8b5d4d0426b39166b06edf3eb2f5cac081c41bcff9','f89eadb27c9976c1b74c4c4cd3af105db60f26d8a172b74a3f498f2f18b20653'];expected_i420=['e6ea0ba69e1d8c323fde005b707daea20a3ae401518019436608e79975ed47ac','8ae009f3a935422b129905cb73c880a20412153a3f060426e9713b9cfe22c7b2']
def vint(at,end,is_id):
 assert at<end and raw[at]>0;mask=128;n=1
 while not raw[at]&mask:mask>>=1;n+=1
 assert n<=(4 if is_id else 8) and at+n<=end;v=int.from_bytes(raw[at:at+n],'big')
 if not is_id:v^=1<<(7*n);assert v!=(1<<(7*n))-1 and (n==1 or v>=(1<<(7*(n-1)))-1)
 return v,at+n
def children(start,end):
 at=start;r=[]
 while at<end:
  k,p=vint(at,end,True);size,p=vint(p,end,False);stop=p+size;assert stop<=end and stop>at;r.append((k,p,stop));at=stop
 assert at==end;return r
def fields(e):return children(e[1],e[2])
def payload(e):return raw[e[1]:e[2]]
def uint(e):return int.from_bytes(payload(e),'big')
def one(rows,key):
 found=[x for x in rows if x[0]==key];assert len(found)==1;return found[0]
outer=children(0,len(raw));assert [x[0] for x in outer]==[0x1a45dfa3,0x18538067];seg=fields(outer[1]);assert [x[0] for x in seg]==[0x1549a966,0x1654ae6b,0x1f43b675,0x1f43b675]
info=fields(seg[0]);assert uint(one(info,0x2ad7b1))==1000 and struct.unpack('>d',payload(one(info,0x4489)))==(40000.0,)
tracks=fields(seg[1]);assert len(tracks)==2;v,a=map(fields,tracks);assert uint(one(v,0xd7))==1 and uint(one(v,0x83))==1 and uint(one(v,0x9c))==0 and payload(one(v,0x86))==b'V_VP8';vp=fields(one(v,0xe0));assert uint(one(vp,0xb0))==16 and uint(one(vp,0xba))==16
assert uint(one(a,0xd7))==2 and uint(one(a,0x83))==2 and uint(one(a,0x9c))==0 and payload(one(a,0x86))==b'A_OPUS' and payload(one(a,0x63a2))==head and uint(one(a,0x56aa))==0 and uint(one(a,0x56bb))==80000000;ap=fields(one(a,0xe1));assert uint(one(ap,0x9f))==1 and struct.unpack('>d',payload(one(ap,0xb5)))==(48000.0,)
seen=[]
for cluster,pts in zip(seg[2:],[0,20000]):
 rows=fields(cluster);assert len(rows)==3 and rows[0][0]==0xe7 and uint(rows[0])==pts
 for i,track in enumerate((1,2)):
  group=rows[i+1];assert group[0]==0xa0;items=fields(group);assert [x[0] for x in items]==[0xa1,0x9b];b=payload(items[0]);assert b[:4]==bytes([128+track,0,0,0]) and uint(items[1])==20000
  if track==2:assert b[4:]==opus
  seen.append(dict(track=track,ptsUs=pts,durationUs=20000,packetBytes=len(b)-4,packetSha256=sha(b[4:])))
assert [x['packetSha256'] for x in seen if x['track']==1]==expected_video
# Independent minimal Ogg framing of the same explicit Opus bytes, no trim.
# Compare developer decoder output to this source stream, not game Q31 input.
def crc(page):
 n=0
 for b in page:
  n ^= b<<24
  for _ in range(8):n=((n<<1)^0x04c11db7) & 0xffffffff if n&0x80000000 else (n<<1)&0xffffffff
 return n
def page(packet,seq,granule,flags):
 assert 0<len(packet)<255;p=bytearray(b'OggS'+bytes([0,flags])+struct.pack('<QII',granule,100,seq)+b'\0'*4+bytes([1,len(packet)])+packet);p[22:26]=struct.pack('<I',crc(p));return bytes(p)
tags=b'OpusTags'+struct.pack('<I',7)+b'fixture'+struct.pack('<I',0);ogg=page(head,0,0,2)+page(tags,1,0,0)+page(opus,2,960,0)+page(opus,3,1920,4)
with tempfile.TemporaryDirectory(prefix='game-av-webm-oracle.') as d:
 p=pathlib.Path(d);w=p/'result.webm';o=p/'reference.ogg';w.write_bytes(raw);o.write_bytes(ogg);env={'PATH':'/usr/bin:/bin','HOME':d}
 def decode(src,args):
  r=subprocess.run([str(ff),'-v','error','-nostdin','-i',str(src),*args,'-'],capture_output=True,timeout=8,env=env);assert r.returncode==0 and not r.stderr,(r.returncode,r.stderr);return r.stdout
 yuv=decode(w,['-map','0:v:0','-pix_fmt','yuv420p','-fps_mode','passthrough','-f','rawvideo']);assert len(yuv)==768 and [sha(yuv[:384]),sha(yuv[384:])]==expected_i420
 pcm=decode(w,['-map','0:a:0','-acodec','pcm_s16le','-f','s16le']);reference=decode(o,['-map','0:a:0','-acodec','pcm_s16le','-f','s16le']);assert len(pcm)==3840 and pcm==reference
 def observe(args):
  r=subprocess.run([str(ff),'-v','info','-nostdin','-copyts','-i',str(w),*args,'-f','null','-'],capture_output=True,timeout=8,env=env);assert r.returncode==0 and not r.stdout;return r.stderr.decode()
 vlog=observe(['-map','0:v:0','-vf','showinfo','-fps_mode','passthrough']);assert 'time_base: 1/1000000' in vlog;video_pts=[int(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*(-?\d+)\s+pts_time:',vlog)];assert video_pts==[0,20000],video_pts
 alog=observe(['-map','0:a:0','-af','ashowinfo']);audio_pts=[(int(x),int(y)) for x,y in re.findall(r'\bn:\s*\d+\s+pts:\s*(-?\d+)\s+pts_time:.*?rate:48000\s+nb_samples:(\d+)',alog)];assert audio_pts==[(0,960),(960,960)],audio_pts
print(json.dumps(dict(scope='independent finite EBML and developer FFmpeg actual decoder, same supplied preencoded Opus reference Ogg, no PCM encoding/authentication/physical claim',bytes=len(raw),sha256=sha(raw),timestampScaleNs=1000,durationUs=40000,videoI420Bytes=len(yuv),videoI420Sha256=sha(yuv),audioPcmBytes=len(pcm),audioFrames=1920,audioPcmSha256=sha(pcm),referenceOggSha256=sha(ogg),decoderVideoPtsUs=video_pts,decoderAudioPtsAndFrames=audio_pts,packets=seen),sort_keys=True,separators=(',',':')))
