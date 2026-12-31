# free group in Magnus algebra truncated; dict word->coef
def mul(a,b,D):
    r={}
    for u,x in a.items():
        for v,y in b.items():
            if len(u)+len(v)<=D:
                w=u+v; r[w]=r.get(w,0)+x*y
    return {k:v for k,v in r.items() if v}
def gen(i): return {():1,(i,):1}
def inv(a,D):
    n={k:-v for k,v in a.items() if k!=()}; r={():1}; p={():1}
    for _ in range(D):
        p=mul(p,n,D)
        for k,v in p.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def word(w,D):
    r={():1}
    for i in w: r=mul(r,gen(i),D)
    return r
def comm(a,b,D): return mul(mul(inv(a,D),inv(b,D),D),mul(a,b,D),D)
for start in ("P2=xy","from j=1"):
    P,Q,j=((1,2),(2,1),2) if start=="P2=xy" else ((1,),(),1)
    while j<=5:
        D=j
        L=mul(inv(word(Q,D),D),word(P,D),D)
        c=gen(1)
        for i in range(2,j+1): c=comm(c,gen(i),D)
        # equal mod F_{j+1} iff c^-1 L has no terms of degree 1..j
        print(start,j,len(P),len(Q), mul(inv(c,D),L,D)=={():1})
        b=(j+1,)
        P,Q=P+b+Q+Q+P,Q+b+P+P+Q; j+=1
