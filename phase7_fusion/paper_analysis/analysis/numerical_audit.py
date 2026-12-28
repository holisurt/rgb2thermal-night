import os,sys,re,json; os.chdir('/home/claude/cp6r'); sys.path.insert(0,'.')
import numpy as np,pandas as pd,boot,glob
from boot import *
V='/home/claude/final/v15/analysis/'; boot.col.update(ssim='ssim')
rows=[]; tex=open('/home/claude/final/v15/named.tex').read()
EV='CP6/CP6b per_image.csv, per_object.csv (merged raw evaluation rows)'
def add(sec,desc,rep,src,form,val,prot,tol=None,note='',status=None):
    d=''
    if status is None:
        if isinstance(rep,(int,float)) and isinstance(val,(int,float,np.floating)): d=abs(float(rep)-float(val)); status='VERIFIED' if d<=(tol or 0)+1e-9 else 'MISMATCH'
        else: status='VERIFIED' if str(rep)==str(val) else 'MISMATCH'
    rows.append(dict(claim_id=f'C{len(rows)+1:03d}',section=sec,claim_description=desc,reported_value=rep,source_file=src,source_column_or_formula=form,recomputed_value=val if not isinstance(val,(float,np.floating)) else round(float(val),5),difference=round(d,5) if d!='' else '',evaluation_protocol=prot,verification_status=status,notes=note))
FULL='full setting, all seeds'; HO='held-out clusters, 2,000 within-domain splits'
# --- raw levels, recomputed from evaluation rows
N={'msrs':'MSRS','fmb7':'FMB (M3FD)','fmb':'FMB (MSRS)','m3fdN':'M3FD','kaistN':'KAIST','llvipN':'LLVIP'}; C={'T':'TG','B':'B','Avg.':'AVG','Fus.':'R2-sym'}
LV={}
for t in T:
    for k,c in C.items():
        g=I[(I.tag==t)&(I.config==c)]; sm=lambda q,x:q.groupby('seed')[x].mean().mean()
        o=O[(O.tag==t)&(O.config==c)]
        LV[t,k]={'PR':o.groupby('seed').hit.mean().mean(),'r':sm(g,'pearson'),'DISTS':sm(g,'dists'),'FHR':sm(g if t=='msrs' else g[g.n_blobs_gt>0],'false_hot_per_img'),'PSNR':sm(g,'psnr'),'SSIM':sm(g,'ssim')}
i=tex.index('\\label{tab:main}'); tab=tex[i:tex.index('\\end{table}',i)]; L=[l for l in tab.split('\n') if re.match(r'(MSRS|FMB|M3FD|KAIST|LLVIP) ?.*&',l)]; assert len(L)==12
num=lambda c:float(re.search(r'\d*\.\d+',c).group())
for b,ms in enumerate((['PR','r','DISTS'],['FHR','PSNR','SSIM'])):
    for a,t in enumerate(T):
        c=L[6*b+a].split('&')[1:]
        for j,m in enumerate(ms):
            for q,k in enumerate(C): add('Table 3',f'{N[t]}, {k}, {m}',num(c[4*j+q]),EV,f'mean over seeds of the image/object mean of {m}',LV[t,k][m],FULL,tol={'FHR':.005,'PSNR':.05}.get(m,.0005))
sel={'msrs':'Fus.','fmb7':'Fus.','fmb':'B','m3fdN':'T','kaistN':'B','llvipN':'B'}
m4=lambda f:((f('fmb7')+f('fmb'))/2+f('m3fdN')+f('kaistN')+f('llvipN'))/4
i=tex.index('\\label{tab:sum}'); tab=tex[i:tex.index('\\end{table}',i)]
for name,pick in (('ThermalGen',lambda t:'T'),('TherA (night)',lambda t:'B'),('Pixel average',lambda t:'Avg.'),('\\method{}, always fuse',lambda t:'Fus.'),('\\method{}, domain selection',lambda t:sel[t])):
    l=[x for x in tab.split('\n') if x.startswith(name)][0].split('&')[1:]
    for m,c in zip(('PR','r','DISTS','FHR','PSNR','SSIM'),l): add('Table 2',f'{name.replace(chr(92)+"method{}","TAB-Fuse")}, {m}',num(c),EV,'((FMB_M3FD+FMB_MSRS)/2+M3FD+KAIST+LLVIP)/4',m4(lambda t:LV[t,pick(t)][m]),FULL+', MSRS excluded, FMB counted once',tol={'FHR':.005,'PSNR':.05}.get(m,.0005),note='decisions made on the same images' if 'selection' in name else '')
