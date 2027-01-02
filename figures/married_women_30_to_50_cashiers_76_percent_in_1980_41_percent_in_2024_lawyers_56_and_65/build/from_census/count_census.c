/* Census 1980, 1990 and 2000, 5 percent samples: women of 30 to 50 by age and marital status, weighted (1980: every person stands for 20, so persons are counted).
   unzip -p PUMSAXNV.ZIP | ./count_census 1980    unzip -p PUMSAXNV.zip | ./count_census 1990    unzip -p all_Nevada.zip 'PUMS5_*' | ./count_census 2000
   One line a year, age and group: persons in the sample, then married, widowed, divorced, separated, never married */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char l[8192];
static int N(int p,int w){int r=0;for(int i=0;i<w;i++){char c=l[p-1+i];if(c>='0'&&c<='9')r=r*10+c-'0';}return r;}
static double T[8][21][5];static long S[8][21];
int main(int c,char**v){int y=atoi(v[1]);long bad=0;
 for(;;){
  if(y==1980){if(fread(l,1,193,stdin)!=193)break;if(l[0]!='P'&&l[0]!='H')bad++;}
  else if(!fgets(l,sizeof l,stdin))break;
  if(l[0]!='P')continue;
  int sx,a,m,e,o,w=1,hs,ba,ca,la,lo;
  if(y==1980){sx=l[6]=='1';a=N(8,2);m=N(11,1);e=N(81,1);o=N(90,3);int g=N(40,2),f=N(42,1);hs=g==14&&f==2;ba=g>18||(g==18&&f==2);ca=o==276;lo=o==178;la=lo||o==179;}
  else if(y==1990){sx=N(11,1)==1;a=N(15,2);m=N(17,1);w=N(18,4);e=N(91,1);o=N(118,3);int s=N(51,2);hs=s==10;ba=s>=14;ca=o==276;lo=o==178;la=lo||o==179;}
  else{sx=N(23,1)==2;a=N(25,2);m=N(44,1)-1;w=N(13,4);e=N(154,1);o=N(223,3);int s=N(53,2);hs=s==9;ba=s>=13;ca=o==472;lo=o==210;la=lo||o==211;}
  if(!sx||a<30||a>50)continue;if(m<0||m>4){bad++;continue;}e=e==1||e==2;
  int q[8]={1,e,e&&ca,e&&la,e&&lo,hs,ba,0};
  for(int i=0;i<7;i++)if(q[i]){S[i][a-30]++;T[i][a-30][m]+=w;}}
 char*G[]={"all_women","with_a_job","cashiers","lawyers_and_judges","lawyers_alone","high_school_only","college_degree"};
 for(int i=0;i<7;i++)for(int a=0;a<21;a++){printf("%d\t%s\t%d\t%ld",y,G[i],a+30,S[i][a]);for(int m=0;m<5;m++)printf("\t%.0f",T[i][a][m]);puts("");}
 if(bad)fprintf(stderr,"bad records %ld\n",bad);return 0;}
