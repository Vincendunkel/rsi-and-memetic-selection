"""Check chapters 6 and 7. Run with --plot to regenerate thresholds.png."""
from pathlib import Path
import sys
import numpy as np

def selected(z):
    x = np.log(z)
    F = z-1-x
    share = -np.expm1(-F)*np.exp(-.4*x)/(-np.expm1(-F-.4*x))
    g = 2-3/z
    return share, g, share*g

def reset(u):
    p = (.8-u+np.sqrt((.8-u)**2+4*u))/2
    return p, 1.8/(1+p)

def check():
    for z in (1.2,2,5,20):
        p,g,v=selected(z)
        r=np.exp(z-1-.6*np.log(z))
        q=z**(-.4)
        np.testing.assert_allclose(p,r*q*p/(1+(r-1)*p))
        grid=np.linspace(0,5,50001)
        optimum=grid[np.argmax(z*(1-np.exp(-grid))-grid)]
        assert abs(optimum-np.log(z))<.00006
        print(f'z={z} p={p:.6f} g={g:.6f} v={v:.6f}')
    z=np.linspace(1.5,30,285001)
    i=np.argmax(selected(z)[2])
    print('Grid peak on [1.5,30]',z[i],selected(z[i])[2])
    for u in (.001,.01,.1):
        p,alpha=reset(u)
        print('u, p, alpha, timescale:',u,p,alpha,1/(1-alpha))
        for omega in (0,.4,1):
            private=public=0.
            for t in range(1,5001):
                # private is total excess divided by all projects, including nonusers
                private=1.8*(private+p*(1-omega))/(1+p)
                public+=omega*p
                p=(1.8*p+u*(1-p))/(1+p)
            direct=private+public
            closed=p*(omega*t+(1-omega)*alpha*(1-alpha**t)/(1-alpha))
            np.testing.assert_allclose(direct,closed)
    print('Threshold and reset checks passed.')

def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                         'axes.spines.top':False,'axes.spines.right':False,
                         'axes.spines.left':False,'axes.edgecolor':'#b5c2c5',
                         'axes.unicode_minus':False,'text.color':'#163349'})
    fig, (a,b)=plt.subplots(1,2,figsize=(13,5))
    fig.subplots_adjust(left=.075,right=.97,top=.74,bottom=.16,wspace=.27)
    fig.text(.055,.887,'Does competition sustain progress?',fontsize=19,weight='bold')
    fig.text(.055,.815,'Left: changing rewards. Right: changing how much knowledge survives a restart. Both panels show model predictions.',color='#526675')
    teal,red,blue='#007d71','#c34c2d','#315b93'
    z=np.geomspace(1.0001,30,2000)
    p,g,v=selected(z)
    a.axvspan(1,1.5,color='#fbe2d8')
    a.axhline(0,color='#78858d',lw=.8)
    a.plot(z,g,color=blue,lw=2.5,label='Continuous lineage')
    a.plot(z,v,color=teal,lw=2.5,label='Population')
    a.scatter(z[v.argmax()],max(v),color=teal)
    a.annotate('Peak population gain',xy=(z[v.argmax()],max(v)),xytext=(7,.93),
               arrowprops={'arrowstyle':'->','color':teal},color=teal)
    a.set(xscale='log',xlim=(1,30),xlabel='Incentive ratio z (log scale)',ylabel='Gain per round')
    a.set_xticks([1,1.5,3,5,10,20,30],['1','1.5','3','5','10','20','30'])
    a.minorticks_off()
    a.text(1.25,.88,'Net\nloss',ha='center',color=red,fontsize=9)
    t=np.arange(3501)
    p,alpha=reset(.01)
    for omega,col,label in [(1,blue,'All gains shared'),(.4,teal,'40% shared'),(0,red,'Lineages only')]:
        b.plot(t,p*(omega*t+(1-omega)*alpha*(1-alpha**t)/(1-alpha)),
               color=col,lw=2.5,label=label)
    b.set(xlabel='Round',ylabel='Cumulative population gain',xlim=(0,3500),ylim=(0,3000))
    for ax in (a,b):
        ax.grid(axis='y',alpha=.25)
        ax.tick_params(length=0,pad=6,colors='#455965')
        ax.set_axisbelow(True)
        ax.legend(loc='lower right' if ax is a else 'upper left',frameon=False,fontsize=10)
    fig.savefig(Path(__file__).with_name('thresholds.png'),dpi=155)

if __name__=='__main__':
    check()
    if '--plot' in sys.argv:
        plot()
