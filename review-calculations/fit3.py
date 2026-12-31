import numpy as np
s={int(l.split()[1]):int(l.split()[2]) for l in open('B1.txt')}
for lo in(24,40,60,80):
  for deg in(3,4,5):
    n=np.array([k for k in s if k>=lo],float); y=np.array([s[int(k)] for k in n])/n**4
    x=lo/n; c,*_=np.linalg.lstsq(np.vander(x,deg+1,increasing=True),y,rcond=None)
    print(lo,deg,"lead/pred %.4f"%(c[0]*6/5), "c1/c0 %.2f"%(c[1]*lo/c[0]))
