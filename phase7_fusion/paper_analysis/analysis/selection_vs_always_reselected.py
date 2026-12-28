import os,sys; os.chdir('/home/claude/cp6r'); sys.path.insert(0,'.')
import numpy as np,pandas as pd,boot
from boot import *
boot.col.update(ssim='ssim'); MM=['PR','r','DISTS','FHR','PSNR','ssim']
A=pd.read_pickle('/tmp/A.pkl'); A['name']=A.name.astype(str)
f=pd.read_csv('a/data/FMB_v2/eval_set.csv',dtype=str); m5={x.split('/')[-1].split('.')[0].zfill(5):c for x,c in zip(f.file,f.cluster)}
def run(fmbcl):
    if fmbcl: boot.CL['fmb7']=boot.CL['fmb']=m5
    T4=['fmb7','fmb','m3fdN','kaistN','llvipN']; K=['TG','B','R2-sym']; Z={}
    for t in T4:
        cc=boot.CL[t]; u=lambda n:(cc.get(str(n)) or cc.get(str(n).zfill(5))) if cc else str(n).zfill(5)
        ru=A[A.tag==t].groupby('name').a1.mean(); rd=pd.DataFrame({'u':[u(n) for n in ru.index],'v':ru.values}).groupby('u').v.agg(['sum','size'])
        units=sorted(rd.index); ix={x:i for i,x in enumerate(units)}; d={'rho':rd.reindex(units).to_numpy(float),'n':len(units)}
        for c in K:
            for m in MM:
                p=per(t,c,m); p['u']=[u(k[0]) if m=='PR' else u(k) for k in p.k]; g=p.groupby('u').v.agg(['sum','size']); M=np.zeros((len(units),2)); 
                for a,b in g.iterrows(): M[ix[a]]=b.values
                d[c,m]=M
        Z[t]=d
    def stat(W):
        out={m:0. for m in MM}; dec=[]
        for t in T4:
            d=Z[t]; w=W[t]; mu=lambda M:(w@M[:,0])/(w@M[:,1]); a,b,q=mu(d['TG','r']),mu(d['B','r']),mu(d['rho']); al=np.clip((b-q*a)/((1-q)*(a+b)),0,1); ac=1/(2+np.sqrt(2*(1+q))); c='TG' if al<=ac else 'B' if al>=1-ac else 'R2-sym'; dec.append(c)
            for m in MM: out[m]+=(mu(d[c,m])-mu(d['R2-sym',m]))*(.125 if t[:3]=='fmb' else .25)
        return out,tuple(dec)
    p,dec=stat({t:np.ones(Z[t]['n']) for t in T4}); rng=np.random.default_rng(0); B=[];ds=[]
    for _ in range(2000):
        W={t:np.bincount(rng.integers(0,Z[t]['n'],Z[t]['n']),minlength=Z[t]['n']).astype(float) for t in T4}; W['fmb']=W['fmb7']; o,x=stat(W); B.append(o); ds.append(x)
    B=pd.DataFrame(B); print('FMB by cluster' if fmbcl else 'FMB by image','| same decisions in',np.mean([x==dec for x in ds]),pd.Series(ds).value_counts().head(4).to_dict()); r=[]
    for m in MM: lo,hi=np.percentile(B[m],[2.5,97.5]); print(m,f'{p[m]:+.4f} [{lo:+.4f},{hi:+.4f}]','*' if lo*hi>0 else ''); r.append(dict(resampling='FMB by cluster' if fmbcl else 'FMB by image',metric='SSIM' if m=='ssim' else m,selection_minus_always=p[m],ci_low=lo,ci_high=hi))
    boot.CL['fmb7']=boot.CL['fmb']=None; return r
r=run(False)+run(True); pd.DataFrame(r).to_csv('/home/claude/final/v15/analysis/selection_vs_always_reselected.csv',index=False,float_format='%.6f')
print('--- FMB sensitivity: marks and criterion')
for t in('fmb7','fmb'):
    for ref in('TG','B'):
        for c in(None,m5):
            boot.CL[t]=c; e={}
            for m in('PR','r','DISTS','FHR'): x,z=bs(t,'R2-sym',ref,m,np.random.default_rng(0)); e[m]=(x,*np.percentile(z,[2.5,97.5]))
            print(t,ref,'cluster' if c else 'image','criterion',e['PR'][0]>=.05 and e['PR'][1]>0 and e['r'][1]>=-.01 and e['DISTS'][0]<=.01 and e['FHR'][0]<=1.5); boot.CL[t]=None
# mean row with FMB clusters
for b in('TG','B','AVG'):
    for m in MM:
        res=[]
        for c in(None,m5):
            boot.CL['fmb7']=boot.CL['fmb']=c; rng=np.random.default_rng(0); s7=diff('fmb7','R2-sym',b,m); s1=diff('fmb','R2-sym',b,m); n=len(s7[0]); j=rng.integers(0,n,(2000,n)); h=lambda s:s[0][j].sum(1)/s[1][j].sum(1); z=np.mean([(h(s7)+h(s1))/2]+[bs(q,'R2-sym',b,m,rng)[1] for q in T[3:]],0); lo,hi=np.percentile(z,[2.5,97.5]); res.append(bool(lo*hi>0))
        boot.CL['fmb7']=boot.CL['fmb']=None
        if res[0]!=res[1]: print('mean row changes',b,m,res)
print('done')