# Table 4
A=pd.read_pickle('/tmp/A.pkl'); i=tex.index('\\label{tab:select}'); tab=tex[i:tex.index('\\end{tabular*}',i)]
for t in T:
    l=[x for x in tab.split('\n') if x.startswith(N[t]+' &')][0].split('&'); rho=A[A.tag==t].groupby('name').a1.mean().mean(); a,b=LV[t,'T']['r'],LV[t,'B']['r']; al=np.clip((b-rho*a)/((1-rho)*(a+b)),0,1); ac=1/(2+np.sqrt(2*(1+rho)))
    for d,c,v,tol in (('rho',l[1],rho,.0005),('q',l[2],min(a,b)/max(a,b),.005),('q*',l[3],np.sqrt(2*(1+rho))-1,.005),('alpha*',l[4],al,.005)): add('Table 4',f'{N[t]}, {d}',num(c),'stored r(T,B) features; '+EV,'Eq. (4) and q* = sqrt(2(1+rho))-1',v,FULL+'; rho on stored seeds',tol)
    add('Table 4',f'{N[t]}, selected output',l[5].strip().rstrip('\\'),'as above','Eq. (6)','ThermalGen' if al<=ac else 'TherA' if al>=1-ac else 'Fusion',FULL)
# Table 5
Q=pd.read_csv(V+'selection_baseline_summary.csv',dtype={'calibration':str}); R=pd.read_csv(V+'selection_baseline_results.csv',dtype={'calibration':str}); i=tex.index('\\label{tab:base}'); tab=tex[i:tex.index('\\end{table}',i)]
for name,k in (('Best single','A best single'),('Direct selection','B direct (T,B,TAB)'),('Direct, pixel','C direct (T,B,AVG)'),('Rule','D rule Eq.(7)')):
    l=[x for x in tab.split('\n') if x.startswith(name)][0].split('&')[2:]
    for h,(x,y,z) in zip(('20','half'),(l[:3],l[3:])):
        q=Q[(Q.calibration==h)&(Q.method==k)].iloc[0]
        for d,c,v,tol in (('accuracy (%)',x,q.acc_own_mean6,.0501),('mean r',y,q.mean_heldout_r,.0005),('regret (x1e-3)',z,1000*q.regret_common,.0501)): add('Table 5',f'{name}, calibration {h}, {d}',num(c),'selection_baseline_summary.csv','selection_baselines.py',v,HO,tol)
g=lambda c,s,m:R[(R.calibration==c)&(R.setting==s)&(R.method==m)].accuracy_own_pool.iloc[0]
oth=min(g('half',N[t],'D rule Eq.(7)') for t in T[:-1])
add('Abstract, Exp. 3','Rule correct on held-out half, LLVIP (lowest setting), %',98.5,'selection_baseline_results.csv','accuracy_own_pool',g('half','LLVIP','D rule Eq.(7)'),HO,.0501,'98.55 before truncation; V13 printed 98.6. Candidate pool T, B, TAB')
add('Audit only','Rule correct on held-out half, all other settings, %',100.0,'selection_baseline_results.csv','min over five settings',oth,HO,1e-9)
add('Exp. 3','Rule, about 20 images, LLVIP, %',84.9,'selection_baseline_results.csv','accuracy_own_pool',g('20','LLVIP','D rule Eq.(7)'),HO,.0501); add('Audit only','Rule, about 20 images, FMB (M3FD), %',87.6,'selection_baseline_results.csv','accuracy_own_pool',g('20','FMB (M3FD)','D rule Eq.(7)'),HO,.0501,'V13 printed 88.6 from other random splits; seeds 1-4 give 88.1-89.8')
add('Exp. 3','Agreement of rule and direct selection, minimum, % (at least)',94.9,'selection_baseline_results.csv','agreement rule = direct B, min over settings, both budgets',min(g(c,N[t],'agreement rule = direct B') for t in T for c in ('half','20')),HO,.0501)
f=lambda m,h='half':Q[(Q.calibration==h)&(Q.method==m)].mean_heldout_r.iloc[0]
add('Exp. 3','Rule minus best single generator, half split',.005,'selection_baseline_summary.csv','difference of unrounded means',f('D rule Eq.(7)')-f('A best single'),HO,.0005,'four datasets, MSRS excluded')
add('Exp. 3','Rule minus best single generator, about 20 images',.003,'selection_baseline_summary.csv','difference of unrounded means',f('D rule Eq.(7)','20')-f('A best single','20'),HO,.0005,'four datasets, MSRS excluded')
add('Conclusion','Rule, mean held-out r, half split',.691,'selection_baseline_summary.csv','mean_heldout_r',f('D rule Eq.(7)'),HO,.0005); add('Conclusion','Direct selection, mean held-out r, half split',.691,'selection_baseline_summary.csv','mean_heldout_r',f('B direct (T,B,TAB)'),HO,.0005)
PB=pd.read_csv(V+'pipeline_bootstrap.csv')
for x in PB.itertuples(): add('Exp. 3',f'95% interval of {x.comparison}, calibration {x.calibration}, includes zero',True,'pipeline_bootstrap.csv','cluster bootstrap repeating calibration and selection',bool(x.ci_low<=0<=x.ci_high),HO+', outer cluster bootstrap',note=f'{x.difference:+.4f} [{x.ci_low:+.4f}, {x.ci_high:+.4f}]')
SA=pd.read_csv(V+'selection_vs_always_reselected.csv')
for x in SA.itertuples():
    good=(x.selection_minus_always>0)==(x.metric in('PR','r','PSNR','SSIM')); want='better' if x.metric in('r','DISTS','PSNR','SSIM') else 'worse'
    add('Exp. 3',f'Selection vs always fusing, {x.metric}, {x.resampling}: significantly {want}',want,'selection_vs_always_reselected.csv','bootstrap, decision re-estimated in each resample',('better' if good else 'worse') if x.ci_low*x.ci_high>0 else 'n.s.',FULL,note=f'{x.selection_minus_always:+.4f} [{x.ci_low:+.4f}, {x.ci_high:+.4f}]')
