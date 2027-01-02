/* American Community Survey, one-year person files 2010, 2019, 2024: men of 30 to 50 by marital status, with the 80 repeat weights. unzip -p csv_pus.zip FILE.csv | ./count_acs 2024 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum{AG,SX,MA,SC,ES,OC,W,RE,NC};
int main(int c,char**v){static char l[20000];char*want[NC]={"AGEP","SEX","MAR","SCHL","ESR",c>2?v[2]:"OCCP","PWGTP","RELSHIPP"};int ix[NC];for(int i=0;i<NC;i++)ix[i]=-1;int r0=-1;
 static double T[6][5][81];long n[6]={0};int newsc=c>3?atoi(v[3]):1;
 char*f[700];if(!fgets(l,sizeof l,stdin))return 1;
 int k=0;for(char*p=strtok(l,",\r\n");p;p=strtok(0,",\r\n"),k++){for(int i=0;i<NC;i++)if(!strcasecmp(p,want[i]))ix[i]=k;if(!strcasecmp(p,"PWGTP1"))r0=k;}
 for(int i=0;i<RE;i++)if(ix[i]<0){fprintf(stderr,"no %s\n",want[i]);return 1;}
 while(fgets(l,sizeof l,stdin)){k=0;f[k++]=l;for(char*p=l;*p;p++)if(*p==','){*p=0;f[k++]=p+1;}
  if(atoi(f[ix[SX]])!=1)continue;int a=atoi(f[ix[AG]]);if(a<30||a>50)continue;int m=atoi(f[ix[MA]])-1,s=atoi(f[ix[SC]]),e=atoi(f[ix[ES]]);e=e==1||e==2;int o=atoi(f[ix[OC]]);
  int hs=newsc?(s==16||s==17):s==9,ba=newsc?s>=21:s>=13;int q[6]={1,e,e&&o==9130,e&&o==2100,hs,ba};
  for(int i=0;i<6;i++)if(q[i]){n[i]++;T[i][m][0]+=atoi(f[ix[W]]);for(int j=0;j<80;j++)T[i][m][j+1]+=atoi(f[r0+j]);}}
 char*N[]={"all","emp","truck","law","HS","BA"};for(int i=0;i<6;i++)for(int m=0;m<5;m++){printf("%s\t%s\t%d\t%ld",v[1],N[i],m+1,n[i]);for(int j=0;j<81;j++)printf("\t%.0f",T[i][m][j]);puts("");}}
