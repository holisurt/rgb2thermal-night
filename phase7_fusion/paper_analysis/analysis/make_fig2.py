"""Fig. 2: qualitative comparison, seed 42. Input: fig2_inputs/<image>/ (256x256 8-bit outputs and persons.json).
Pixel average = round(0.5 T + 0.5 B) of the two stored outputs. Person contrasts for that column (P) come from the evaluation run
(per_object.csv, config AVG, seed 42) because the MSRS person masks are not stored here; r and F are recomputed and asserted."""
import json, numpy as np, cv2, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
from scipy import ndimage as ndi
from PIL import Image
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif'],'mathtext.fontset':'stix','pdf.fonttype':42})
D='fig2_inputs/'
ROWS=[('msrs_01258N','MSRS'),('kaistN_set11_V000_I00319','KAIST')]
COLS=[('rgb','RGB input'),('real','Real thermal'),('thermalgen','ThermalGen'),('thera','TherA (night)'),('avg','Pixel average'),('tabfuse','Balanced fusion')]
FALSE={'msrs_01258N':(8,5,2,2),'kaistN_set11_V000_I00319':(0,5,0,0)}                      # evaluation run, false_hot_per_img
R={'msrs_01258N':(.58822,.50608,.62964,.63924),'kaistN_set11_V000_I00319':(.26371,.72847,.52864,.62612)}  # evaluation run, pearson
AVG={'msrs_01258N':{'person1':.479,'person2':.986},'kaistN_set11_V000_I00319':{'person0':-.045,'person1':.294,'person2':.066,'person4':.276,'person6':-.186,'person8':.056}}
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)); CY,OR='#19c8ff','#ff8c1a'
def blobs(g):
    t=max(np.percentile(g,98.5),g.mean()+3*g.std()); lab,n=ndi.label(g>=t)
    return [lab==k for k in range(1,n+1) if (lab==k).sum()>=15]
def con(p,m):
    r=(cv2.dilate(m.astype(np.uint8),K)>0)&~m
    return (p[m].mean()-p[r].mean())/(p[r].std()+p[m].std()+1e-6)
L=lambda f:np.asarray(Image.open(f).convert('L'),float)
VH=222; N=len(COLS); W=4.80; left=.14; gap=.03; P=(W-left-(N-1)*gap)/N; Q=P*VH/256; cap=.125; top=.135; leg=.14
H=top+len(ROWS)*(Q+cap)+leg
fig=plt.figure(figsize=(W,H))
for i,(d,ds) in enumerate(ROWS):
    T={n:L(f'{D}{d}/{n}.png') for n,_ in COLS if n not in('rgb','avg')}; T['avg']=np.clip(np.rint(.5*T['thermalgen']+.5*T['thera']),0,255); y=T['real']
    # window from the four stored thermal images, as in V13, shared by the whole row
    lo,hi=np.percentile(np.concatenate([T[k].ravel() for k in('real','thermalgen','thera','tabfuse')]),[1,99])
    pers=json.load(open(f'{D}{d}/persons.json'))['persons']
    for j,(n,lab) in enumerate(COLS):
        x0=left+j*(P+gap); y0=H-top-(i+1)*Q-i*cap
        ax=fig.add_axes([x0/W,y0/H,P/W,Q/H]); ax.set_axis_off()
        if n=='rgb': ax.imshow(Image.open(f'{D}{d}/rgb.png'),extent=(0,256,256,0),interpolation='lanczos')
        else: ax.imshow(T[n],cmap='gray',vmin=lo,vmax=hi,extent=(0,256,256,0),interpolation='nearest')
        ax.set_aspect('auto'); ax.set_xlim(0,256); ax.set_ylim(VH,0)
        if i==0: fig.text((x0+P/2)/W,(H-top+.03)/H,lab,ha='center',va='bottom',fontsize=6.8,weight='bold')
        if n=='rgb': continue
        hit=0
        for o in pers:
            c=AVG[d][o['obj']] if n=='avg' else o['contrast'][n]; ok=c>.25; hit+=ok; q=o['bbox']
            ax.add_patch(Rectangle((q[0]-1.5,q[1]-1.5),q[2]-q[0]+3,q[3]-q[1]+3,fill=False,ec=CY,lw=.75,ls='-' if ok else (0,(1.5,1.1)),clip_on=True))
        if n!='real':
            F=[m for m in blobs(T[n]) if not con(y,m)>.25]; r=np.corrcoef(T[n].ravel(),y.ravel())[0,1]
            assert len(F)==FALSE[d][j-2] and abs(r-R[d][j-2])<1e-4,(d,n,len(F),r)
            for m in F:
                g=np.kron(cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8)),np.ones((4,4)))
                ax.contour((np.arange(1024)+.5)/4,(np.arange(1024)+.5)/4,g,[.5],colors=OR,linewidths=.75)
            print(d,n,round(r,3),hit,len(pers),len(F)); fig.text((x0+P/2)/W,(y0-.015)/H,rf'$r$ {r:.3f}, P {hit}/{len(pers)}, F {len(F)}',ha='center',va='top',fontsize=6.4)
    fig.text(.065/W,(y0+Q/2)/H,ds,rotation=90,ha='center',va='center',fontsize=6.8,weight='bold')
fig.legend(handles=[Line2D([],[],color=CY,lw=1.1,label='Person, contrast preserved'),Line2D([],[],color=CY,lw=1.1,ls=(0,(1.5,1.1)),label='Person, contrast not preserved'),Line2D([],[],color=OR,lw=1.1,label='False hot region')],loc='lower center',ncol=3,frameon=False,fontsize=6.6,bbox_to_anchor=(.52,-.004),handlelength=2.2,borderpad=0)
fig.savefig('../figures/qualitative.pdf',dpi=500); fig.savefig('/tmp/q.png',dpi=260); print(W,round(H,2))
