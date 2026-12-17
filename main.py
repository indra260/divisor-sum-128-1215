import os
from math import gcd,isqrt
_s=bytearray(b"\x01")*501
_s[0:2]=b"\x00\x00"
for i in range(2,23):
 if _s[i]:_s[i*i::i]=b"\x00"*len(_s[i*i::i])
P=[i for i,v in enumerate(_s) if v]
B=(2,325,9375,28178,450775,9780504,1795265022)
def prime(n):
 for p in P:
  if p*p>n:return True
  if n%p==0:return n==p
 d,s=n-1,0
 while not d&1:d//=2;s+=1
 for a in B:
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 c=1
 while True:
  y,r,q,g=2,1,1,1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g,k=gcd(q,n),k+128
   r+=r
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(abs(x-ys),n)
  if g<n:return g
  c+=1
def factor(n,f):
 if n<2:return
 r=isqrt(n)
 if r*r==n:factor(r,f);factor(r,f)
 elif prime(n):f[n]=f.get(n,0)+1
 else:
  d=rho(n);factor(d,f);factor(n//d,f)
def sigma(n):
 f={}
 for p in P:
  if p*p>n or n<2:break
  while n%p==0:f[p]=f.get(p,0)+1;n//=p
 if n>1:factor(n,f)
 t=1
 for p,e in f.items():t*=(p**(e+1)-1)//(p-1)
 return t
try:names=[f for f in os.listdir("/input") if f.endswith(".in")]
except OSError:names=[]
data=open("/input/"+names[0],"rb").read() if names else os.read(0,1<<20)
nums=list(map(int,data.split()))
text="".join(str(sigma(x))+"\n" for x in nums[1:1+nums[0]]) if nums else ""
if names:open("/output/"+names[0][:-3]+".out","w").write(text)
else:os.write(1,text.encode())
