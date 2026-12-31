// Exhaustive search for zero-miscorrection SEC-DED-DAEC parity-check matrices.
// mode 0 ("odd"): columns are odd-weight vectors of F_2^r, represented as points x in F_2^{d}, d=r-1
//   (column = (1,x)). Conditions: distinct; no 4 distinct positions that contain two consecutive positions
//   have columns summing to zero.
// mode 1 ("any"): columns are nonzero vectors of F_2^r, d=r. Conditions: distinct; no 3 columns sum to zero;
//   no 4 distinct positions containing two consecutive positions sum to zero.
// Symmetry: mode 0 uses AGL(d,2): first point 0, new point either in span of previous points or the next unit vector.
//           mode 1 uses GL(r,2): new column either in span of previous columns or the next unit vector.
// Usage: exact mode r n  -> decides whether length n exists; prints a witness or "NONE", and node count.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int mode, r, d, N;
static int cols[300];
static int used[1<<14], adjs[1<<14], nonadj[1<<14], pairs[1<<14];
static long long nodes=0;
static int found=0;
static int D;
static int dfs(int m, int dim){
    nodes++;
    if(m==N){found=1;return 1;}
    int prev=cols[m-1];
    int lim = 1<<dim; // span of first dim unit vectors = all v < 2^dim
    // candidates: all vectors in span (v< 2^dim), plus next unit vector 1<<dim (if dim<D)
    for(int pass=0;pass<2;pass++){
        int lo, hi;
        if(pass==0){lo=0;hi=lim;} else { if(dim>=D) break; lo=1<<dim; hi=lo+1; }
        for(int c=lo;c<hi;c++){
            if(mode==1 && c==0) continue;
            if(used[c]) continue;
            int a=c^prev;
            if(adjs[a]||nonadj[a]) continue;
            if(mode==1 && (pairs[c] || used[a])) continue; // c != x^y ; a != column (covered by pairs? a==col z means c^prev^z=0, i.e. c==prev^z pair) 
            int ok=1;
            for(int j=0;j<m-1;j++){ int s=c^cols[j]; if(adjs[s]){ok=0;break;} }
            if(!ok) continue;
            // check a against new nonadjacent sums: a==c^x means x==prev, impossible.
            // commit
            used[c]=1; adjs[a]=1; pairs[a]++;
            for(int j=0;j<m-1;j++){ int s=c^cols[j]; nonadj[s]++; pairs[s]++; }
            cols[m]=c;
            int r2=dfs(m+1, pass==1?dim+1:dim);
            used[c]=0; adjs[a]=0; pairs[a]--;
            for(int j=0;j<m-1;j++){ int s=c^cols[j]; nonadj[s]--; pairs[s]--; }
            if(r2) return 1;
        }
    }
    return 0;
}
int main(int argc,char**argv){
    mode=atoi(argv[1]); r=atoi(argv[2]); N=atoi(argv[3]);
    D = mode==0? r-1 : r;
    if(mode==0){ cols[0]=0; used[0]=1; dfs(1,0);} 
    else { cols[0]=1; used[1]=1; dfs(1,1);} 
    printf("mode=%d r=%d n=%d %s nodes=%lld\n",mode,r,N,found?"FOUND":"NONE",nodes);
    if(found){ for(int i=0;i<N;i++){ int c=cols[i]; if(mode==0) c = (c<<1)|(1^(__builtin_popcount(c)&1)); printf("%x ",c);} printf("\n"); }
    return 0;
}
