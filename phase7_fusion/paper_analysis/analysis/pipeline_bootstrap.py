"""Uncertainty of the selection comparisons (V15), from selection_inputs.csv. No generator is run.
Estimand: expected difference in held-out mean r between two selection strategies, for calibration/evaluation splits of a dataset
made of clusters like the observed ones. Outer loop: clusters (images on MSRS) are resampled with replacement within each dataset;
both FMB styles use the same resample. Inner loop: the unique clusters of the resample are split at random, copies stay on one side,
calibration AND selection are repeated, and the held-out difference is averaged over the inner splits. The 95% interval is the
percentile interval over the outer resamples, so the overlapping splits are never treated as independent observations.
Usage: python pipeline_bootstrap.py [--outer 2000 --inner 40]"""
import argparse, numpy as np, pandas as pd
from selection_baselines import rule
S=['MSRS','FMB (M3FD)','FMB (MSRS)','M3FD','KAIST','LLVIP']; C=['r_T','r_B','r_AVG','r_TAB']
def load():
    d=pd.read_csv('selection_inputs.csv',dtype={'image':str,'cluster':str}); D={}
    for s in S:
        p=d[d.setting==s].groupby('image').agg(cluster=('cluster','first'),**{c:(c,'mean') for c in C},rho=('rho_stored','mean')); g=p.groupby('cluster')
        D[s]=(g[C+['rho']].sum().to_numpy(),g.size().to_numpy(float),list(g.groups))
    assert D['FMB (M3FD)'][2]==D['FMB (MSRS)'][2]; return D
def picks(c):
    return {'A':c[:,[0,1]].argmax(1),'B':np.array([0,1,3])[c[:,[0,1,3]].argmax(1)],'C':c[:,[0,1,2]].argmax(1),'D':rule(c[:,0],c[:,1],c[:,4])[0]}
def splits(G,k,w,n,mode,rng):
    """n random splits; w = multiplicity of each cluster. Returns calibration and evaluation means."""
    u=np.flatnonzero(w); kk=k[u]*w[u]; GG=G[u]*w[u][:,None]; m=len(u); R=rng.random((n,m)).argsort(1); W=np.zeros((n,m),bool)
    if mode=='half': np.put_along_axis(W,R[:,:m//2],True,1)
    else: np.put_along_axis(W,R,np.cumsum(kk[R],1)-kk[R]<mode,1)
    ok=(W.sum(1)<m); W=W[ok]; return (W@GG)/(W@kk)[:,None],(~W@GG)/(~W@kk)[:,None]
def est(D,w,n,mode,rng):
    o={}
    for s in S[1:]:
        G,k,_=D[s]; c,e=splits(G,k,w[s],n,mode,rng); P=picks(c); i=np.arange(len(c)); o[s]={x:e[i,p].mean() for x,p in P.items()}
    m=lambda x:(o['FMB (M3FD)'][x]+o['FMB (MSRS)'][x])/8+(o['M3FD'][x]+o['KAIST'][x]+o['LLVIP'][x])/4
    return {x:m(x) for x in 'ABCD'}
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--outer',type=int,default=2000); a.add_argument('--inner',type=int,default=40); a=a.parse_args(); D=load(); rows=[]
    for mode in ('half',20):
        rng=np.random.default_rng(0); one={s:np.ones(len(D[s][1])) for s in S}; p=est(D,one,20000,mode,rng); B=[]
        for _ in range(a.outer):
            w={s:np.bincount(rng.integers(0,len(D[s][1]),len(D[s][1])),minlength=len(D[s][1])).astype(float) for s in S}; w['FMB (MSRS)']=w['FMB (M3FD)']; B.append(est(D,w,a.inner,mode,rng))
        B=pd.DataFrame(B)
        for x,n in (('A','best single generator'),('B','direct selection'),('C','direct, pixel average')):
            z=B.D-B[x]; lo,hi=np.percentile(z,[2.5,97.5]); rows.append(dict(calibration=mode,comparison=f'rule - {n}',difference=p['D']-p[x],ci_low=lo,ci_high=hi,share_positive=(z>0).mean(),bootstrap_mean=z.mean()))
    R=pd.DataFrame(rows); R.to_csv('pipeline_bootstrap.csv',index=False,float_format='%.6f'); print(R.round(5).to_string())
