"""Run python verify.py. Add --plot for the figure (DejaVu Sans)."""
import math
import sys
from pathlib import Path
import numpy as np

def close(a, b, tol=1e-8):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)

def rho(M):
    return max(abs(np.linalg.eigvals(M)))

def matrix(r, q=.8, u=.2):
    return np.array([[r*q, u], [r*(1-q), 1-u]])

def lineage(r):
    M = matrix(r)
    root = rho(M)
    v = .2 / (root - .8*r + .2)
    weight = .5*(1+(.8*r-.8)/np.hypot(.8*r-.8, .4*np.sqrt(r)))
    return v, weight, 1-2*weight

def stage(k, m, a, d):
    return np.array([[k*(1-a), m*d], [k*a, m*(1-d)]])

def finite(N, T):
    prob = [1.8*i/(N+i) for i in range(1, N+1)]
    Q = np.array([[math.comb(N,j)*p**j*(1-p)**(N-j)
                   for j in range(1,N+1)] for p in prob])
    return (np.linalg.matrix_power(Q,T) @ np.ones(N))[0]

def check():
    for q in [.5,.6,.9]:
        p = .2
        for t in range(1,51):
            p = 2*q*p/(1+p)
            close(p,1/(5*(2*q)**(-t)+sum((2*q)**(-j) for j in range(1,t+1))))
            if t in (1,10,50):
                print(f'q={q}, t={t}, p={p:.7f}')
    lo,hi = (1+np.array([-1,1])*np.sqrt(1-4*.1/.9))/1.8
    print('two contacts',lo,hi)
    for p,target in [(.1,0),(.2,hi)]:
        for _ in range(500):
            x=.9*p
            p=x+x*x*(1-x)
        close(p,target)
    print('N=10, one founder, survival at generations 10,100,1000:',
          *(finite(10,t) for t in [10,100,1000]))
    rows=np.array([[10*(.2+(q-.2)*r/(1+r)) for r in (1,3)] for q in (.2,.8)])
    close(rows,[[2,2],[5,6.5]])
    close(np.diff(np.diff(rows,axis=0),axis=1),[[1.5]])
    for r in [.5,1,2]:
        v,w,g=lineage(r)
        print(f'r={r}, share={v:.7f}, ancestry={w:.7f}, speed={g:.7f}')
        M=matrix(r)
        x=np.array([.5,.5])
        y=np.zeros(2)
        B=M@np.diag([-1.,1.])
        for t in range(500):
            nx=M@x
            ny=M@y+B@x
            x,y=nx/nx.sum(),ny/nx.sum()
            if t==498:
                prev=y.sum()
        close(v,x[0])
        close(g,y.sum()-prev)
        def pressure(z):
            return np.log(rho(M@np.diag(np.exp([-z,z]))))
        h=1.e-5
        close(g,(pressure(h)-pressure(-h))/(2*h))
    rng=np.random.default_rng(42)
    for _ in range(1000):
        k,a,d=rng.uniform(.05,.95,3)
        m=rng.uniform(1,3)
        L=stage(k,m,a,d)
        lam=rho(L)
        P=k*a/(1-k*(1-a))
        assert (lam>1)==(m*(1-d+d*P)>1)
        slope=rng.uniform(0.,4.)
        def growth(t):
            return rho(stage(k,m+t*slope,a,d+t))
        close((growth(h)-growth(-h))/(2*h),
              (slope*((1-d)*(lam-k)+k*a)-m*(lam-k))/(2*lam-L.trace()))
        K=k**3*.9
        phi=rng.uniform(0,1)
        b=rng.uniform(0,20)
        assert (K*(1+b)/(1+phi*b)>1)==((K-phi)*b>1-K)
    print('All numerical checks passed.')

def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                         'axes.spines.top':False,'axes.spines.right':False,
                         'axes.spines.left':False,'axes.edgecolor':'#b5c2c5',
                         'axes.unicode_minus':False,'text.color':'#163349'})
    fig,axes=plt.subplots(2,2,figsize=(12,8.6))
    fig.subplots_adjust(left=.085,right=.97,top=.81,bottom=.115,hspace=.6,wspace=.24)
    fig.text(.06,.933,'A method can spread while research ability falls',fontsize=19,weight='bold')
    fig.text(.06,.89,'Four independent models with illustrative parameters',color='#526675')
    teal,red,blue='#007d71','#c34c2d','#315b93'
    axes=axes.ravel()
    for ax,title in zip(axes,['A    Different retention rates','B    A threshold for adoption','C    Funding and lineage gains','D    Spillovers raise the entry threshold']):
        ax.set_title(title,loc='left',pad=12,weight='bold')
        ax.grid(axis='y',alpha=.25)
        ax.tick_params(length=0,pad=6,colors='#455965')
        ax.set_axisbelow(True)
    a,b,c,d=axes
    for q,col in zip([.5,.6,.9],[red,blue,teal]):
        p=[.2]
        for _ in range(30):
            p.append(2*q*p[-1]/(1+p[-1]))
        a.plot(p,lw=2.6,color=col,label=f'q = {q}')
    a.set(xlabel='Round',ylabel='Share using the method',ylim=(0,1))
    for start,col in [(.1,red),(.2,teal)]:
        p=[start]
        for _ in range(85):
            x=.9*p[-1]
            p.append(x+x*x*(1-x))
        b.plot(p,lw=2.6,color=col,label=f'Initial share: {start:.0%}')
    b.axhline((1-np.sqrt(1-4/9))/1.8,color=blue,ls='--',label='Threshold: 14.15%')
    b.set(xlabel='Round',ylabel='Share using the method',ylim=(0,1.05))
    r=np.linspace(.35,2.5,250)
    v,w,g=np.array([lineage(i) for i in r]).T
    for y,col,name in [(v,teal,'Current share'),(w,blue,'Ancestral weight'),(g,red,'Gain per round')]:
        c.plot(r,y,lw=2.5,color=col,label=name)
    c.axhline(0,color='#999999',lw=.8)
    c.set(xlabel='Relative opportunities r',ylabel='Share or gain (model units)')
    for ax in (a,b,c):
        ax.legend(loc='best',frameon=False,fontsize=9)
    K=.9**4
    phi=np.linspace(0,K-.001,500)
    d.plot(phi,(1-K)/(K-phi),color=blue,lw=2.5)
    d.axvspan(K,1,color='#f9e4da')
    d.text(.825,4.8,'No finite gain\nsuffices',ha='center',color=red)
    d.scatter([0,.5],[(1-K)/K,(1-K)/(K-.5)],color=blue)
    d.set(xlabel='Fraction of benefits reaching other teams',ylabel='Required gain B (1 = 100%)',xlim=(0,1),ylim=(0,10))
    fig.text(.06,.027,'A   r = 2          B   q = 0.9          C   Gains of -1 and +1 per round          D   Three development rounds before payoff',fontsize=10)
    fig.savefig(Path(__file__).with_name('dynamics.png'),dpi=155)

if __name__=='__main__':
    check()
    if '--plot' in sys.argv:
        plot()
