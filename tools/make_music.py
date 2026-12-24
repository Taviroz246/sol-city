"""Synthesises music/surface.mp3 and music/cave.mp3 (numpy, ffmpeg). Each file is one loop with half a second of the loop repeated on both sides."""
import numpy as np,wave,subprocess,pathlib
SR=44100;rng=np.random.default_rng(7)
def env(n,a,r):e=np.ones(n);A=int(a*SR);R=int(r*SR);e[:A]=np.linspace(0,1,A)**1.5;e[-R:]*=np.linspace(1,0,R)**1.8;return e
mid=lambda m:440*2**((m-69)/12)
def add(b,t,x,pan=0,v=1):
    i=int(t*SR);n=len(x);L=b.shape[1];idx=(i+np.arange(n))%L;b[0,idx]+=x*v*np.cos((pan+1)*np.pi/4);b[1,idx]+=x*v*np.sin((pan+1)*np.pi/4)
def pad(m,d,br=.5):
    n=int(d*SR);t=np.arange(n)/SR;x=0
    for det in(-.12,.0,.11):
        f=mid(m+det*.6);x=x+sum((br**k/k)*np.sin(2*np.pi*f*k*t+rng.random()*6) for k in range(1,6))
    return x/3*env(n,d*.35,d*.45)*(1+.15*np.sin(2*np.pi*.17*t+rng.random()*6))
def pluck(m,d=2.6,kind=0):
    n=int(d*SR);t=np.arange(n)/SR;f=mid(m)
    if kind==0:x=np.sin(2*np.pi*f*t)*np.exp(-t*2.2)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*4)+.12*np.sin(2*np.pi*f*5.02*t)*np.exp(-t*9)
    else:x=np.sin(2*np.pi*f*t+1.6*np.exp(-t*5)*np.sin(2*np.pi*f*3.01*t))*np.exp(-t*3)
    x[:200]*=np.linspace(0,1,200);x[-2000:]*=np.linspace(1,0,2000);return x
def echo(b,d,fb,mix):
    o=b.copy();w=b.copy()
    for k in range(1,6):w=np.roll(w[::-1],int(d*SR),axis=1);F=np.fft.rfft(w);f=np.fft.rfftfreq(b.shape[1],1/SR);w=np.fft.irfft(F/(1+(f/2600)**2)**.5,b.shape[1]);o+=w*mix*fb**(k-1)
    return o
def reverb(b,s,mix):
    n=int(s*SR);t=np.arange(n)/SR;ir=rng.standard_normal((2,n))*np.exp(-t*6.9/s);L=b.shape[1];f=np.fft.rfftfreq(L,1/SR);H=np.fft.rfft(ir,L)/(1+(f/3500)**2);w=np.fft.irfft(np.fft.rfft(b)*H,L);w*=np.sqrt((b**2).mean()/(w**2).mean());return b*(1-mix)+w*mix
def out(b,name,rep=1):
    b=b-b.mean(1,keepdims=True);b=np.tanh(b/np.percentile(np.abs(b),99.8)*.8)*.72;L=b.shape[1];P=SR//2;x=np.concatenate([b[:,-P:],b,b[:,:P]],1)
    w=wave.open('/tmp/m.wav','wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((x.T*32767).astype('<i2').tobytes());w.close();n=name;f=str(pathlib.Path(__file__).resolve().parents[1]/'music'/(n+'.mp3'))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/m.wav','-b:a','96k','-map_metadata','-1',f]);print(n,'loop seconds',L/SR,'seam jump',float(np.abs(b[:,0]-b[:,-1]).max()),'rms',b.std())
# Pluto: slow, wide, lonely but warm. 66 bpm, D dorian, four chords of 7.27 s, twice
B=60/66;bar=B*4;L=int(bar*16*SR);b=np.zeros((2,L));CH=[[38,57,60,64,65],[34,53,57,60,62],[36,55,59,62,64],[33,52,55,60,64]]
for r in range(2):
    for i,c in enumerate(CH):
        t=(r*8+i*2)*bar;add(b,t,pad(c[0],bar*2.5,.35),0,.5)
        for j,m in enumerate(c[1:]):add(b,t+j*.12,pad(m,bar*2.4,.42),[-.6,-.2,.25,.6][j],.17)
mel=[(0,81),(1.5,79),(3,76),(6,74),(8,77),(9.5,76),(11,72),(16,76),(17.5,79),(19,83),(22,81),(24,79),(26.5,76),(32,81),(33.5,84),(35,83),(38,79),(40,77),(42.5,81),(48,79),(49.5,76),(51,74),(54,72),(56,76),(58.5,74)]
for t,m in mel:add(b,t*B,pluck(m),rng.uniform(-.4,.4),.3)
for k in range(64):
    if k%4 in(1,3) and rng.random()<.5:c=CH[(k//8)%4];add(b,k*B+B/2,pluck(rng.choice(c[2:])+12,1.6,1),rng.uniform(-.8,.8),.07)
out(reverb(echo(b,B*.75,.45,.3),3.2,.38),'surface')
# cave: darker and emptier, music box far away, a slow pulse
B=60/54;bar=B*4;L=int(bar*12*SR);b=np.zeros((2,L));CH=[[33,52,57,60],[29,53,57,60],[31,50,55,58]]
for r in range(2):
    for i,c in enumerate(CH):
        t=(r*6+i*2)*bar;add(b,t,pad(c[0],bar*2.6,.3),0,.6)
        for j,m in enumerate(c[1:]):add(b,t,pad(m,bar*2.4,.3),[-.5,0,.5][j],.13)
for k in range(24):add(b,k*2*B,np.sin(2*np.pi*46*np.arange(int(.5*SR))/SR)*np.exp(-np.arange(int(.5*SR))/SR*9),0,.3)
for t,m in[(2,81),(3,84),(5,83),(10,81),(11,77),(13,76),(18,82),(19,79),(21,74),(26,84),(27,81),(29,88),(34,77),(36.5,81),(42,79),(43,82),(45,86)]:add(b,t*B,pluck(m,3),rng.uniform(-.7,.7),.2)
for k in range(14):f=rng.uniform(1300,2300);n=int(.12*SR);t=np.arange(n)/SR;add(b,rng.uniform(0,L/SR),np.sin(2*np.pi*f*t*(1-t*2))*np.exp(-t*40),rng.uniform(-1,1),.12)
out(reverb(echo(b,B*.66,.5,.35),4.5,.5),'cave')
