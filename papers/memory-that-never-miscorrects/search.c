// search.c - finds, or proves there is none, a zero-miscorrection SEC-DED-DAEC code with r check bits and n bits in all.
// A code is a list of n columns of H (r bits each). It must satisfy:
//   (a) no one, two or three columns sum to zero (all single errors corrected, all double errors detected), and
//   (b) no four columns that include two neighbours sum to zero (adjacent pairs corrected, no double error miscorrected).
// mode 1: columns of any weight.  mode 0: odd-weight columns only (handled as points x of F_2^(r-1); the column is
//   x with one parity bit added that makes its weight odd, a linear change that keeps (a) and (b)).
// Symmetry: an invertible change of the r syndrome bits keeps (a) and (b), so we may take each column that is not
//   in the span of the earlier ones to be the next unit vector (mode 0: the same with affine spans, first point 0).
// Pruning: a vector is dead for good if it is used, if it equals an earlier column plus an adjacent sum, or (mode 1)
//   if it equals the sum of two earlier columns. A branch is cut when fewer live vectors remain than columns still
//   needed, or when a greedy cover of the live vectors by mutually exclusive groups shows the same.
// With no node limit the search is exhaustive (the random order of candidates does not change that).
// usage: search mode r n [cutoff=3] [nodelimit=0] [seed=1] [restarts=1] [lightnoise=0] [taed=0]
// taed=1 adds: no error of three neighbouring bits gives the syndrome of a correctable error.
#include <stdio.h>
#include <stdlib.h>
static int mode,r,D,N; static int x[300], A[300];
static int used[1<<13], adjs[1<<13], nonadj[1<<13], pairs[1<<13], F[1<<13], trips[1<<13];
static int TAED=0; // option: also detect every error of three neighbouring bits (never miscorrect it)
static int alive; // number of vectors v with !used && F==0 && (mode0 || pairs==0) && (mode1 => v!=0)
static inline int isalive(int v);
static int LIGHT=0, NOISE=4; static long long nodes=0; static long long nodelimit=0; static unsigned long long rs=88172645463325252ULL; static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; } static int bestm=0; static int bestx[300]; static int found=0; static int Vsz; static int cutoff=0;
// clique-cover bound: future columns must be pairwise compatible: u^w not an adjacent sum, and (mode 1) not a column.
static int bound_cover(int m){
    static int L[1<<13]; int nl=0;
    for(int v=0;v<Vsz;v++) if(isalive(v)) L[nl++]=v;
    // greedy: classes are sets whose pairwise differences are all 'forbidden differences' (adjs or columns)
    static int members[1<<13][8]; static int msz[1<<13]; int K=0;
    for(int a=0;a<nl;a++){ int v=L[a]; int placed=0;
        for(int k=0;k<K && !placed;k++){ if(msz[k]>=8) continue; int ok=1; for(int t=0;t<msz[k];t++){ int d=v^members[k][t]; if(!(adjs[d] || (mode==1 && used[d]))){ok=0;break;} } if(ok){ members[k][msz[k]++]=v; placed=1; } }
        if(!placed){ msz[K]=1; members[K][0]=v; K++; }
    }
    return K;
}
static inline int isalive(int v){ return !used[v] && F[v]==0 && (mode==0 || (pairs[v]==0 && v!=0)); }
#define CH(stmt,v) do{ int _w=isalive(v); stmt; alive += isalive(v)-_w; }while(0)
static void add(int m,int c,int s){ // add (s=1) or remove (s=-1) column c at position m (0-based), m>=1
    int p=x[m-1]; int a=c^p;
    if(s==1){ x[m]=c; A[m-1]=a; }
    CH(used[c]+=s, c);
    adjs[a]+=s; CH(pairs[a]+=s, a);
    for(int j=0;j<m-1;j++){ int v=c^x[j]; nonadj[v]+=s; CH(pairs[v]+=s, v); }
    for(int j=0;j<=m;j++){ int v=x[j]^a; CH(F[v]+=s, v); }
    for(int i=0;i<m-1;i++){ int v=c^A[i]; CH(F[v]+=s, v); }
    if(m>=2) trips[x[m-2]^p^c]+=s;
}
static int dfs(int m,int dim){
    nodes++;
    if(m>bestm){bestm=m; for(int i=0;i<m;i++) bestx[i]=x[i];}
    if(m==N){found=1;return 1;}
    if(nodelimit && nodes>nodelimit) return 0;
    if(alive < N-m) return 0;
    if(N-m>=cutoff && bound_cover(m) < N-m) return 0;
    int p=x[m-1];
    int lim=1<<dim;
    for(int pass=0;pass<2;pass++){
        int lo,hi; if(pass==0){lo=0;hi=lim;} else { if(dim>=D) break; lo=1<<dim; hi=lo+1; }
        static int lst[300][1<<13]; int cntc=0; for(int c=lo;c<hi;c++) if(isalive(c)) lst[m][cntc++]=c;
        for(int q=cntc-1;q>0;q--){ int z=rnd()%(q+1); int t=lst[m][q]; lst[m][q]=lst[m][z]; lst[m][z]=t; }
        if(LIGHT){ // stable sort by weight plus small random noise
            static int key[1<<13]; for(int q=0;q<cntc;q++) key[q]=__builtin_popcount(lst[m][q])*4 + (int)(rnd()%NOISE);
            for(int a=1;a<cntc;a++){ int v=lst[m][a],kv=key[a],b=a-1; while(b>=0&&key[b]>kv){lst[m][b+1]=lst[m][b];key[b+1]=key[b];b--;} lst[m][b+1]=v; key[b+1]=kv; } }
        for(int qq=0;qq<cntc;qq++){ int c=lst[m][qq];
            if(!isalive(c)) continue;
            if(nonadj[c^p]) continue;
            if(mode==1 && used[c^p]) continue;
            if(TAED && ((m>=2 && adjs[x[m-2]^p^c]) || trips[c^p])) continue;
            add(m,c,1);
            int res=dfs(m+1, pass?dim+1:dim);
            add(m,c,-1);
            if(res) return 1;
        }
    }
    return 0;
}
int main(int argc,char**argv){
    mode=atoi(argv[1]); r=atoi(argv[2]); N=atoi(argv[3]); D= mode==0? r-1 : r;
    int V=1<<D; Vsz=V; cutoff = argc>4? atoi(argv[4]) : 3; alive=0; for(int v=0;v<V;v++) alive+=isalive(v);
    int c0 = mode==0? 0 : 1;
    x[0]=c0; CH(used[c0]=1, c0);
    if(argc>8 && atoi(argv[8])>0){LIGHT=1; NOISE=atoi(argv[8]);}
    if(argc>9) TAED=atoi(argv[9]);
    nodelimit = argc>5? atoll(argv[5]) : 0; rs ^= (argc>6? atoll(argv[6]):1)*2654435761ULL;
    for(int rep=0; rep< (argc>7? atoi(argv[7]):1) && !found; rep++){ nodes=0; dfs(1, mode==0?0:1); }
    if(!found){ printf("best prefix %d\n", bestm); }
    printf("mode=%d r=%d n=%d %s nodes=%lld\n",mode,r,N,found?"FOUND":"NONE",nodes);
    if(found){ for(int i=0;i<N;i++){ int c=x[i]; if(mode==0) c=(c<<1)|(1^(__builtin_popcount(c)&1)); printf("%x ",c);} printf("\n"); }
}
