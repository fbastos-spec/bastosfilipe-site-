#include <stdio.h>
#include <stdlib.h>
#define L 200001
int main(){static char p[L];for(int i=2;i<L;i++)p[i]=1;for(int i=2;(long)i*i<L;i++)if(p[i])for(int j=i*i;j<L;j+=i)p[j]=0;
 long outside=0; int noc=0; int mins[5]={1<<30,1<<30,1<<30,1<<30,1<<30},argm[5]; double lowfrac=1; int lowN=0;
 for(int N=10;N<=200000;N+=2){int G=0,T=0;
  for(int x=5;x<=N/2;x++){int y=N-x; if(y<5)continue; int rx=x%6, ry=y%6; if((rx==1||rx==5)&&(ry==1||ry==5)){T++; if(p[x]&&p[y])G++;}
   else if(p[x]&&p[y])outside++;}
  if(G==0)noc++;
  int k=N<100?0:N<1000?1:N<10000?2:N<100000?3:4; if(G<mins[k]){mins[k]=G;argm[k]=N;}
  if(N>1000){double f=(double)G/T; if(f<lowfrac){lowfrac=f;lowN=N;}}}
 printf("hors des trois rencontres: %ld ; pairs sans couple: %d\n",outside,noc);
 for(int k=0;k<5;k++)printf("tranche %d: min %d a %d\n",k,mins[k],argm[k]);
 printf("part libre min >1000: %.4f a %d\n",lowfrac*100,lowN);}
