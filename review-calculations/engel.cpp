#include <bits/stdc++.h>
using namespace std; // distinct (sum s, sum C(s,2)) over multisets of b elements of [0,a]
int main(int c,char**v){int N=atoi(v[1]);
 // T[b] for fixed a; layer over b by adding one element of [0,a]
 vector<vector<long long>> cnt(N+1,vector<long long>(N+1));
 #pragma omp parallel for schedule(dynamic)
 for(int a=N;a>=0;a--){int B=N-a; int W=B*a+1, Z=B*(a*(a-1)/2)+1; int w64=Z/64+2;
  vector<uint64_t> cur((size_t)W*w64),nx; cur[0]=1; cnt[a][0]=1;
  for(int b=1;b<=B;b++){ nx.assign((size_t)W*w64,0); int zc=((b-1)*(a*(a-1)/2))/64+1;
   for(int s=0;s<=a;s++){int t=s*(s-1)/2,q=t/64,r=t%64;
    for(int m=0;m<=(b-1)*a;m++){uint64_t*x=&cur[(size_t)m*w64],*y=&nx[(size_t)(m+s)*w64]+q;
     for(int i=0;i<zc;i++){ if(!x[i])continue; y[i]|=x[i]<<r; if(r)y[i+1]|=x[i]>>(64-r);} } }
   cur.swap(nx); long long k=0; for(auto z:cur)k+=__builtin_popcountll(z); cnt[a][b]=k; } }
 long long T=0; for(int n=0;n<=N;n++){for(int a=0;a<=n;a++)T+=cnt[a][n-a]; long long S=T-1; if(n&&n%10==0)printf("D %d %lld %.6e ratio-to-pred %.5f\n",n,S,S/pow(n,7),S/pow(n,7)*5040);} }
