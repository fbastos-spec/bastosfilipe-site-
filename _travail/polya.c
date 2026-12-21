/* Polya's balance L(n) = sum of lambda(k), k <= n, recounted at every n up to 906 150 300 (segmented sieve). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 906150300ULL
#define SEG (1u<<20)
int main(void){
  static uint8_t par[SEG]; static uint64_t prod[SEG];
  uint32_t lim=30103; uint8_t *sv=calloc(lim+1,1); uint32_t *pr=malloc(4000*sizeof(uint32_t)); int np=0;
  for(uint32_t i=2;i<=lim;i++){ if(!sv[i]){ pr[np++]=i; for(uint32_t j=i*i;j<=lim;j+=i) sv[j]=1; } }
  long long L=0; uint64_t lastnear=0; int ntouch=0; long long minafter=0; int crossed=0;
  for(uint64_t lo=1; lo<=N; lo+=SEG){
    uint64_t hi=lo+SEG-1; if(hi>N) hi=N; uint32_t len=(uint32_t)(hi-lo+1);
    memset(par,0,len); for(uint32_t i=0;i<len;i++) prod[i]=1;
    for(int k=0;k<np;k++){ uint64_t p=pr[k]; if(p*p>hi) break;
      for(uint64_t q=p; q<=hi; q*=p){ uint64_t s=((lo+q-1)/q)*q; for(uint64_t m=s; m<=hi; m+=q){ par[m-lo]^=1; prod[m-lo]*=p; } } }
    for(uint32_t i=0;i<len;i++){ uint64_t n=lo+i; if(n==1){ L=1; continue; }
      uint8_t pa=par[i]; if(prod[i]!=n) pa^=1; L += pa? -1 : 1;
      if(L==0){ if(n<1000||n>906000000ULL) printf("touch %llu\n",(unsigned long long)n); ntouch++; }
      if(L==-1 && n>586 && n<906150000ULL){ printf("one step %llu\n",(unsigned long long)n); lastnear=n; }
      if(n>=592 && n<=906150254ULL && L>-2) printf("CLOSER THAN TWO STEPS at %llu\n",(unsigned long long)n);
      if(L>0 && !crossed && n>1){ printf("crosses at %llu (L=%lld)\n",(unsigned long long)n,L); crossed=1; }
    } }
  printf("touches counted: %d ; last one-step before the long stretch: %llu ; L(N)=%lld\n",ntouch,(unsigned long long)lastnear,L);
  return 0; }
