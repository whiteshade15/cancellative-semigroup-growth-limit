from fractions import Fraction as F
s={int(l.split()[1]):int(l.split()[2]) for l in open('B1.txt')}
N=max(s); print("max n",N)
for step in(1,2,3,6,12):
    # 4th difference /(24 step^4) = leading coeff if quasi-polynomial
    out=[]
    for n in range(N,max(N-6,4*step),-1):
        d=sum((-1)**i*[1,4,6,4,1][i]*s[n-i*step] for i in range(5)); out.append(round(d/(24*step**4)*6/5,5))
    print("step",step,"lead/pred",out)
