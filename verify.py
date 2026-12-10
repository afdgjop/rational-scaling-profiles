import math
import numpy as np
from scipy.integrate import quad
import sympy as sp

pi = math.pi

def average(q, v):
    r = v % (1/q)
    return math.cos(pi*(r-1/(2*q)))/(q*math.sin(pi/(2*q)))

def profile(q, u):
    if u == 0:
        return 0.0
    points = [j/(q*abs(u)) for j in range(1, math.ceil(q*abs(u))) if j/(q*abs(u)) < 1]
    def integrand(t):
        if t == 0:
            return pi*abs(u)/q
        return (average(q, u*t)-average(q, 0))/t
    return quad(integrand, 0, 1, points=points, epsabs=1e-11, limit=max(100,2*len(points)+10))[0]

def delta(p,q,n,u):
    k=np.arange(1,n+1,dtype=np.int64)
    x=((k*p)%q)/q
    return float(np.sum((np.abs(np.sin(pi*(x+k*u/n)))-np.abs(np.sin(pi*x)))/k))

x=sp.symbols('x', real=True)
m=sp.symbols('m', integer=True, positive=True)
assert sp.simplify(2*sp.integrate(sp.sin(sp.pi*x)*sp.cos(2*sp.pi*m*x),(x,0,1))+4/(sp.pi*(4*m*m-1)))==0
assert sp.simplify(1/(4*m*m-1)-(1/(2*m-1)-1/(2*m+1))/2)==0
print('Symbolic identities: PASS')
for q in range(1,41):
    for v in np.linspace(-2,2,99):
        a=np.mean(np.abs(np.sin(pi*(np.arange(q)/q+v))))
        assert abs(a-average(q,v)) < 1e-12
print('Closed-form average: 3960 checks PASS')
count=0
max_ratio=0
for p,q in [(0,1),(1,2),(2,5),(5,13),(7,18),(-3,7),(11,19)]:
    assert math.gcd(p,q)==1
    for u in [-4.2,-0.7,0,0.015,0.7,2.3]:
        expected=profile(q,u)
        for n in [3,10,100,1000,10000,100000]:
            error=abs(delta(p,q,n,u)-expected)
            h=math.fsum(1/b for b in range(1,n//q+1))
            bound=pi*abs(u)*q/n*(4*h+2)
            assert error<=bound+1e-10, (p,q,n,u,error,bound)
            if bound: max_ratio=max(max_ratio,error/bound)
            count+=1
print(f'Scaling bound: {count} checks PASS; maximum error/bound = {max_ratio:.8f}')
