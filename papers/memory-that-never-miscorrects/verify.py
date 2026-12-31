"""Independent, definition-level check of a zero-miscorrection SEC-DED-DAEC code.
Input: columns of H as hex integers (bit j of the integer = row j). Checks, by direct enumeration:
 1. H has full rank r (so the code has exactly n-r data bits).
 2. Every single-bit error and every adjacent double-bit error gives a distinct, nonzero syndrome (all are corrected).
 3. Every non-adjacent double-bit error gives a nonzero syndrome that matches no correctable syndrome (detected, never miscorrected).
Then it builds a systematic encoder, flips bits in random codewords and runs a decoder to confirm the behavior end to end."""
import sys, random, itertools
def rank(cols, r):
    rows=[0]*r
    basis=[]
    for c in cols:
        for b in basis:
            c=min(c, c^b)
        if c: basis.append(c)
    return len(basis)
def check(cols, r):
    n=len(cols)
    assert all(0<c<(1<<r) for c in cols)
    rk=rank(cols,r)
    corr={}
    for i in range(n):
        s=cols[i]; corr.setdefault(s,[]).append((i,))
    for i in range(n-1):
        s=cols[i]^cols[i+1]; corr.setdefault(s,[]).append((i,i+1))
    clash=[ (s,v) for s,v in corr.items() if len(v)>1 or s==0]
    bad=[]
    for i,j in itertools.combinations(range(n),2):
        if j==i+1: continue
        s=cols[i]^cols[j]
        if s==0 or s in corr: bad.append((i,j))
    return rk, clash, bad
def gf2_solve_systematic(cols, r):
    """Pick r independent positions as check bits; return (check_positions, function encode(data_bits)->codeword)."""
    n=len(cols)
    # Gaussian elimination to find pivot columns
    M=[[ (cols[j]>>i)&1 for j in range(n)] for i in range(r)]
    piv=[]; row=0
    for j in range(n):
        p=None
        for i in range(row,r):
            if M[i][j]: p=i;break
        if p is None: continue
        M[row],M[p]=M[p],M[row]
        for i in range(r):
            if i!=row and M[i][j]: M[i]=[a^b for a,b in zip(M[i],M[row])]
        piv.append(j); row+=1
        if row==r: break
    data_pos=[j for j in range(n) if j not in piv]
    def encode(data):
        w=[0]*n
        for p,b in zip(data_pos,data): w[p]=b
        for i,pj in enumerate(piv):
            w[pj]=sum(M[i][j]&w[j] for j in data_pos)%2
        return w
    return piv,data_pos,encode
def syndrome(w, cols):
    s=0
    for j,b in enumerate(w):
        if b: s^=cols[j]
    return s
def simulate(cols, r, trials=20000, seed=1):
    rnd=random.Random(seed); n=len(cols)
    piv,data_pos,enc=gf2_solve_systematic(cols,r)
    table={0:()}
    for i in range(n): table[cols[i]]=(i,)
    for i in range(n-1): table[cols[i]^cols[i+1]]=(i,i+1)
    stats={'single_fixed':0,'adj_fixed':0,'nonadj_detected':0,'wrong':0}
    for t in range(trials):
        data=[rnd.randint(0,1) for _ in data_pos]
        w=enc(data); assert syndrome(w,cols)==0
        kind=rnd.choice(['single','adj','nonadj'])
        if kind=='single': e=[rnd.randrange(n)]
        elif kind=='adj': i=rnd.randrange(n-1); e=[i,i+1]
        else:
            while True:
                i,j=sorted(rnd.sample(range(n),2))
                if j!=i+1: break
            e=[i,j]
        rx=w[:]
        for p in e: rx[p]^=1
        s=syndrome(rx,cols)
        if s in table:
            for p in table[s]: rx[p]^=1
            if rx==w: stats['single_fixed' if kind=='single' else 'adj_fixed']+=1
            else: stats['wrong']+=1
        else:
            if kind=='nonadj': stats['nonadj_detected']+=1
            else: stats['wrong']+=1
    return len(data_pos), stats
if __name__=='__main__':
    r=int(sys.argv[1]); cols=[int(h,16) for h in sys.argv[2:]]
    rk,clash,bad=check(cols,r)
    k,stats=simulate(cols,r)
    print(f"n={len(cols)} r={r} rank={rk} data_bits={k} clashes={len(clash)} miscorrected_nonadjacent_doubles={len(bad)} sim={stats}")
    print("PASS" if rk==r and not clash and not bad and stats['wrong']==0 else "FAIL")
