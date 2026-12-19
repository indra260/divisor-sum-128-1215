# Sigma of 62-bit integers.
from glob import glob
from math import gcd,isqrt,prod
from os import getenv as E

def prime(n):
    d=n-1
    r=(d&-d).bit_length()-1
    d>>=r
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x not in(1,n-1):
            for _ in range(r-1):
                x=x*x%n
                if x==n-1:
                    break
            else:
                return 0
    return 1

def rho(n):
    c=1
    while True:
        x=y=2
        r=g=1
        while g<2:
            y=x
            k=0
            while k<r and g<2:
                q=1
                for _ in range(min(128,r-k)):
                    x=(x*x+c)%n
                    q=q*(x-y)%n
                g=gcd(q,n)
                k+=128
            r*=2
        if g<n:
            return g
        c+=1

def factor(n,c):
    if n>1:
        if prime(n):
            c[n]=c.get(n,0)+1
        else:
            r=isqrt(n)
            d=r if r*r==n else rho(n)
            factor(d,c)
            factor(n//d,c)

def sigma(x):
    c={}
    for d in range(2,100):
        while x%d==0:
            c[d]=c.get(d,0)+1
            x//=d
    factor(x,c)
    return prod((p**(e+1)-1)//(p-1)for p,e in c.items())

i=glob(E("MAKEFUN_INPUT_DIR","/input")+"/*.in")
a=(open(i[0]).read()if i else open(0).read()).split()
o="\n".join(str(sigma(int(x)))for x in a[1:])+"\n"
if i:
    open(E("MAKEFUN_OUTPUT_DIR","/output")+"/"+i[0].split("/")[-1][:-2]+"out","w").write(o)
else:
    print(o,end="")
