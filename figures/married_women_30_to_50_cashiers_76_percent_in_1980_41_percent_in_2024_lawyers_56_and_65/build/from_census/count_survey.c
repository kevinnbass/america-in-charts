/* American Community Survey, one-year person files of 2010, 2019 and 2024: women of 30 to 50.
   unzip -p csv_pus.zip FILE.csv | ./count_survey 2024 OUT1 OUT2
   OUT1: marital status by group with the 80 repeat weights.  OUT2 (2024 only, appended file by file): by age: weight, married, married or with a live-in partner; the same three for the US-born */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
enum{AG,SX,MA,SC,ES,OC,W,SE,RE,NA,NC};
typedef struct{int a,m,r,w,na,q[6];}M;
static double T[6][5][81],P[6][21][6];static long n[6];
int main(int c,char**v){static char l[30000],cur[40];static char*f[900];int ix[NC],r0=-1,k=0,y=atoi(v[1]);
 char*want[NC]={"AGEP","SEX","MAR","SCHL","ESR","OCCP","PWGTP","SERIALNO","RELSHIPP","NATIVITY"};for(int i=0;i<NC;i++)ix[i]=-1;
 if(!fgets(l,sizeof l,stdin))return 1;
 for(char*p=strtok(l,",\r\n");p;p=strtok(0,",\r\n"),k++){if(*p=='"'){p++;p[strlen(p)-1]=0;}for(int i=0;i<NC;i++)if(!strcasecmp(p,want[i]))ix[i]=k;if(!strcasecmp(p,"PWGTP1"))r0=k;}
 for(int i=0;i<(y==2024?NC:RE);i++)if(ix[i]<0){fprintf(stderr,"no %s\n",want[i]);return 1;}
 M b[60];int nb=0,par=0;
 for(;;){char*g=fgets(l,sizeof l,stdin);if(g){k=0;f[k++]=l;for(char*p=l;*p;p++)if(*p==','){*p=0;f[k++]=p+1;}}
  if(!g||strcmp(cur,f[ix[SE]])){for(int i=0;i<nb;i++){M*x=b+i;int mar=x->m==1,mp=mar||x->r==22||x->r==24||(x->r==20&&par);
     for(int j=0;j<6;j++)if(x->q[j]){double*t=P[j][x->a-30];t[0]+=x->w;t[1]+=mar*x->w;t[2]+=mp*x->w;if(x->na==1){t[3]+=x->w;t[4]+=mar*x->w;t[5]+=mp*x->w;}}}
   nb=par=0;if(!g)break;strcpy(cur,f[ix[SE]]);}
  int r=ix[RE]<0?0:atoi(f[ix[RE]]);if(r==22||r==24)par=1;
  int a=atoi(f[ix[AG]]);if(atoi(f[ix[SX]])!=2||a<30||a>50)continue;
  int m=atoi(f[ix[MA]])-1,s=atoi(f[ix[SC]]),e=atoi(f[ix[ES]]),o=atoi(f[ix[OC]]),w=atoi(f[ix[W]]);e=e==1||e==2;
  M x={a,m+1,r,w,ix[NA]<0?0:atoi(f[ix[NA]]),{1,e,e&&o==4720,e&&o==2100,s==16||s==17,s>=21}};b[nb++]=x;
  for(int i=0;i<6;i++)if(x.q[i]){n[i]++;T[i][m][0]+=w;for(int j=0;j<80;j++)T[i][m][j+1]+=atoi(f[r0+j]);}}
 char*G[]={"all_women","with_a_job","cashiers","lawyers_and_judges","high_school_only","college_degree"};
 FILE*o=fopen(v[2],"w");for(int i=0;i<6;i++)for(int m=0;m<5;m++){fprintf(o,"%d\t%s\t%d\t%ld",y,G[i],m,n[i]);for(int j=0;j<81;j++)fprintf(o,"\t%.0f",T[i][m][j]);fputc('\n',o);}fclose(o);
 if(y==2024){o=fopen(v[3],"w");for(int i=0;i<6;i++)for(int a=0;a<21;a++){fprintf(o,"%s\t%d",G[i],a+30);for(int j=0;j<6;j++)fprintf(o,"\t%.0f",P[i][a][j]);fputc('\n',o);}fclose(o);}
 return 0;}
