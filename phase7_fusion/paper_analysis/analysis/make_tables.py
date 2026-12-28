"""Writes tab_summary.tex, tab_settings.tex and tab_baselines.tex from the audited numbers (summary_means.csv, table3_source.csv, selection_baseline_*.csv)."""
import pandas as pd, numpy as np
M=['PR','r','DISTS','FHR','PSNR','SSIM']; low={'DISTS','FHR'}
fm={'PR':'%.3f','r':'%.3f','DISTS':'%.3f','SSIM':'%.3f','FHR':'%.2f','PSNR':'%.1f'}
def s(m,v): x=fm[m]%v; return x.lstrip('0') if m in('PR','r','DISTS','SSIM') else x
d=pd.read_csv('summary_means.csv',index_col=0)
R=[('ThermalGen','TG'),('TherA (night)','B'),('Pixel average','AVG'),(r'\method{}, always fuse','TAB always'),(r'\method{}, domain selection','TAB select')]
b={m:(min if m in low else max)(float(fm[m]%d.loc[k,m]) for _,k in R) for m in M}
o=''
for n,k in R:
    if k=='TAB always': o+='\\addlinespace[1pt]\n'
    o+=n+' & '+' & '.join(('$\\mathbf{%s}$' if float(fm[m]%d.loc[k,m])==b[m] else '$%s$')%s(m,d.loc[k,m]) for m in M)+'\\\\\n'
open('tab_summary.tex','w').write(o)
t=pd.read_csv('table3_source.csv',dtype={'up':str,'down':str}).fillna(''); N=['MSRS','FMB (M3FD)','FMB (MSRS)','M3FD','KAIST','LLVIP']; C=['TG','B','AVG','TAB']
sel={'MSRS':'TAB','FMB (M3FD)':'TAB','FMB (MSRS)':'B','M3FD':'TG','KAIST':'B','LLVIP':'B'}
def block(ms):
    q=''
    for n in N:
        c=[]
        for m in ms:
            x=t[(t.setting==n)&(t.metric==m)].iloc[0]; v=[float(fm[m]%x[k]) for k in C]; w=(min if m in low else max)(v)
            for k,z in zip(C,v):
                y=s(m,x[k]); y='\\mathbf{%s}'%y if z==w else y
                if sel[n]==k: y='\\underline{%s}'%y
                if k=='TAB': y+=('^{\\mathsf{%s}}'%x.up if x.up else '')+('_{\\mathsf{%s}}'%x.down if x.down else '')
                c.append('$'+y+'$')
        q+=n+' & '+' & '.join(c)+'\\\\\n'
    return q
open('tab_settings1.tex','w').write(block(['PR','r','DISTS'])); open('tab_settings2.tex','w').write(block(['FHR','PSNR','SSIM']))
q=pd.read_csv('selection_baseline_summary.csv',dtype={'calibration':str})
B=[('Best single generator','$T$, $B$','A best single'),('Direct selection','$T$, $B$, $\\ft$','B direct (T,B,TAB)'),('Direct, pixel average','$T$, $B$, $(T+B)/2$','C direct (T,B,AVG)'),('Rule~\\eqref{eq:rule}','$T$, $B$, $\\ft$','D rule Eq.(7)')]
o=''
for n,p,k in B:
    c=[]
    for h in('20','half'):
        x=q[(q.calibration==h)&(q.method==k)].iloc[0]; c+=['%.1f'%x.acc_own_mean6,('%.3f'%x.mean_heldout_r).lstrip('0'),'%.1f'%(1000*x.regret_common)]
    o+=f'{n} & {p} & '+' & '.join(c)+'\\\\\n'
open('tab_baselines.tex','w').write(o); print(open('tab_summary.tex').read(),o)
