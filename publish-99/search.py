import numpy as np, itertools, sys, json

def lattice_patch(n):
    pts=[]
    R=6
    for i in range(-R,R+1):
        for j in range(-R,R+1):
            x=i+0.5*j; y=(np.sqrt(3)/2)*j
            pts.append((x*x+y*y,x,y))
    pts.sort()
    return np.array([[x,y] for _,x,y in pts[:n]],dtype=float)

def metrics(P):
    n=len(P); d=[]
    for i,j in itertools.combinations(range(n),2):
        d.append(np.linalg.norm(P[i]-P[j]))
    d=np.array(d)
    tripmin=9e9
    Dmat=np.zeros((n,n))
    for i,j in itertools.combinations(range(n),2):
        Dmat[i,j]=Dmat[j,i]=np.linalg.norm(P[i]-P[j])
    for i,j,k in itertools.combinations(range(n),3):
        tripmin=min(tripmin,max(Dmat[i,j],Dmat[i,k],Dmat[j,k]))
    return d.min(),d.max(),tripmin

def optimize(n,seed,iters=4000,margin=0.04):
    rng=np.random.default_rng(seed)
    P=lattice_patch(n)+rng.normal(0,0.08,(n,2))
    P-=P.mean(0)
    pairs=list(itertools.combinations(range(n),2))
    triples=list(itertools.combinations(range(n),3))
    m=np.zeros_like(P); v=np.zeros_like(P)
    best=None
    for it in range(iters):
        frac=it/iters
        # weights ramp
        wmin=30+300*frac
        wtrip=30+300*frac
        wdiam=1.0
        grad=np.zeros_like(P); loss=0.0
        # diameter soft max over pairs: use p-norm-ish softmax
        diffs={}; dists={}
        for i,j in pairs:
            df=P[i]-P[j]; d=np.linalg.norm(df)+1e-12
            diffs[(i,j)]=df; dists[(i,j)]=d
        dmax=max(dists.values())
        # softmax weights for diameter
        beta=30.0
        ws={k:np.exp(beta*(d-dmax)) for k,d in dists.items()}
        Z=sum(ws.values())
        loss+=wdiam*dmax
        for (i,j),w in ws.items():
            if w/Z<1e-6: continue
            g=wdiam*(w/Z)*diffs[(i,j)]/dists[(i,j)]
            grad[i]+=g; grad[j]-=g
        # min distance penalty relu(1.01-d)^2
        for (i,j),d in dists.items():
            if d<1.01:
                loss+=wmin*(1.01-d)**2
                g=-2*wmin*(1.01-d)*diffs[(i,j)]/d
                grad[i]+=g; grad[j]-=g
        # triple penalty: max edge < 1+margin
        for i,j,k in triples:
            edges=[(dists[(min(i,j),max(i,j))],i,j),(dists[(min(i,k),max(i,k))],i,k),(dists[(min(j,k),max(j,k))],j,k)]
            d,a,b=max(edges)
            if d<1+margin:
                loss+=wtrip*(1+margin-d)**2
                key=(min(a,b),max(a,b))
                g=-2*wtrip*(1+margin-d)*diffs[key]/d
                # diffs[key]=P[a']-P[b'] with a'<b'; gradient wrt P[a] sign
                if a==key[0]:
                    grad[a]+=g; grad[b]-=g
                else:
                    grad[b]+=g; grad[a]-=g
        # Adam
        lr=0.01*(1-frac)+0.001
        m=0.9*m+0.1*grad; v=0.999*v+0.001*grad**2
        mh=m/(1-0.9**(it+1)); vh=v/(1-0.999**(it+1))
        P-=lr*mh/(np.sqrt(vh)+1e-8)
        P-=P.mean(0)
        if it%500==0 or it==iters-1:
            mn,mx,tm=metrics(P)
            print(f"n={n} seed={seed} it={it} min={mn:.4f} diam={mx:.4f} tripmax_min={tm:.4f} ratio={mx/mn:.4f}",flush=True)
    mn,mx,tm=metrics(P)
    # scale so min=1
    P=P/mn
    mn,mx,tm=metrics(P)
    print(f"FINAL n={n} seed={seed} min={mn:.6f} diam={mx:.6f} trip={tm:.6f}")
    return P,mx,tm

if __name__=="__main__":
    n=int(sys.argv[1]); seeds=[int(s) for s in sys.argv[2].split(",")]
    results=[]
    for s in seeds:
        P,mx,tm=optimize(n,s)
        results.append((mx,s,P.tolist(),tm))
    results.sort(key=lambda r:r[0])
    print("BEST",results[0][0],"seed",results[0][1],"trip",results[0][3])
    with open(f"p99_n{n}.json","w") as f:
        json.dump({"n":n,"diam":results[0][0],"seed":results[0][1],"trip":results[0][3],"points":results[0][2]},f)