add('Abstract','Best single generator per setting, mean r',.687,EV,'max(r_T, r_B) per setting, averaged as Table 2',m4(lambda t:max(LV[t,'T']['r'],LV[t,'B']['r'])),FULL,.0005)
add('Conclusion','Settings where fusion exceeds both generators in r',2,EV,'r of balanced fusion > max(r_T, r_B)',sum(LV[t,'Fus.']['r']>max(LV[t,'T']['r'],LV[t,'B']['r']) for t in T),FULL,0)
# text claims
add('Abstract','Selection, mean r',.691,EV,'as Table 2',m4(lambda t:LV[t,sel[t]]['r']),FULL,.0005,'held-out value from Table 5 is also .691'); add('Abstract','Better fixed generator (TherA), mean r',.655,EV,'as Table 2',m4(lambda t:LV[t,'B']['r']),FULL,.0005); add('Abstract','Always fusing, mean PR',.595,EV,'as Table 2',m4(lambda t:LV[t,'Fus.']['PR']),FULL,.0005)
n={t:I[I.tag==t].name.nunique() for t in T}; add('Audit only','Salient persons, total',855,EV,'FMB once',int(sum(O[(O.tag==t)&(O.config=='TG')][['stem','obj']].drop_duplicates().shape[0] for t in T if t!='fmb')),'-',0); add('Abstract, 2.5','Images',714,EV,'distinct images, FMB once',int(sum(n.values())-n['fmb']),'-',0)
for t,v in (('msrs',98),('fmb',175),('m3fdN',81),('kaistN',240),('llvipN',120)): add('Table 1',f'{N[t] if t!="fmb" else "FMB"} images',v,EV,'distinct names',int(n[t]),'-',0)
for t,v in (('msrs',181),('fmb',219),('m3fdN',196),('kaistN',202),('llvipN',57)):
    o=O[(O.tag==t)&(O.config=='TG')]; add('Table 1',f'{N[t] if t!="fmb" else "FMB"} salient persons',v,EV,'person objects with contrast > .25 in the real image',int(o[['stem','obj']].drop_duplicates().shape[0]),'-',0)
for t,v in (('msrs',98),('fmb',128),('m3fdN',50),('kaistN',206),('llvipN',24)):
    q=I[(I.tag==t)&(I.config=='TG')].groupby('name').n_blobs_gt.max(); add('Table 1',f'{N[t] if t!="fmb" else "FMB"} images with real hot regions',v,EV,'n_blobs_gt > 0',int((q>0).sum()),'-',0)
