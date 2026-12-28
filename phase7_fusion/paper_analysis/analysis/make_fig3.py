"""Fig. 3: normalized scores over the TAB-Fuse sweep. Input: sweep_scores.csv (stats10/score.csv of the CP6b run)."""
import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif'],'mathtext.fontset':'stix','pdf.fonttype':42,'font.size':7.5})
d=pd.read_csv('sweep_scores.csv'); x=d.alpha
f,a=plt.subplots(figsize=(2.12,1.53)); f.subplots_adjust(.165,.2,.985,.79)
R=[('TAB_PR','PR','#257de0','--','s'),('TAB_r','$r$','#d9571c','-','^'),('TAB_DISTS','DISTS','#009a7b',':','D'),('TAB_FHR','FHR','#8a6100','-.','v')]
a.axvline(.5,color='#9a9a9a',lw=.7,ls=(0,(2,2)),zorder=0)
for k,l,col,ls,m in R: a.plot(x,d[k],color=col,ls=ls,lw=.9,marker=m,ms=2.4,mew=0,label=l)
J=d.TAB_J.values; a.plot(x,J,color='#111111',lw=2.0,label=r'$J(\alpha)$',zorder=5); a.plot(.5,J[5],'o',color='#111111',ms=5,mec='white',mew=.8,zorder=6)
a.annotate(f'$J$ = {J[5]:.3f}',(.5,J[5]),(.53,.235),ha='left',fontsize=7.5)
a.set(xlim=(0,1),ylim=(.15,1),xlabel=r'Coefficient $\alpha$'); a.set_ylabel('Normalized score',labelpad=2); a.set_xticks([0,.25,.5,.75,1],['0','0.25','0.5','0.75','1']); a.set_yticks([.2,.4,.6,.8,1]); a.grid(axis='y',color='#e6e6e6',lw=.5); a.set_axisbelow(True)
for s in('top','right'): a.spines[s].set_visible(False)
a.tick_params(length=2,pad=2); h,l=a.get_legend_handles_labels(); o=[4,0,1,2,3]
f.legend([h[i] for i in o],[l[i] for i in o],loc='upper center',ncol=3,frameon=False,handlelength=2.2,columnspacing=.8,handletextpad=.4,borderpad=0,labelspacing=.25,bbox_to_anchor=(.55,1.0))
f.savefig('../figures/sweep.pdf'); f.savefig('/tmp/sweep.png',dpi=220)
