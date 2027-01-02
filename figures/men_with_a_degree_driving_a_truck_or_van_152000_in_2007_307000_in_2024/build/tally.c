/* reads one PUMS person csv on stdin; argv1 = agg file, argv2 = micro file. employed = ESR 1,2,4,5 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
static long long A[3][10000][2][82]; static char *nm[]={"SEX","OCCP","SCHL","ESR","AGEP","FOD1P","NATIVITY","WKHP","PERNP","ADJINC","COW","WKW","WKWN"};
#define N 13
int main(int c,char**v){int old=atoi(v[3]);char*l=0;size_t z=0;ssize_t n;int ix[600],nc=0;int got[N]={0};
 n=getline(&l,&z,stdin);char*p=l,*t;while((t=strsep(&p,",\r\n"))){while(*t=='"')t++;char*q=strchr(t,'"');if(q)*q=0;ix[nc]=-1;
  for(int i=0;i<N;i++)if(!strcasecmp(t,nm[i])){ix[nc]=i;got[i]=1;}
  if(!strcasecmp(t,"ADJUST")){ix[nc]=9;got[9]=1;}
  if(!strncasecmp(t,"PWGTP",5))ix[nc]=100+(t[5]?atoi(t+5):0); nc++; if(nc>=600)return 2;}
 for(int i=0;i<4;i++)if(!got[i]){fprintf(stderr,"no column %s\n",nm[i]);return 3;}
 FILE*m=fopen(v[2],"w");long rows=0;
 while((n=getline(&l,&z,stdin))>0){rows++;long f[N];for(int i=0;i<N;i++)f[i]=-1;long w[81]={0};char*q=l;int k=0;
  while(q&&k<nc){char*e=q;int inq=0;while(*e&&(inq||(*e!=','&&*e!='\n'&&*e!='\r'))){if(*e=='"')inq^=1;e++;}char s=*e;*e=0;if(*q=='"')q++;
   while(*q==' ')q++;
   if(ix[k]>=100)w[ix[k]-100]=atol(q);else if(ix[k]>=0&&*q&&*q!='"')f[ix[k]]=atol(q); k++; q=(s==',')?e+1:0;}
  long es=f[3];if(!(es==1||es==2||es==4||es==5)||f[1]<0||f[1]>9999)continue; int b=old?f[2]>=13:f[2]>=21;
  long long*a=A[f[0]][f[1]][b];for(int i=0;i<81;i++)a[i]+=w[i];a[81]++;
  long o=f[1]; if(b&&(o==9130||o==1460||o==3010||o==2100||o==2110||(o>=5700&&o<=5740)||o==3090)){for(int i=0;i<N;i++)fprintf(m,"%ld,",f[i]);for(int i=0;i<81;i++)fprintf(m,"%ld%c",w[i],i<80?',':'\n');}}
 FILE*g=fopen(v[1],"w");for(int s=1;s<3;s++)for(int o=0;o<10000;o++)for(int b=0;b<2;b++)if(A[s][o][b][81]){fprintf(g,"%d,%d,%d,%lld",s,o,b,A[s][o][b][81]);for(int i=0;i<81;i++)fprintf(g,",%lld",A[s][o][b][i]);fprintf(g,"\n");}
 fprintf(stderr,"%s rows %ld nat %d fod %d wkw %d wkwn %d adj %d\n",v[1],rows,got[6],got[5],got[11],got[12],got[9]);return 0;}
