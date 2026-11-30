import json,subprocess,numpy as np,os,shutil
SR=16000;HOP=160;WIN=400;FPS=30;PAD=0.3
def load(f,ss=None,t=None):
    cmd=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+['-i',f]+(['-t',str(t)] if t else [])+['-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,dtype=np.float32)
def mel(n_mels=40):
    f=np.linspace(0,SR/2,WIN//2+1); m=lambda h:2595*np.log10(1+h/700); im=lambda x:700*(10**(x/2595)-1)
    pts=im(np.linspace(m(60),m(7600),n_mels+2)); fb=np.zeros((n_mels,len(f)))
    for i in range(n_mels):
        l,c,r=pts[i],pts[i+1],pts[i+2]; fb[i]=np.clip(np.minimum((f-l)/(c-l),(r-f)/(r-c)),0,None)
    return fb
FB=mel()
def feat(x):
    n=1+(len(x)-WIN)//HOP; w=np.hanning(WIN)
    S=np.abs(np.fft.rfft(np.stack([x[i*HOP:i*HOP+WIN]*w for i in range(n)]),axis=1))**2
    F=np.log(FB@S.T+1e-8).T; F=(F-F.mean(0))/(F.std(0)+1e-6); return F
def speech_bounds(x):
    r=np.array([np.sqrt(np.mean(x[i:i+HOP]**2)) for i in range(0,len(x)-HOP,HOP)]); th=max(0.01,r.max()*0.08)
    idx=np.where(r>th)[0]; return idx[0]*HOP/SR, idx[-1]*HOP/SR
def dtw(A,B):
    D=((A[:,None,:]-B[None,:,:])**2).sum(-1); n,m=D.shape; C=np.full((n+1,m+1),np.inf); C[0,0]=0
    for i in range(1,n+1):
        ci=C[i-1]; 
        for j in range(1,m+1): C[i,j]=D[i-1,j-1]+min(ci[j],C[i,j-1],ci[j-1])
    i,j=n,m;path=[]
    while i>0 and j>0:
        path.append((i-1,j-1)); k=np.argmin([C[i-1,j-1],C[i-1,j],C[i,j-1]])
        if k==0:i,j=i-1,j-1
        elif k==1:i-=1
        else:j-=1
    return path[::-1]
import sys
MODE=sys.argv[1] if len(sys.argv)>1 else 'dtw'
ONLY=sys.argv[2:] 
JOBS=[('capacity-trap',0,'heads/cap_01_t1.mp4'),('capacity-trap',14,'heads/cap_15.mp4'),('warm-homes-surge',0,'heads/wh_01.mp4'),('warm-homes-surge',12,'heads/wh_13.mp4'),('case-study',0,'heads/cs_01.mp4'),('case-study',15,'heads/cs_16.mp4')]
out={}
for ad,li,clip in JOBS:
    if ONLY and f'{ad}:{li}' not in ONLY: continue
    tl=json.load(open(f'vo/{ad}_timeline.json')); L=tl['lines'][li]
    a0=max(0,L['start']-PAD); a1=min(tl['dur'],L['end']+PAD)
    ours=load(f'vo/{ad}_tight.wav',a0,a1-a0); theirs=load(clip)
    s0,s1=speech_bounds(ours); c0,c1=speech_bounds(theirs)
    A=feat(ours[int(s0*SR):int(s1*SR)+WIN]); B=feat(theirs[int(c0*SR):int(c1*SR)+WIN])
    # subsample to 20ms for speed
    A2,B2=A[::2],B[::2]; path=dtw(A2,B2)
    pa=np.array([p[0] for p in path])*0.02+s0; pb=np.array([p[1] for p in path])*0.02+c0
    # monotone map ours_t -> clip_t (average duplicates)
    ut=np.unique(pa); ct=np.array([pb[pa==u].mean() for u in ut])
    cdur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',clip],capture_output=True,text=True).stdout)
    name=os.path.basename(clip)[:-4]; fd=f'heads/{name}_frames'+('' if MODE=='dtw' else '_lin'); shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
    src=f'heads/{name}_src'; shutil.rmtree(src,ignore_errors=True); os.makedirs(src)
    subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf','fps=48','-q:v','3',f'{src}/%05d.jpg'])
    nsrc=len(os.listdir(src)); N=int(round((a1-a0)*FPS))
    for k in range(N):
        t=k/FPS
        if t<s0: c=max(0,c0-(s0-t))
        elif t>s1: c=min(cdur-0.05,c1+(t-s1))
        else: c=float(np.interp(t,ut,ct)) if MODE=='dtw' else c0+(t-s0)*(c1-c0)/(s1-s0)
        fi=min(nsrc,max(1,int(round(c*48))+1))
        shutil.copy(f'{src}/{fi:05d}.jpg',f'{fd}/{k:05d}.jpg')
    shutil.rmtree(src)
    rate=(c1-c0)/(s1-s0)
    out[f'{ad}:{li}'+('' if MODE=='dtw' else ':lin')]={"dir":fd,"t0":round(a0,3),"t1":round(a1,3),"frames":N}
    print(ad,li,name,'ours speech',round(s1-s0,2),'clip speech',round(c1-c0,2),'ratio',round(rate,2))
old=json.load(open('heads/heads.json')) if os.path.exists('heads/heads.json') else {}
old.update(out); json.dump(old,open('heads/heads.json','w'),indent=1)
