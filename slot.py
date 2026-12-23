#!/usr/bin/env python3
"""Versleutelt het spel voor deze openbare map, of haalt het er weer uit.
  python3 slot.py open  <map>            alles ontsleutelen naar <map>
  python3 slot.py dicht <map>            <map> versleutelen naar deze map (x/, sw.js, slot.json)
  python3 slot.py dicht <map> --nieuw    idem met een nieuw wachtwoord en een nieuwe sleutel
Het wachtwoord komt uit de omgevingsvariabele SLOT of wordt gevraagd. Zet het nooit in deze map. Nodig: pip install cryptography"""
import sys,os,json,hmac,hashlib,gzip,base64,re,unicodedata,getpass
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
H=os.path.dirname(os.path.abspath(__file__))+'/';b64=lambda b:base64.b64encode(b).decode();RONDES=600000
SCHIL={'index.html','slot.js','manifest.webmanifest','icoon-180.png','icoon-192.png','icoon-512.png'}
def wachtwoord():
    w=os.environ.get('SLOT') or getpass.getpass('Wachtwoord: ');return re.sub(r'[\s\-–—_.]+','-',unicodedata.normalize('NFKD',w).lower().strip()).encode()
def kek(w,zout,n):return hashlib.pbkdf2_hmac('sha256',w,zout,n,32)
def sleutel():
    s=json.load(open(H+'slot.json'))
    try:return AESGCM(kek(wachtwoord(),base64.b64decode(s['zout']),s['rondes'])).decrypt(base64.b64decode(s['iv']),base64.b64decode(s['sleutel']),None)
    except Exception as e:sys.exit('Wachtwoord klopt niet.' if type(e).__name__=='InvalidTag' else repr(e))
def lijst(k):
    v=re.search(r"/\*V\*/'(\w*)'",open(H+'sw.js').read())[1];b=open(H+'x/'+v,'rb').read();return v,json.loads(AESGCM(k).decrypt(b[:12],b[12:],None))
def open_(m):
    k=sleutel();_,l=lijst(k)
    for r,(n,gz) in l.items():
        b=open(H+'x/'+n,'rb').read();d=AESGCM(k).decrypt(b[:12],b[12:],None);p=os.path.join(m,r);os.makedirs(os.path.dirname(p) or '.',exist_ok=True);open(p,'wb').write(gzip.decompress(d) if gz else d)
    print(len(l),'bestanden naar',m)
def dicht(m,nieuw):
    m=m.rstrip('/')+'/';oud=set()
    if nieuw or not os.path.exists(H+'slot.json'):
        k=os.urandom(32);z,i=os.urandom(16),os.urandom(12);json.dump({'zout':b64(z),'rondes':RONDES,'iv':b64(i),'sleutel':b64(AESGCM(kek(wachtwoord(),z,RONDES)).encrypt(i,k,None))},open(H+'slot.json','w'))
    else:
        k=sleutel();v,l=lijst(k);oud={v}|{q[0] for q in l.values()}   # vorige versie blijft staan voor wie nu speelt
    mk=hmac.new(k,b'naam',hashlib.sha256).digest();os.makedirs(H+'x',exist_ok=True)
    def weg(r,d):   # naam en iv volgen uit de inhoud: ongewijzigd blijft ongewijzigd
        h=hmac.new(mk,r.encode()+b'\0'+hashlib.sha256(d).digest(),hashlib.sha512).digest();n=h[:12].hex()
        if not os.path.exists(H+'x/'+n):open(H+'x/'+n,'wb').write(h[32:44]+AESGCM(k).encrypt(h[32:44],d,None))
        return n
    L={}
    for d,_,fs in sorted(os.walk(m)):
        for f in sorted(fs):
            r=os.path.relpath(os.path.join(d,f),m).replace(os.sep,'/')
            if r=='sw.js' or r in SCHIL-{'index.html'}:continue
            b=open(m+r,'rb').read();gz=int(r.rsplit('.',1)[-1] in('html','css','js','json','txt','py','mjs'));L[r]=[weg(r,gzip.compress(b,9,mtime=0) if gz else b),gz]
    v=weg('lijst',json.dumps(L,sort_keys=True,separators=(',',':')).encode())
    s=open(H+'sw.js').read();open(H+'sw.js','w').write(re.sub(r"/\*V\*/'\w*'","/*V*/'"+v+"'",s))
    hou=oud|{v}|{q[0] for q in L.values()};w=[f for f in os.listdir(H+'x') if f not in hou]
    for f in w:os.remove(H+'x/'+f)
    print(len(L),'bestanden versleuteld,',len(hou-oud),'nieuw,',len(w),'oude weg,',round(sum(os.path.getsize(H+'x/'+f) for f in os.listdir(H+'x'))/1e6,1),'MB')
if __name__=='__main__':
    if len(sys.argv)<3 or sys.argv[1] not in('open','dicht'):sys.exit(__doc__)
    open_(sys.argv[2]) if sys.argv[1]=='open' else dicht(sys.argv[2],'--nieuw' in sys.argv)
