"""CM.RH.Dyad.01 | TRYX RH 1D candidate, 2026-12-31. Python 3.10+, standard library only.
Outward fixed-point integer intervals. No network, external data or zeta calls.
"""
from fractions import Fraction as F
from math import factorial,prod
from functools import lru_cache
B=10**24
class R:
 def __init__(self,a,b=None):
  self.a=a; self.b=a if b is None else b
  if self.a>self.b: raise ArithmeticError()
 def __neg__(self):return R(-self.b,-self.a)
 def __add__(self,y):
  y=r(y);return R(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __sub__(self,y):return self+-r(y)
 def __mul__(self,y):
  if type(y)==int:return R(self.a*y,self.b*y) if y>=0 else -self*(-y)
  y=r(y);p=(self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b)
  return R(min(p)//B,-(-max(p)//B))
 __rmul__=__mul__
 def inv(self):
  if self.a<=0:raise ArithmeticError()
  return R(B*B//self.b,-(-B*B//self.a))
 def widen(self,q):
  h=r(q).b;return R(self.a-h,self.b+h)
def r(x):
 if isinstance(x,R):return x
 if type(x)==int:return R(B*x)
 if not isinstance(x,F):raise TypeError()
 return R(B*x.numerator//x.denominator,-(-B*x.numerator//x.denominator))
def logpart(q):
 t=(q-1)/(q+1)
 assert 0<=t<=F(1,3)
 return r(sum(2*t**k/k for k in range(1,55,2))).widen(2*t**55/(55*(1-t*t)))
def log(n):
 k=n.bit_length()-1
 return logpart(F(n,2**k))+k*logpart(F(2))
def mul(z,w):
 a,b=z;c,d=w
 return (a*c-b*d,a*d+b*c)
def add(z,w):return (z[0]+w[0],z[1]+w[1])
def scale(z,c):return (z[0]*c,z[1]*c)
one=(r(1),r(0))
def expc(z):
 # The exact argument divided by 64 has modulus <= 1 (only pure inputs).
 assert any(a.a==a.b==0 for a in z) and all(max(abs(a.a),abs(a.b))<=64*B for a in z)
 v=one
 for i in range(22,0,-1):v=add(one,scale(mul(z,v),r(F(1,64*i))))
 v=tuple(a.widen(F(3,factorial(23))) for a in v)
 for _ in range(6):v=mul(v,v)
 return v
N=12
L={n:log(n) for n in range(2,N+1)}
weights={}  # populated by the decoder before interval evaluation
# Bound for the derivative of the periodic Bernoulli remainder.
M=[16]*5+[17]*3
assert all((j+1)**2+225<=a*a for j,a in enumerate(M)) and L[N].b<5*B//2
E=r(F(prod(M),30*factorial(8)*7*N**7)*(F(8,14)+F(5,2)+F(1,7)))
coef=[r(b/(factorial(2*k)*N**(2*k-1))) for k,b in enumerate([F(1,6),F(-1,30),F(1,42),F(-1,30)],1)]
def boundary(x,y,A):
 h=x-1; v=(h*h+y*y).inv(); inv=(h*v,-y*v)
 d=add(scale(add(scale(inv,L[N]),mul(inv,inv)),-N),(-L[N]*r(F(1,2)),r(0)))
 P=one;D=(r(0),r(0))
 for j in range(7):
  z=(x+j,y)
  D,P=add(mul(D,z),P),mul(P,z)
  if j%2==0:d=add(d,scale(add(D,scale(P,-L[N])),coef[j//2]))
 return mul(A,d)[0]
@lru_cache(None)
def radial(x):
 return {n:expc((-l*r(x),r(0)))[0] for n,l in L.items()}
@lru_cache(None)
def phases(y):
 return {n:expc((r(0),-l*r(y))) for n,l in L.items()}
def box(a,b,c,d):
 assert len(weights)==N-2
 assert 0<=a<=b<=1 and 0<=c<=d<=15
 x=R(r(a).a,r(b).b);y=R(r(c).a,r(d).b)
 ph=phases((c+d)/2);lo=radial(b);hi=radial(a)
 z={}
 for n,l in L.items():
  radius=l*r((d-c)/2)
  z[n]=scale(tuple(t.widen(radius) for t in ph[n]),R(lo[n].a,hi[n].b))
 h=boundary(x,y,z[N])-sum(weights[n]*z[n][0] for n in weights)
 return h.widen(E),z
# New circuit. See CM_RH_Dyad_01.md for the precise theorem.
def feed(mask):
 out={n:r(0) for n in range(2,N)}
 for j in range(2,N):
  if mask & (1<<(j-2)):
   q=j
   while q<N:
    for n in range(q,N,q):out[n]=out[n]+L[j]
    q*=j
 return out

def separated(err,den=30):
 # Lower bound on the modulus of the endpoint difference error,
 # in squared grid units, on each entire closed parameter interval.
 todo=[(0,1)]
 count=0
 finest=1
 while todo:
  i,m=todo.pop()
  ph=phases(14+F(2*i+1,2*m))
  z=(r(0),r(0))
  for n,w in err.items():
   h=tuple(t.widen(L[n]*r(F(1,2*m))) for t in ph[n])
   z=add(z,scale(h,w))
  sq=sum(max(t.a,-t.b,0)**2 for t in z)
  if den*den*sq>B**2:
   count+=1
   finest=max(finest,m)
  elif m<8192:
   todo.extend([(2*i,2*m),(2*i+1,2*m)])
  else:raise ArithmeticError(('Unresolved candidate',i,m))
 return count,finest

def decode():
 # Target finite derivative uses ordinary log n, no list of primes.
 # Exact product equality avoids treating interval overlap as equality.
 hits=[]; count=0; finest=1
 for mask in range(1<<(N-2)):
  w=feed(mask)
  err={}
  for n in w:
   product=1
   for j in range(2,N):
    if mask & (1<<(j-2)):
     k=n
     while k%j==0:
      k//=j
      product*=j
   if product!=n:err[n]=(w[n]-L[n])*r(F(n-1,n))
  if not err:hits.append(mask)
  else:
   a,b=separated(err)
   count+=a;finest=max(finest,b)
 assert len(hits)==1
 selected=[j for j in range(2,N) if hits[0] & (1<<(j-2))]
 primes=[n for n in range(2,N) if all(n%k for k in range(2,n))]
 assert selected==primes and 120*E.b<B
 print('T1-T3 | exact survivor',selected,'| excluded 1023 | leaves',count,'| finest 1/',finest)
 print('Alternative complex endpoint contrasts differ by > 1/30 on every wire.')
 return hits[0], feed(hits[0])

def certify():
 stack=[(0,0,1)];leaves=0;depth=1;minimum=100*B;area=F(0)
 while stack:
  i,j,m=stack.pop()
  h,_=box(F(i,m),F(i+1,m),14+F(j,m),14+F(j+1,m))
  if h.a>2*B//5:
   minimum=min(minimum,h.a);leaves+=1;depth=max(depth,m);area+=F(1,m*m)
  else:
   if m>=256:raise ArithmeticError((i,j,m,h.a))
   stack.extend((2*i+k,2*j+l,2*m) for k in (0,1) for l in (0,1))
 assert area==1
 print('T4-T6 | slope leaves',leaves,'| finest 1/',depth,'| area',area)
 print('Lower bound rounded down in millionths',minimum*10**6//B)
 print('Single tail error ceiling in billionths',-(-E.b*10**9//B))
 print('T7-T8 | by reflection and mean value theorem any zero here has X=1/2.')
E0=r(F(prod(M),30*factorial(8)*7*N**7))
def signal(x,c,d):return value(x,x,c,d)[0]

def bounds(u):
 # Outward rounding to millionths.
 return (u.a*10**6//B,-(-u.b*10**6//B))

def collision():
 a,b=F(1,4),F(3,4)
 c,d=F(1231,100),F(1232,100)
 low=signal(b,c,c)-signal(a,c,c)
 high=signal(b,d,d)-signal(a,d,d)
 left,right=signal(a,c,d),signal(b,c,d)
 print("Outward enclosures in millionths")
 print("H(3/4)-H(1/4) at Y=12.31:",bounds(low))
 print("H(3/4)-H(1/4) at Y=12.32:",bounds(high))
 print("H(1/4) throughout bracket:",bounds(left))
 print("H(3/4) throughout bracket:",bounds(right))
 if not (low.b<0<high.a and left.a>0 and right.a>0):
  raise ArithmeticError("Inconclusive collision test")
 print("Continuity forces equal nonzero real readings at distinct reflected positions.")

def zero_test():
 # Integrate each candidate derivative with identical tail and constant.
 # At an actual zero the only remaining terms are coefficient differences.
 count=0;finest=1
 for mask in range(1024):
  if mask==winner:continue
  w=feed(mask)
  err={n:(w[n]-L[n])*L[n].inv()*radial(F(1,2))[n] for n in w}
  a,b=separated(err,100)
  count+=a;finest=max(finest,b)
 print('Zero test | 1023 excluded | residual > 1/100 | leaves',count,'| finest 1/',finest)

def value(a,b,c,d):
 _,z=box(a,b,c,d)
 x=R(r(a).a,r(b).b);y=R(r(c).a,r(d).b)
 h=x-1
 v=(h*h+y*y).inv()
 T=add(scale((h*v,-y*v),N),(r(F(1,2)),r(0)))
 P=one
 for j in range(7):
  P=mul(P,(x+j,y))
  if j%2==0:T=add(T,scale(P,coef[j//2]))
 full=mul(z[N],T)
 for n in range(2,N):full=add(full,z[n])
 return (full[0]+1).widen(E0),full[1].widen(E0)

def existence():
 # Verify four strict boundary signs by adaptive bisection.
 x0,x1=F(49,100),F(51,100)
 y0,y1=F(14125,1000),F(14145,1000)
 for side in range(4):
  stack=[(0,1)];count=0;margin=B
  while stack:
   i,m=stack.pop()
   a,b=(x0,x1) if side>=2 else (y0,y1)
   l=a+(b-a)*F(i,m);u=a+(b-a)*F(i+1,m)
   f=[x0,x1,y0,y1][side]
   h=value(l,u,f,f)[1] if side>=2 else value(f,f,l,u)[0]
   low=h.a if side%2 else -h.b
   if low>0:
    count+=1;margin=min(low,margin)
   elif m<4096:stack.extend([(2*i,2*m),(2*i+1,2*m)])
   else:raise ArithmeticError('Inconclusive boundary')
  print(['Left Re negative','Right Re positive','Bottom Im negative','Top Im positive'][side],count,'leaves | margin millionths',margin*10**6//B)
 print('Existence by opposite boundary signs. Unique in band by reflection and positive slope.')

if __name__=='__main__':
 if not __debug__:raise RuntimeError('Assertions must be enabled')
 winner,weights=decode()
 certify()
 existence()
 zero_test()
 print('T9 | out-of-band real-signal control')
 collision()
 print('BOUNDED PASS | universal matching OPEN | no publication action')