F=pd.read_csv(V+'summary_means.csv',index_col=0)
add('Exp. 4','Mean DISTS with ThermalGen tone',.243,EV,'config R2 (F_eq)',F.loc['F_eq','DISTS'],FULL,.0005); add('Exp. 4','Mean PSNR with ThermalGen tone',17.2,EV,'config R2 (F_eq)',F.loc['F_eq','PSNR'],FULL,.05); add('Exp. 4','Mean PSNR with balanced tone',18.5,EV,'config R2-sym',F.loc['TAB always','PSNR'],FULL,.05); add('Exp. 4','Mean DISTS with balanced tone',.225,EV,'config R2-sym',F.loc['TAB always','DISTS'],FULL,.0005)
fa=lambda c:m4(lambda t:I[(I.tag==t)&(I.config==c)].groupby('seed').false_hot_per_img.mean().mean())
for c,v,nm in (('R2-sym',2.34,'fusion'),('TG',2.69,'ThermalGen'),('B',3.53,'TherA')): add('Exp. 1',f'Mean FHR including images without real hot regions, {nm}',v,EV,'mean of false_hot_per_img over all images',fa(c),FULL,.005)
for nm,x,v in (('relative to TherA','B',-1.83),('relative to ThermalGen','T',.61)): add('Exp. 1',f'KAIST FHR change of fusion {nm}',v,EV,'difference of Table 3 levels',LV['kaistN','Fus.']['FHR']-LV['kaistN',x]['FHR'],FULL,.005)
raw=[]
for t in T:
    d=pd.read_csv(f'a/sources_merged/{t}/per_object.csv',usecols=['seed','config','cls','z_gt','z_pred']); raw.append(d[(d.cls=='person')&d.config.isin(['TG','B','R2-sym'])].assign(tag=t))
raw=pd.concat(raw); ok=0
for tau in (.1,.15,.2,.25,.3,.35,.4,.5):
    q=raw[raw.z_gt>tau]; s=(q.z_pred>tau).groupby([q.config,q.tag,q.seed]).mean().groupby(level=[0,1]).mean(); v={c:m4(lambda t,c=c:s[c][t]) for c in ('TG','B','R2-sym')}; ok+=v['R2-sym']>max(v['TG'],v['B'])
add('Exp. 1','Number of tau_c values where mean PR of fusion exceeds both generators',8,EV,'z_gt, z_pred thresholds .1 .15 .2 .25 .3 .35 .4 .5',int(ok),FULL,0)
def crit(ref):
    n=0;w=[]
    for t in T:
        e={}
        for m in('PR','r','DISTS','FHR'): x,z=bs(t,'R2-sym',ref,m,np.random.default_rng(0)); e[m]=(x,*np.percentile(z,[2.5,97.5]))
        if e['PR'][0]>=.05 and e['PR'][1]>0 and e['r'][1]>=-.01 and e['DISTS'][0]<=.01 and e['FHR'][0]<=1.5: n+=1; w.append(N[t])
    return n,w
f5=pd.read_csv('a/data/FMB_v2/eval_set.csv',dtype=str); m5={x.split('/')[-1].split('.')[0].zfill(5):c for x,c in zip(f5.file,f5.cluster)}
def sig(t,b,m):
    e,z=bs(t,'R2-sym',b,m,np.random.default_rng(0)); lo,hi=np.percentile(z,[2.5,97.5]); return bool(lo*hi>0 and min(abs(lo),abs(hi))>1e-12)
