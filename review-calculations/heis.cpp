#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef unsigned long long u64;
// (a,b,c,q): (a,b,c)(a',b',c')=(a+a',b+b',c+c'+a b'); phi: x->y, y->x^-1y^-1
struct G{int a,b,c,q;};
static G H(G g,G h){return {g.a+h.a,g.b+h.b,g.c+h.c+g.a*h.b,0};}
static G pw(G g,int n){ if(n<0){ G i={-g.a,-g.b,-g.c+g.a*g.b,0}; return pw(i,-n);} G r={0,0,0,0}; while(n--) r=H(r,g); return r;}
static G phi(G g){ // g = x^a y^b z^(c-ab)
  G r=H(pw({0,1,0,0},g.a),pw(H({-1,0,0,0},{0,-1,0,0}),g.b)); 
  r.c+= g.c-g.a*g.b; return r;}
static G mul(G g,G h){G k=h;for(int i=0;i<g.q;i++)k=phi(k);G r=H(g,k);r.q=(g.q+h.q)%3;return r;}
u64 key(G g){return ((u64)(g.a+512)<<42)|((u64)(g.b+512)<<32)|((u64)(g.c+(1<<28))<<2)|g.q;}
G un(u64 k){return {(int)((k>>42)&1023)-512,(int)((k>>32)&1023)-512,(int)((k>>2)&((1<<30)-1))-(1<<28),(int)(k&3)};}
int main(int c,char**v){ string w=v[1];int N=atoi(v[2]); vector<G> A;
 if(w=="A")A={{1,0,0,0},{0,1,0,0},H(H({-1,0,0,0},{0,-1,0,0}),{0,0,7,0})};
 if(w=="B")A={{1,0,0,0},{0,0,0,1}};
 if(w=="C")A={{1,0,0,1},{0,1,0,1}};
 // sanity: automorphism, order 3, associativity
 mt19937 r(1);auto R=[&]{return G{(int)(r()%9)-4,(int)(r()%9)-4,(int)(r()%9)-4,(int)(r()%3)};};
 for(int i=0;i<2000;i++){G a=R(),b=R(),d=R(); if(key(mul(mul(a,b),d))!=key(mul(a,mul(b,d))))return puts("NOT ASSOC"),1;}
 // S_n sorted-vector BFS: new layer = L*A minus seen (seen kept sorted)
 vector<u64> seen,L; for(auto g:A)L.push_back(key(g)); sort(L.begin(),L.end()); seen=L;
 for(int n=1;n<=N;n++){ if(n>1){vector<u64> M;M.reserve(L.size()*A.size()); for(u64 k:L){G g=un(k);for(auto a:A)M.push_back(key(mul(g,a)));}
   sort(M.begin(),M.end());M.erase(unique(M.begin(),M.end()),M.end()); vector<u64> K; set_difference(M.begin(),M.end(),seen.begin(),seen.end(),back_inserter(K));
   vector<u64> T(seen.size()+K.size()); merge(seen.begin(),seen.end(),K.begin(),K.end(),T.begin()); seen.swap(T);L.swap(K);}
  if(n%12==0)printf("%s %d %zu %.6f\n",w.c_str(),n,seen.size(),seen.size()/pow((double)n,4)),fflush(stdout);} }
