#include <stdio.h>
#include <stdlib.h>
#define M 200000
int main(){char*c=calloc(M+1,1);for(int i=2;i*i<=M;i++)if(!c[i])for(int j=i*i;j<=M;j+=i)c[j]=1;
double s[3]={0};long n[3]={0};long mn[3]={1<<30,1<<30,1<<30};
for(int N=12;N<=M;N+=2){int k=0;for(int p=5;p<=N/2;p++)if(!c[p]&&!c[N-p]&&p%3&&(N-p)%3)k++;int r=N%6/2;s[r]+=k;n[r]++;if(N>1000&&k<mn[r])mn[r]=k;
}
for(int r=0;r<3;r++)printf("N%%6=%d moyenne %.1f  min(>1000) %ld\n",2*r,s[r]/n[r],mn[r]);
int ex[]={600,602,604,6000,6002,6004,60000,60002,60004};
for(int t=0;t<9;t++){int N=ex[t],k=0;for(int p=5;p<=N/2;p++)if(!c[p]&&!c[N-p])k++;printf("%d:%d ",N,k);}puts("");}
