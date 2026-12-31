"""Brute force straight from the definition, for tiny cases: tries every sequence of columns.
usage: brute.py r mode   (mode 1: any weight, mode 0: odd weight). Prints the longest valid length."""
import sys, itertools
def valid_ext(cols, c, mode):
    if c in cols: return False
    allc=cols+[c]; n=len(allc)
    # check all conditions involving the new last position directly (definition-level check)
    if mode==1:
        for i,j in itertools.combinations(range(n-1),2):
            if allc[i]^allc[j]==c: return False
    for S in itertools.combinations(range(n),4):
        if n-1 not in S: continue
        if not any(S[k+1]==S[k]+1 for k in range(3)): continue
        if allc[S[0]]^allc[S[1]]^allc[S[2]]^allc[S[3]]==0: return False
    return True
def best(r,mode):
    V=[v for v in range(1,1<<r) if (bin(v).count('1')%2==1 or mode==1)]
    bestn=[0]
    def rec(cols):
        bestn[0]=max(bestn[0],len(cols))
        for c in V:
            if valid_ext(cols,c,mode): rec(cols+[c])
    rec([])
    return bestn[0]
if __name__ == '__main__':
    print(best(int(sys.argv[1]), int(sys.argv[2])))
