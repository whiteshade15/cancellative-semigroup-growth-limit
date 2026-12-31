"""Exact counts against the limit predicted by the theorem (evidence only). python3 check.py"""
def run(gens,mul,N,d,lim,name):
    seen=set(gens);fr=set(gens);out=[]
    for n in range(1,N+1):
        if n>1:
            fr={mul(g,a) for g in fr for a in gens}-seen; seen|=fr
        if n in(N//4,N//2,N):out.append((n,len(seen)/n**d))
    print(name,"predicted",lim,out)
H=lambda g,h:(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
# Heisenberg, {x,y}: B={a,b>=0,a+b<=1,0<=z<=ab}, vol 1/24
run([(1,0,0),(0,1,0)],H,40,4,1/24,"Heis x,y")
# Z^2 x| Z/2 (swap), {x, xt}: 2 * area of triangle(0,(1,0),(0,1)) = 1
def W(g,h):
    a,b=(h[0],h[1]) if g[2]==0 else (h[1],h[0])
    return (g[0]+a,g[1]+b,(g[2]+h[2])%2)
run([(1,0,0),(1,0,1)],W,200,2,1.0,"Z2 swap x,xt")
# (limit first miscomputed by hand as 0.75, corrected after the count; not a blind prediction)
# same group, {xt, x^2 t}: cycles have length 2 : (1,1)/2,(2,2)/2,(1,2)/2,(2,1)/2 ; hull with 0: vertices 0,(1,1/2),(1,1),(1/2,1), area 1/2 -> 2*area = 1
run([(1,0,1),(2,0,1)],W,200,2,1.0,"Z2 swap xt,x^2t")
# Heis x| Z/2, t: (a,b,z)->(b,a,ab-z)  (swap automorphism), {x, xt} : cycles x@1=(1,0), x@t=(0,1), so 2*1/24
def HT(g,h):
    a,b,z=h[:3]
    if g[3]: a,b,z=b,a,a*b-z
    r=H(g,(a,b,z)); return r+((g[3]+h[3])%2,)
run([(1,0,0,0),(1,0,0,1)],HT,40,4,1/12,"Heis swap x,xt")
