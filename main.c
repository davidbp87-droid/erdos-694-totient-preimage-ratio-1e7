#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
int main(int argc,char**argv){
 int X=argc>1?atoi(argv[1]):10000000;
 if(X>10000000){fprintf(stderr,"X cap 1e7 for proved bound table\n");return 1;}
 int primes[]={2,3,5,7,11,13,17,19,23,29,31};
 long long prodpm1=1, prodp=1; int k=0;
 while(prodpm1*(primes[k]-1)<=X){prodpm1*=primes[k]-1; prodp*=primes[k]; k++;}
 long long B=(long long)X*prodp/prodpm1;
 printf("X %d k_max_distinct_primes %d prod_p %lld prod_p_minus_1 %lld B %lld\n",X,k,prodp,prodpm1,B);
 uint32_t *phi=malloc((B+1)*sizeof(uint32_t));
 uint32_t *fmin=calloc(X+1,sizeof(uint32_t));
 uint32_t *fmax=calloc(X+1,sizeof(uint32_t));
 uint32_t *cnt=calloc(X+1,sizeof(uint32_t));
 if(!phi||!fmin||!fmax||!cnt){fprintf(stderr,"oom\n");return 1;}
 for(long long i=0;i<=B;i++) phi[i]=(uint32_t)i;
 for(long long i=2;i<=B;i++) if(phi[i]==i){ for(long long j=i;j<=B;j+=i) phi[j]-=phi[j]/i; }
 for(long long m=1;m<=B;m++){uint32_t n=phi[m]; if(n>=1&&n<=(uint32_t)X){ if(!fmin[n])fmin[n]=(uint32_t)m; fmax[n]=(uint32_t)m; cnt[n]++; }}
 long long totient_values=0, cnt2=0; uint32_t maxcnt=0,maxcntn=0,mincnt=1u<<30;
 long long bestnum=0,bestden=1; int bestn=0;
 int topn[64]={0}; long long topnum[64]={0},topden[64]; for(int i=0;i<64;i++)topden[i]=1;
 printf("records n fmin fmax ratio cnt\n");
 long long chk=100;
 for(int n=1;n<=X;n++){
   if(cnt[n]){totient_values++; if(cnt[n]==2)cnt2++; if(cnt[n]>maxcnt){maxcnt=cnt[n];maxcntn=n;} if(cnt[n]<mincnt)mincnt=cnt[n];
     __int128 lhs=(__int128)fmax[n]*bestden, rhs=(__int128)bestnum*fmin[n];
     if(lhs>rhs){bestnum=fmax[n];bestden=fmin[n];bestn=n;printf("record %d %u %u %.15f %u\n",n,fmin[n],fmax[n],(double)fmax[n]/fmin[n],cnt[n]);}
     /* top by ratio */
     if((__int128)fmax[n]*topden[63] > (__int128)topnum[63]*fmin[n]){
       int i=63; while(i>0 && (__int128)fmax[n]*topden[i-1] > (__int128)topnum[i-1]*fmin[n]){topn[i]=topn[i-1];topnum[i]=topnum[i-1];topden[i]=topden[i-1];i--;}
       topn[i]=n;topnum[i]=fmax[n];topden[i]=fmin[n];
     }
   }
   if(n==chk){printf("checkpoint %d maxratio %.15f argmax %d fmin %lld fmax %lld totient_values %lld\n",n,(double)bestnum/bestden,bestn,bestden,bestnum,totient_values); chk*=10;}
 }
 printf("X %d totient_values %lld cnt_eq_2 %lld mincnt %u maxcnt %u argmaxcnt %u maxratio %.15f argmax %d fmin %lld fmax %lld cnt_at_argmax %u\n",X,totient_values,cnt2,mincnt,maxcnt,maxcntn,(double)bestnum/bestden,bestn,bestden,bestnum,cnt[bestn]);
 printf("top"); for(int i=0;i<64&&topn[i];i++) printf(" %d:%lld/%lld=%.15f",topn[i],topnum[i],topden[i],(double)topnum[i]/topden[i]); printf("\n");
 /* multiplicity distribution */
 long long dist[10000]={0}; for(int n=1;n<=X;n++) if(cnt[n]&&cnt[n]<10000) dist[cnt[n]]++;
 printf("mult_dist"); for(int i=1;i<10000;i++) if(dist[i]) printf(" %d:%lld",i,dist[i]); printf("\n");
 return 0;
}
