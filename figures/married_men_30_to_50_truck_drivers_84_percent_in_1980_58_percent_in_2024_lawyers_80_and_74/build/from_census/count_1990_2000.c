/* 1990 and 2000 census, 5 percent samples: men of 30 to 50 by marital status, weighted. unzip -p PUMSAXNV.zip | ./count_1990_2000 90 ; unzip -p all_Nevada.zip 'PUMS5_*' | ./count_1990_2000 00 */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static char l[4096];static int N(int p,int w){int r=0;for(int i=0;i<w;i++){char c=l[p-1+i];if(c>='0'&&c<='9')r=r*10+c-'0';}return r;}
int main(int c,char**v){int y=atoi(v[1]);double T[6][6]={{0}};long n[6]={0};
 while(fgets(l,sizeof l,stdin)){if(l[0]!='P')continue;int sx,a,m,s,e,o,w,hs,ba,tr,la;
  if(y==90){sx=N(11,1)==0;a=N(15,2);m=N(17,1);s=N(51,2);e=N(91,1);o=N(118,3);w=N(18,4);hs=s==10;ba=s>=14;tr=o==804||o==805||o==806||o==807;la=o==178||o==179;}
  else{sx=N(23,1)==1;a=N(25,2);m=N(44,1)-1;s=N(53,2);e=N(154,1);o=N(223,3);w=N(13,4);hs=s==9;ba=s>=13;tr=o==913;la=o==210||o==211;}
  if(!sx||a<30||a>50)continue;if(m<0||m>4){fprintf(stderr,"bad mar\n");return 1;}e=e==1||e==2;
  int q[6]={1,e,e&&tr,e&&la,hs,ba};for(int i=0;i<6;i++)if(q[i]){n[i]++;T[i][m]+=w;}}
 char*G[]={"all","emp","truck","law","HS","BA"};for(int i=0;i<6;i++){printf("%s\t%ld",G[i],n[i]);for(int m=0;m<5;m++)printf("\t%.0f",T[i][m]);puts("");}}
