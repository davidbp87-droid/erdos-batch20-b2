#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
// Tabu/annealing search for B3 set of k marks in [0,D], 0 and D fixed.
// Cost = number of colliding triple-sum pairs (with repetition, a<=b<=c).
static int k,D;
static int *a; static char *inset;
static int *cnt; // size 3D+1
static long cost;
static unsigned long long rngs;
static unsigned long long rnd(void){rngs^=rngs<<13;rngs^=rngs>>7;rngs^=rngs<<17;return rngs;}
static int randint(int n){return rnd()%n;}
static double rndd(void){return (rnd()>>11)*(1.0/9007199254740992.0);}

// delta cost of replacing a[idx]=old with newv (newv not in set), not applied
static long delta_move(int idx,int newv){
    int old=a[idx];
    // sums involving old: triples (old,x,y) x<=y from a (incl old)
    // We compute change in sum_s C(cnt[s],2) via temporary adjustments.
    // Collect affected sums with multiplicity changes.
    // Simpler: apply removal to cnt, compute, then revert. k small.
    long dc=0;
    // remove old: for each pair (x,y), x<=y, x,y in a
    for(int i=0;i<k;i++)for(int j=i;j<k;j++){
        int s=old+a[i]+a[j];
        cnt[s]--; dc-=cnt[s]; // C(c,2)->C(c-1,2) change = -(c-1) = -cnt after dec
    }
    // add newv: pairs from a' where a[idx]=newv conceptually.
    // pairs (x,y) over multiset a with old replaced by newv:
    for(int i=0;i<k;i++)for(int j=i;j<k;j++){
        int xi=(i==idx)?newv:a[i];
        int xj=(j==idx)?newv:a[j];
        int s=newv+xi+xj;
        dc+=cnt[s]; cnt[s]++;
    }
    // revert add
    for(int i=0;i<k;i++)for(int j=i;j<k;j++){
        int xi=(i==idx)?newv:a[i];
        int xj=(j==idx)?newv:a[j];
        cnt[newv+xi+xj]--;
    }
    // revert remove
    for(int i=0;i<k;i++)for(int j=i;j<k;j++) cnt[old+a[i]+a[j]]++;
    return dc;
}
static void apply_move(int idx,int newv){
    int old=a[idx];
    for(int i=0;i<k;i++)for(int j=i;j<k;j++) cnt[old+a[i]+a[j]]--;
    inset[old]=0; a[idx]=newv; inset[newv]=1;
    for(int i=0;i<k;i++)for(int j=i;j<k;j++) cnt[newv+a[i]+a[j]]++;
}
static long full_cost(void){
    memset(cnt,0,(3*D+1)*sizeof(int));
    for(int i=0;i<k;i++)for(int j=i;j<k;j++)for(int l=j;l<k;l++) cnt[a[i]+a[j]+a[l]]++;
    long c=0; for(int s=0;s<=3*D;s++) c+=(long)cnt[s]*(cnt[s]-1)/2;
    return c;
}
int main(int argc,char**argv){
    k=atoi(argv[1]); D=atoi(argv[2]); long iters=atol(argv[3]); rngs=strtoull(argv[4],0,10)|1;
    double T0=atof(argv[5]), T1=atof(argv[6]);
    a=malloc(k*sizeof(int)); inset=calloc(D+1,1); cnt=malloc((3*D+1)*sizeof(int));
    long best=1L<<60; int *besta=malloc(k*sizeof(int));
    // restart loop handled by caller via seeds; single anneal here with reheats
    a[0]=0;a[k-1]=D;inset[0]=inset[D]=1;
    for(int i=1;i<k-1;i++){int v;do{v=1+randint(D-1);}while(inset[v]);a[i]=v;inset[v]=1;}
    cost=full_cost();
    long since_best=0;
    for(long it=0;it<iters;it++){
        if(cost<best){best=cost;memcpy(besta,a,k*sizeof(int));since_best=0;
            fprintf(stderr,"it %ld cost %ld set=",it,cost);
            {int tmp[64];memcpy(tmp,a,k*sizeof(int));
             for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(tmp[j]<tmp[i]){int t2=tmp[i];tmp[i]=tmp[j];tmp[j]=t2;}
             for(int i=0;i<k;i++)fprintf(stderr,"%d%s",tmp[i],i+1<k?",":"\n");}
            if(cost==0)break;}
        since_best++;
        // restart from best with perturbation if stuck long
        if(since_best>3000000){
            memcpy(a,besta,k*sizeof(int));
            memset(inset,0,D+1); for(int i=0;i<k;i++)inset[a[i]]=1;
            cost=full_cost();
            int npert=1+randint(3);
            for(int p=0;p<npert;p++){
                int idx=1+randint(k-2); int newv=1+randint(D-1);
                if(inset[newv])continue;
                long dc=delta_move(idx,newv); apply_move(idx,newv); cost+=dc;
            }
            since_best=0;
            continue;
        }
        double cyc=fmod((double)it,2000000.0)/2000000.0;
        double T=T0*pow(T1/T0,cyc);
        int idx;
        if(rndd()<0.85 && cost>0){
            // pick a random colliding triple, move one of its interior elements
            int found=0; idx=1+randint(k-2);
            for(int tries=0;tries<50 && !found;tries++){
                int i=randint(k),j=randint(k),l=randint(k);
                if(cnt[a[i]+a[j]+a[l]]>1){
                    int cand[3]={i,j,l};
                    for(int q=0;q<3;q++){int c=cand[randint(3)]; if(c>0&&c<k-1){idx=c;found=1;break;}}
                }
            }
        }else idx=1+randint(k-2);
        int newv;
        double r=rndd();
        if(r<0.5){
            int step=1+randint(30); if(rndd()<0.5)step=-step;
            newv=a[idx]+step;
            if(newv<=0||newv>=D||inset[newv]) continue;
        }else if(r<0.8){
            int step=1+(int)(rndd()*rndd()*200); if(rndd()<0.5)step=-step;
            newv=a[idx]+step;
            if(newv<=0||newv>=D||inset[newv]) continue;
        }else{
            newv=1+randint(D-1); if(inset[newv])continue;
        }
        long dc=delta_move(idx,newv);
        if(dc<=0||rndd()<exp(-dc/T)){apply_move(idx,newv);cost+=dc;}
        if(it%5000000==4999999){ long fc=full_cost(); if(fc!=cost){fprintf(stderr,"COST MISMATCH %ld vs %ld\n",cost,fc);cost=fc;} }
    }
    if(cost<best){best=cost;memcpy(besta,a,k*sizeof(int));}
    // sort besta
    for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(besta[j]<besta[i]){int t=besta[i];besta[i]=besta[j];besta[j]=t;}
    printf("k=%d D=%d bestcost=%ld set=",k,D,best);
    for(int i=0;i<k;i++)printf("%d%s",besta[i],i+1<k?",":"\n");
    return best==0?0:1;
}
