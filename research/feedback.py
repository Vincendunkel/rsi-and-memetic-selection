"""Independent numerical checks for memory and feedback. Requires NumPy."""
import numpy as np

def rho(m):
    return max(abs(np.linalg.eigvals(m)))

rng=np.random.default_rng(20270101)
for i in range(300):
    n=4
    I=np.eye(n)
    P=rng.uniform(.1,1,(n,n))
    P/=P.sum(1)[:,None]
    C=np.ones_like(P)
    C[0,1]=.6
    R=P*C
    assert rho(R)<1
    N=np.linalg.inv(I-R)
    b,v,a,u=rng.uniform(.2,1,(4,n))
    v/=v.sum()
    k=.8/(a@N@u)
    L=R+k*np.outer(u,a)
    exact=N@b+k*(N@u)*(a@N@b)/(1-k*(a@N@u))
    np.testing.assert_allclose(exact,np.linalg.solve(I-L,b))
    E=np.zeros_like(R)
    E[0,1]=P[0,1]
    h=1e-6
    diff=(np.linalg.inv(I-R-h*E)-np.linalg.inv(I-R+h*E))/(2*h)
    np.testing.assert_allclose(v@diff@b,(v@N)[0]*P[0,1]*(N@b)[1],rtol=1e-6)
    np.testing.assert_allclose(a@diff@u,(a@N)[0]*P[0,1]*(N@u)[1],rtol=1e-6)
    U,V=rng.uniform(.2,1,(2,n,3))
    critical=1/rho(V.T@N@U)
    for multiplier in (.8,1.,1.2):
        val=rho(R+critical*multiplier*U@V.T)
        if multiplier==1:
            np.testing.assert_allclose(val,1)
        else:
            assert (val>1)==(multiplier>1)
    # Compare the small-loss prediction with a direct solve.
    pi=np.linalg.matrix_power(P,200)[0]
    D=P-R
    eps=1e-5
    steady=np.linalg.solve(I-P+eps*D,b)
    np.testing.assert_allclose(eps*steady,(pi@b)/(pi@D.sum(1)),rtol=5e-5)

for initial in (.01,2.,20.):
    x=initial
    for _ in range(1000):
        x=.8*x+.3*x/(1+x/10)
    np.testing.assert_allclose(x,5.)
print('300 memory networks, feedback thresholds, sensitivities and saturation passed.')
