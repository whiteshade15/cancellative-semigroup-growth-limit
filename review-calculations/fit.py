import numpy as np
P={'A':(4,5/18),'B':(4,5/6),'C':(4,103/1080),'D':(7,1/5040)}
for k,(d,p) in P.items():
    r=[(int(l.split()[1]),int(l.split()[2])) for l in open(k+'.txt')]
    for deg in(2,3,4):
        q=r[-(deg+1):]
        n=np.array([a for a,_ in q],float); y=np.array([c/a**d for a,c in q])
        c=np.linalg.solve(np.vander(1/n,deg+1,increasing=True),y)
        print(k,"order",deg,"extrap/pred %.5f"%(c[0]/p), "last raw/pred %.4f"%(y[-1]/p))