def marks(): return {(t,b,m):sig(t,b,m) for t in('fmb7','fmb') for b in('TG','B','AVG') for m in('PR','r','DISTS','FHR','PSNR','ssim')}
a0=marks(); c0=[crit(r) for r in('TG','B')] if 'crit' in dir() else None; boot.CL['fmb7']=boot.CL['fmb']=m5; a1=marks(); c1=[crit(r) for r in('TG','B')]; boot.CL['fmb7']=boot.CL['fmb']=None
ch=sorted(k for k in a0 if a0[k]!=a1[k]); add('2.5','FMB marks lost under cluster resampling',2,EV,'bootstrap by image vs by cluster',len(ch),FULL,0,str(ch)); add('2.5','Improvement decisions changed under cluster resampling of FMB',0,EV,'criterion re-evaluated',int(c0!=c1),FULL,0)
for r,v,nm in(('TG',4,'ThermalGen'),('B',1,'TherA')): k,w=crit(r); add('Exp. 1',f'Settings meeting the improvement criterion over {nm}',v,EV,'paired bootstrap, 2,000 resamples',k,FULL,0,', '.join(w))
S3=pd.read_csv(V+'table3_source.csv').fillna(''); add('Exp. 1','Comparisons where pixel average is significantly better',13,V.split('/')[-2]+'/table3_source.csv','subscript A',int(S3.down.str.contains('A').sum()),FULL,0,'FMB (M3FD) PR has an interval bound of -4e-19 and is not marked'); add('Exp. 1','Comparisons where pixel average is significantly worse',15,'table3_source.csv','superscript A',int(S3.up.str.contains('A').sum()),FULL,0)
J=pd.read_csv(V+'sweep_scores.csv'); add('Fig. 3','J at alpha=.5, balanced tone',.833,'stats10/score.csv','TAB_J',J.TAB_J[5],FULL,.0005); add('Exp. 2','argmax J',.5,'stats10/score.csv','TAB_J',float(J.alpha[J.TAB_J.idxmax()]),FULL,0); add('Exp. 2','argmax J without DISTS',.5,'stats10/score.csv','TAB_J_noDISTS',float(J.alpha[J.TAB_J_noDISTS.idxmax()]),FULL,0)
ck=pd.read_csv('b/P4/P10/stats10/score_checks.csv'); lo=ck[ck.check.str.match(r'argmax J without')]; add('Exp. 2','Leave-one-setting-out runs with peak at .5',5,'stats10/score_checks.csv','argmax J without <setting>',int((lo.value==.5).sum()),FULL,0)
Z=pd.read_csv('/home/claude/codex/pkg/data/08_ablation_balanced_score.csv').set_index('method').J_score; add('Exp. 4','J of equal weights, ThermalGen tone',.828,'08_ablation_balanced_score.csv','J_score',Z['TAB-Fuse (alpha=0.5)'],FULL+', ranges of the F_eq sweep',.0005,'different tone and normalization than .833'); add('Exp. 4','J of best alternative tested in all settings',.810,'08_ablation_balanced_score.csv','J_score, hot-region restoration',Z['Hot-region restoration (kappa=3)'],FULL+', ranges of the F_eq sweep',.0005)
E=pd.read_csv('/home/claude/codex/pkg2/data/10_equal_sample_control.csv'); e=E[(E.metric=='person_recall')&E.method.str.contains(r'1\+1')]
for r,v in(('ThermalGen, 2-sample average',4),('TherA tone-aligned, 2-sample average',2)): q=e[e.reference==r]; add('Exp. 4',f'Settings with significantly higher PR than {r}',v,'10_equal_sample_control.csv','ci95_low > 0',int((q.ci95_low>0).sum()),FULL,0,'lower: '+', '.join(q[q.ci95_high<0].setting))
P=pd.read_pickle(V+'P.pkl')
er=[];sf=[];gn=[]
for t in T:
    g=P[P.tag==t].groupby('name')[['TG','B','R2-sym','rho_fit']].mean().mean(); er.append(abs((g.TG+g.B)/np.sqrt(2*(1+g.rho_fit))-g['R2-sym'])); sf.append(np.sqrt((1+P[P.tag==t].rho_fit)/2).mean())
    if t in('msrs','fmb7'): al=(g.B-g.rho_fit*g.TG)/((1-g.rho_fit)*(g.TG+g.B)); h=lambda x:((1-x)*g.TG+x*g.B)/np.sqrt(1-2*x*(1-x)*(1-g.rho_fit)); gn.append(h(al)-h(.5))
add('2.2','Largest error of the domain-level approximation in mean r',.009,'selection_inputs.csv','|(r_T+r_B)/sqrt(2(1+rho)) - r_TAB|',max(er),FULL,.0005); add('2.1','Output SD relative to sigma(1/2), lowest setting mean',.78,'selection_inputs.csv','sqrt((1+rho)/2)',min(sf),FULL,.0051); add('2.1','Output SD relative to sigma(1/2), highest setting mean',.96,'selection_inputs.csv','sqrt((1+rho)/2)',max(sf),FULL,.005)
add('2.4','Gain in r from alpha* instead of 1/2 where fusion is selected (at most)',.005,'selection_inputs.csv','Eq. (3)',max(gn),FULL,.005,'upper bound')
D='/home/claude/codex/template_v2.md'; 
for d,v,s in (('r on MSRS without conditioning and initialization',.068,'run logs summarized in the project context file'),('r on MSRS with both, seed 42',.466,'as above')): add('2.5',d,v,'CONTEXT.md, TherA configuration section',s,'not recomputed in this audit','seed 42','','source value found, raw run not reprocessed',status='SOURCE CHECKED')
for d,v in (('TherA training pairs MSRS / KAIST / LLVIP','1,340 / 6,457 / 15,488'),('LLVIP images with TherA seeds','2 seeds'),('FMB images sharing scenes with M3FD','27 of 175'),('Night thermal images used for the mean latent','517'),('MSRS selection','182 - 30 - 54 = 98')): add('2.5, Limitations',d,v,'TherA supplement Table 4; project provenance files','-','-','-','','checked when V9-V13 were written, not repeated here',status='SOURCE CHECKED')
Rz=pd.DataFrame(rows); Rz.to_csv('/home/claude/final/v15/numerical_audit_v15.csv',index=False); print(Rz.verification_status.value_counts()); print(Rz[Rz.verification_status=='MISMATCH'].to_string())
