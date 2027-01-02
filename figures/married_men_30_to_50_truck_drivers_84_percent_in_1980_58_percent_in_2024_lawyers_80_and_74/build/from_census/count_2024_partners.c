/* American Community Survey 2024, person file: men of 30 to 50 by age: weight, married, married or with a live-in partner, then the same three for the US-born. unzip -p csv_pus.zip FILE.csv | ./count_2024_partners */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
enum{AG,SX,MA,SC,ES,OC,W,RE,SE,NA,NC};
typedef struct{int a,m,r,w,na,q[8];}M;
int main(int c,char**v){static char l[20000],cur[40];char*want[NC]={"AGEP","SEX","MAR","SCHL","ESR","OCCP","PWGTP","RELSHIPP","SERIALNO","NATIVITY"};int ix[NC];static char*f[700];static double T[8][21][6];long n[8]={0};
 fgets(l,sizeof l,stdin);int k=0;for(int i=0;i<NC;i++)ix[i]=-1;for(char*p=strtok(l,",\r\n");p;p=strtok(0,",\r\n"),k++)for(int i=0;i<NC;i++)if(!strcasecmp(p,want[i]))ix[i]=k;
 for(int i=0;i<NC;i++)if(ix[i]<0){fprintf(stderr,"no %s\n",want[i]);return 1;}
 M b[40];int nb=0,par=0;
 for(;;){char*g=fgets(l,sizeof l,stdin);if(g){k=0;f[k++]=l;for(char*p=l;*p;p++)if(*p==','){*p=0;f[k++]=p+1;}}
  if(!g||strcmp(cur,f[ix[SE]])){for(int i=0;i<nb;i++){M*x=b+i;int mar=x->m==1,mp=mar||x->r==22||x->r==24||(x->r==20&&par);for(int j=0;j<8;j++)if(x->q[j]){double*t=T[j][x->a-30];n[j]++;t[0]+=x->w;t[1]+=mar*x->w;t[2]+=mp*x->w;if(x->na==1){t[3]+=x->w;t[4]+=mar*x->w;t[5]+=mp*x->w;}}}nb=par=0;if(!g)break;strcpy(cur,f[ix[SE]]);}
  int r=atoi(f[ix[RE]]);if(r==22||r==24)par=1;int a=atoi(f[ix[AG]]);if(atoi(f[ix[SX]])!=1||a<30||a>50)continue;
  int s=atoi(f[ix[SC]]),e=atoi(f[ix[ES]]),o=atoi(f[ix[OC]]);e=e==1||e==2;int hs=s==16||s==17,ba=s>=21;
  M x={a,atoi(f[ix[MA]]),r,atoi(f[ix[W]]),atoi(f[ix[NA]]),{1,e,e&&o==9130,e&&o==2100,hs,ba,hs&&e,ba&&e}};b[nb++]=x;}
 char*N[]={"all","emp","truck","law","HS","BA","HSemp","BAemp"};for(int j=0;j<8;j++)for(int a=0;a<21;a++){printf("%s\t%ld\t%d",N[j],n[j],a+30);for(int i=0;i<6;i++)printf("\t%.0f",T[j][a][i]);puts("");}}
