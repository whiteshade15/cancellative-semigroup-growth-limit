import numpy as np
R=np.array([(2,1),(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1)],float)/3
det=lambda a,b:a[0]*b[1]-a[1]*b[0]
def vol(M):
    h=2/M; g=-1+h*(np.arange(M)+.5); X,Y=np.meshgrid(g,g)
    f=np.full(X.shape,-1.)
    for i in range(6):
        for m in range(0,6):
            mids=[R[(i+1+k)%6] for k in range(m)]; e=R[(i+m+1)%6]; S=sum(mids) if m else np.zeros(2)
            A=np.array([[R[i][0],e[0],S[0]],[R[i][1],e[1],S[1]],[1,1,m]])
            if m==0 or abs(np.linalg.det(A))<1e-9: continue
            I=np.linalg.inv(A); al,be,s=[I[k,0]*X+I[k,1]*Y+I[k,2] for k in range(3)]
            ok=(al>=-1e-12)&(be>=-1e-12)&(al<=s+1e-12)&(be<=s+1e-12)
            dirs=[(R[i],al)]+[(v,s) for v in mids]+[(e,be)]
            ar=0
            for p in range(len(dirs)):
                for q in range(p+1,len(dirs)): ar=ar+.5*det(dirs[p][0],dirs[q][0])*dirs[p][1]*dirs[q][1]
            f=np.where(ok&(ar>f),ar,f)
    ins=f>=0
    return 2*(f*ins).sum()*h*h, ins.sum()*h*h
for M in(500,1000,2000): print(M,vol(M))
