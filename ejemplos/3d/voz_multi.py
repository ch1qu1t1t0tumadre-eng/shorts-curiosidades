# joins the narrator with character lines: python3 voz_multi.py work/vNN  (reads plan.json) -> voz.mp3, wf.json (30 fps, who = speaker)
# plan: {"tempo":1.12,"max_gap":0.2,"dlg_tempo":1.08,"inserts":[{"after":"purpose.","n":1,"file":"boss.mp3","who":"boss","words":[["A",.145,.16],...],"pre":.08,"post":.12}]}
import json,subprocess,sys,os,numpy as np
D=sys.argv[1]; P=json.load(open(f'{D}/plan.json')); SR=44100
def load(f,tempo): 
    r=subprocess.run(['ffmpeg','-v','error','-i',f'{D}/{f}','-af',f'atempo={tempo}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
def squeeze(x,maxgap):
    """shorten silences > maxgap to maxgap; returns audio and a time map"""
    h=441; n=len(x)//h; e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)); th=max(e.max()*0.018,1e-4); sil=e<th
    keep=np.ones(n,bool); i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            g=j-i; m=int(maxgap*100)
            if g>m: a=i+m//2; keep[a:j-(m-m//2)]=False
            i=j
        else: i+=1
    cum=np.concatenate([[0],np.cumsum(keep)])*h/SR
    out=[]; 
    # crossfade-free joins happen inside silence
    y=np.concatenate([x[k*h:(k+1)*h] for k in range(n) if keep[k]]); 
    return y,lambda t:float(np.interp(t,np.arange(n+1)*h/SR,cum))
raw=json.load(open(f'{D}/w.json')); W=[w for w in (raw if isinstance(raw,list) else raw['words']) if not w['text'].startswith('[') and w.get('type','word')=='word']
T=P['tempo']; nar,mp=squeeze(load('nar.mp3',T),P['max_gap']); words=[[w['text'],mp(w['start']/T),mp(w['end']/T),'nar'] for w in W]
cuts=[]
for ins in P['inserts']:
    c=0
    for i,w in enumerate(words):
        if w[0]==ins['after']:
            c+=1
            if c==ins.get('n',1):
                t=(w[2]+words[i+1][1])/2 if i+1<len(words) else w[2]
                a,b=int((w[2]-0.03)*SR),int((words[i+1][1]+0.02)*SR); seg=nar[a:b]; h=220
                if len(seg)>h*3: k=np.argmin([np.abs(seg[j*h:(j+1)*h]).mean() for j in range(len(seg)//h)]); t=(a+k*h)/SR
                cuts.append((t,i,ins)); break
    else: raise SystemExit('no '+ins['after'])
cuts.sort(key=lambda c:c[0]); out=[]; pos=0.0; WF=[]; prev=0.0; pi=0; DT=P.get('dlg_tempo',1.08)
def put(a): 
    global pos; out.append(a); pos+=len(a)/SR
def rms(a): v=a[np.abs(a)>0.02]; return np.sqrt((v**2).mean()) if len(v) else 1
R=rms(nar)
for t,i,ins in cuts+[(len(nar)/SR,len(words)-1,None)]:
    s=nar[int(prev*SR):int(t*SR)].copy(); f=min(300,len(s)//2); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); off=pos-prev; put(s)
    WF+= [{'t':w[0],'f0':round((w[1]+off)*30),'f1':round((w[2]+off)*30),'who':'nar'} for w in words[pi:i+1]]; pi=i+1; prev=t
    if ins:
        put(np.zeros(int(ins.get('pre',.08)*SR),np.float32)); d,m2=squeeze(load(ins['file'],DT),P['max_gap']); d*=R/rms(d)*ins.get('gain',1.0); d=np.tanh(d*0.9)/0.9; o=pos; put(d)
        WF+=[{'t':a,'f0':round((m2(b/DT)+o)*30),'f1':round((m2(c/DT)+o)*30),'who':ins['who']} for a,b,c in ins['words']]
        put(np.zeros(int(ins.get('post',.1)*SR),np.float32))
y=np.concatenate(out); y/=max(1,np.abs(y).max()/0.97)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',f'{D}/voz.mp3'],input=y.astype(np.float32).tobytes(),check=True)
json.dump(WF,open(f'{D}/wf.json','w')); print(' '.join(f"{w['t']}@{w['f0']}"+('' if w['who']=='nar' else '/'+w['who']) for w in WF)); print(len(y)/SR, round(len(y)/SR*30))
