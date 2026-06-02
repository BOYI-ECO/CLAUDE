#!/usr/bin/env python3
"""Generate on-brand background / concept figures for the CLARiTy talk."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon
import os

OUT='figs/gen'; os.makedirs(OUT, exist_ok=True)
NAVY='#17406D'; BLUE='#0F6FC6'; CYAN='#009DD9'; TEAL='#0BD0D9'
TEALG='#10CF9B'; GREEN='#7CCA62'; OLIVE='#A5C249'; ORANGE='#F49100'; LBLUE='#DBEFF9'
C33='#2E6FB0'; C34='#F0A93B'; C43='#1FA98C'; C44='#E0631F'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13})

def box(ax,x,y,w,h,fc,ec,txt,fs=13,tc='white',weight='bold',round=0.12,lw=1.5,ha='center'):
    p=FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0.02,rounding_size={round}",
                     fc=fc,ec=ec,lw=lw,zorder=2)
    ax.add_patch(p)
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',fontsize=fs,color=tc,
            weight=weight,zorder=3,wrap=True)
    return p

def arrow(ax,x1,y1,x2,y2,color=NAVY,lw=3):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=22,
                 color=color,lw=lw,zorder=1,shrinkA=2,shrinkB=2))

def newax(w=16,h=9):
    fig,ax=plt.subplots(figsize=(w/1.6,h/1.6))
    ax.set_xlim(0,16); ax.set_ylim(0,9); ax.axis('off')
    return fig,ax

# ---------- BG-A: carbon budget uncertainty ----------
def fig_budget():
    fig,ax=plt.subplots(figsize=(8.6,5.0))
    comps=['Fossil CO$_2$\nemissions','Land-use\nchange (E$_{LUC}$)','Ocean\nsink','Land\nsink']
    val=[10.2,1.1,2.9,2.3]; err=[0.5,0.7,0.4,0.9]
    cols=[NAVY,ORANGE,CYAN,GREEN]
    x=np.arange(4)
    bars=ax.bar(x,val,yerr=err,capsize=7,color=cols,edgecolor='white',lw=1.5,
                error_kw=dict(ecolor='#444',elinewidth=2,capthick=2),width=0.62,zorder=3)
    for i,(v,e) in enumerate(zip(val,err)):
        rel=int(round(100*e/v))
        ax.text(i,v+e+0.35,f"±{e}\n({rel}%)",ha='center',va='bottom',fontsize=11,
                color=cols[i],weight='bold')
    # highlight ELUC
    ax.annotate('Largest relative\nuncertainty',xy=(1,1.1+0.7),xytext=(2.2,7.6),
                fontsize=12.5,color=ORANGE,weight='bold',ha='center',
                arrowprops=dict(arrowstyle='-|>',color=ORANGE,lw=2.2))
    ax.set_xticks(x); ax.set_xticklabels(comps,fontsize=11.5,weight='bold')
    ax.set_ylabel('Flux  (GtC yr$^{-1}$)',fontsize=12.5,weight='bold')
    ax.set_ylim(0,11.6)
    ax.set_title('Land-use change is the most uncertain term\nin the global carbon budget',
                 fontsize=14.5,weight='bold',color=NAVY)
    for s in ['top','right']: ax.spines[s].set_visible(False)
    ax.text(0.0,-0.20,'Approx. values, Global Carbon Budget 2024 (Friedlingstein et al., ESSD)',
            transform=ax.transAxes,fontsize=9,color='0.45',style='italic')
    fig.tight_layout(); fig.savefig(f'{OUT}/bg_budget.png',dpi=220,bbox_inches='tight',facecolor='white')
    plt.close(fig)

# ---------- BG-B: C3 vs C4 ----------
def plant(ax,cx,cy,color,kind='c3'):
    ax.plot([cx,cx],[cy,cy+1.5],color=color,lw=4,zorder=3,solid_capstyle='round')
    if kind=='c3':
        for dy,dx in [(1.5,0.0),(1.15,-0.55),(1.15,0.55),(0.8,-0.45),(0.8,0.45)]:
            ax.add_patch(Circle((cx+dx,cy+dy),0.28,fc=color,ec='white',lw=1.2,zorder=4))
    else:
        for dx in [-0.35,0,0.35,-0.18,0.18]:
            ax.plot([cx+dx,cx+dx*1.4],[cy+0.4,cy+1.9],color=color,lw=3.2,
                    solid_capstyle='round',zorder=3)
def fig_c3c4():
    fig,ax=newax()
    ax.add_patch(FancyBboxPatch((0.4,0.5),7.2,8.0,boxstyle="round,pad=0.05,rounding_size=0.2",
                 fc='#EAF4FB',ec=C33,lw=2,zorder=0))
    ax.add_patch(FancyBboxPatch((8.4,0.5),7.2,8.0,boxstyle="round,pad=0.05,rounding_size=0.2",
                 fc='#FDF3E6',ec=C44,lw=2,zorder=0))
    ax.text(4.0,7.9,'C$_3$ pathway',ha='center',fontsize=22,weight='bold',color=C33)
    ax.text(12.0,7.9,'C$_4$ pathway',ha='center',fontsize=22,weight='bold',color=C44)
    plant(ax,4.0,5.2,C33,'c3'); plant(ax,12.0,5.0,C44,'c4')
    ax.text(4.0,4.4,'Forests · soybean',ha='center',fontsize=14,weight='bold',color=NAVY)
    ax.text(12.0,4.4,'Sugarcane · maize ·\ntropical pasture grasses',ha='center',fontsize=14,weight='bold',color=NAVY)
    box(ax,2.1,2.7,3.8,1.0,C33,'white',r'$\delta^{13}$C  $\approx$  $-26‰$',fs=15,round=0.2)
    box(ax,10.1,2.7,3.8,1.0,C44,'white',r'$\delta^{13}$C  $\approx$  $-14‰$',fs=15,round=0.2)
    ax.text(4.0,1.6,'Lower productivity\n& water-use efficiency',ha='center',fontsize=12,color='0.25')
    ax.text(12.0,1.6,'High productivity\n& water-use efficiency',ha='center',fontsize=12,color='0.25')
    box(ax,2.2,8.7,11.6,0.0,'none','none','',fs=1)
    ax.text(8.0,0.05,'Different litter chemistry, root inputs and turnover  '
            r'$\rightarrow$  different soil-carbon response to land-use change',
            ha='center',fontsize=13.5,weight='bold',color=NAVY)
    fig.savefig(f'{OUT}/bg_c3c4.png',dpi=220,bbox_inches='tight',facecolor='white')
    plt.close(fig)

# ---------- BG-C: framework ----------
def fig_framework():
    fig,ax=newax(16,7.2); ax.set_ylim(0,7.2)
    ax.text(8,6.7,'Combining data, modelling & remote sensing to constrain the land-use carbon flux',
            ha='center',fontsize=14.5,weight='bold',color=NAVY)
    y=3.4; h=2.0; w=3.25
    xs=[0.3,4.05,8.1,12.15]
    labels=[('1,802 field\nobservations','across Brazil land-use\ntransitions',BLUE),
            ('C$_3$/C$_4$ carbon\nresponse functions','loss magnitude +\nrecovery timescale',TEALG),
            ('Process model\n(ORCHIDEE)','spatial soil-carbon\nturnover time  $\\tau$',CYAN),
            ('Land-use CO$_2$ flux','reduced budget\nuncertainty',ORANGE)]
    for i,(t,sub,c) in enumerate(labels):
        box(ax,xs[i],y,w,h,c,'white',t,fs=14.5,round=0.18)
        ax.text(xs[i]+w/2,y-0.55,sub,ha='center',va='center',fontsize=11,color='0.3',weight='bold')
    for i in range(3):
        arrow(ax,xs[i]+w,y+h/2,xs[i+1],y+h/2,color=NAVY,lw=3)
    verbs=['meta-analysis','constrain','apply spatially']
    for i,v in enumerate(verbs):
        ax.text((xs[i]+w+xs[i+1])/2,y+h/2+0.45,v,ha='center',fontsize=10.5,
                color=NAVY,style='italic')
    # brackets for the two work packages
    ax.annotate('',xy=(xs[0],1.5),xytext=(xs[1]+w,1.5),
                arrowprops=dict(arrowstyle='-',color=BLUE,lw=2))
    ax.text((xs[0]+xs[1]+w)/2,1.05,'MetaCRF  (this talk: meta-analysis)',ha='center',
            fontsize=12,weight='bold',color=BLUE)
    ax.annotate('',xy=(xs[2],1.5),xytext=(xs[3]+w,1.5),
                arrowprops=dict(arrowstyle='-',color=ORANGE,lw=2))
    ax.text((xs[2]+xs[3]+w)/2,1.05,'SpatialTau  (process modelling)',ha='center',
            fontsize=12,weight='bold',color=ORANGE)
    fig.savefig(f'{OUT}/bg_framework.png',dpi=220,bbox_inches='tight',facecolor='white')
    plt.close(fig)

# ---------- CRF synthesis (data-grounded ln fits from Fig 4) ----------
def fig_crf():
    fig,ax=plt.subplots(figsize=(8.2,5.0))
    x=np.linspace(1,50,200)
    fits={'C3-C3':(1.53,-5.16,C33),'C3-C4':(0.97,-3.35,C34),
          'C4-C3':(2.72,-8.29,C43),'C4-C4':(1.16,-3.86,C44)}
    for k,(a,b,c) in fits.items():
        ax.plot(x,a*np.log(x)+b,color=c,lw=3.2,label=k,solid_capstyle='round')
    ax.axhline(0,color='0.5',lw=1,ls='--')
    ax.set_xlabel('Years since land-use change',fontsize=12.5,weight='bold')
    ax.set_ylabel('SOC change rate\n(% of initial SOC yr$^{-1}$)',fontsize=12.5,weight='bold')
    ax.set_title('Empirical C$_3$/C$_4$ carbon response functions',fontsize=14.5,weight='bold',color=NAVY)
    ax.legend(frameon=False,fontsize=12,ncol=2,loc='lower right')
    ax.set_xlim(0,50);
    for s in ['top','right']: ax.spines[s].set_visible(False)
    ax.annotate('C$_4$-directed transitions:\nsmaller early loss, faster recovery',
                xy=(6,(0.97*np.log(6)-3.35)),xytext=(15,-6.2),fontsize=11.5,color=NAVY,
                weight='bold',arrowprops=dict(arrowstyle='-|>',color='0.4',lw=1.8))
    fig.tight_layout(); fig.savefig(f'{OUT}/bg_crf.png',dpi=220,bbox_inches='tight',facecolor='white')
    plt.close(fig)

# ---------- SpatialTau concept / roadmap ----------
def fig_spatialtau():
    fig,ax=newax(16,8.2); ax.set_ylim(0,8.2)
    ax.text(8,7.7,'From empirical response functions to a spatial model constraint',
            ha='center',fontsize=14.5,weight='bold',color=NAVY)
    box(ax,0.5,5.4,4.6,1.5,TEALG,'white','C$_3$/C$_4$ carbon\nresponse functions',fs=14,round=0.18)
    box(ax,0.5,2.9,4.6,1.6,'white',CYAN,r'$\tau_{soil}=\dfrac{C_{soil}}{I}$'+'\nsoil-carbon turnover time',fs=14,tc=NAVY,round=0.18)
    arrow(ax,2.8,5.4,2.8,4.5,color=NAVY)
    ax.text(3.0,4.95,'adjust  $\\tau$  by\ntransition type',ha='left',fontsize=10.5,color=NAVY,style='italic')
    box(ax,6.2,3.3,4.3,3.2,LBLUE,CYAN,'',round=0.12,lw=2,tc=NAVY)
    ax.text(8.35,6.15,'Apply spatially\nacross Brazil',ha='center',fontsize=12.5,weight='bold',color=NAVY)
    # tiny stylised map dots
    np.random.seed(1)
    mx=8.35+np.random.uniform(-1.4,1.4,60); my=4.7+np.random.uniform(-1.1,1.1,60)
    ax.scatter(mx,my,s=np.random.uniform(8,60,60),c=TEALG,alpha=0.6,edgecolor='white',lw=0.4,zorder=4)
    arrow(ax,5.1,3.7,6.2,4.6,color=NAVY)
    box(ax,11.7,4.25,3.6,1.55,ORANGE,'white','Land-use\nCO$_2$ flux',fs=15,round=0.18)
    ax.text(13.5,3.92,'lower uncertainty · ORCHIDEE / bookkeeping',ha='center',fontsize=9.5,
            color='#B5651D',style='italic')
    arrow(ax,10.5,4.9,11.7,5.0,color=NAVY)
    ax.add_patch(FancyBboxPatch((0.5,0.5),15.0,1.5,boxstyle="round,pad=0.04,rounding_size=0.15",
                 fc='#FFF6E9',ec=ORANGE,lw=2,zorder=1))
    ax.text(8.0,1.25,'Process-modelling component  (work package 04_SpatialTau)  —  spatial τ maps in progress',
            ha='center',fontsize=12.5,weight='bold',color='#B5651D')
    fig.savefig(f'{OUT}/bg_spatialtau.png',dpi=220,bbox_inches='tight',facecolor='white')
    plt.close(fig)

fig_budget(); fig_c3c4(); fig_framework(); fig_crf(); fig_spatialtau()
print("backgrounds done:", os.listdir(OUT))
