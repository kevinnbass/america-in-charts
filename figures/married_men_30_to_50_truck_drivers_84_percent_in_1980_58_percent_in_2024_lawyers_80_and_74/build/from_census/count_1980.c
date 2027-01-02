/* 1980 census, 5 percent sample: men of 30 to 50 by age and marital status. Fixed records of 193 bytes. unzip -p PUMSAXNV.ZIP | ./count_1980 NV  Columns: all, with a job, truck drivers, lawyers and judges, lawyers alone, high school only, four years of college or more, the last two with a job */
#include <stdio.h>
#include <string.h>
int main(int c,char**v){static char l[193];long n=0,bad=0;long T[21][5][9]={0};
 while(fread(l,1,193,stdin)==193){n++; if(l[0]!='P'&&l[0]!='H'){bad++;continue;} if(l[0]!='P'||l[6]!='0')continue;
  int a=(l[7]-'0')*10+l[8]-'0'; if(a<30||a>50)continue; int m=l[10]-'0'; if(m<0||m>4){bad++;continue;}
  int g=(l[39]-'0')*10+l[40]-'0'; int f=l[41]-'0'; int e=l[80]=='1'||l[80]=='2'; int o=(l[89]-'0')*100+(l[90]-'0')*10+l[91]-'0';
  int k[9]={1,e,e&&(o==804||o==805||o==806),e&&(o==178||o==179),e&&o==178,g==14&&f==2,g>18||(g==18&&f==2),e&&g==14&&f==2,e&&(g>18||(g==18&&f==2))};
  for(int i=0;i<9;i++)if(k[i])T[a-30][m][i]++;}
 if(bad)fprintf(stderr,"%s bad %ld of %ld\n",v[1],bad,n);
 for(int a=0;a<21;a++)for(int m=0;m<5;m++){printf("%s\t%d\t%d",v[1],a+30,m);for(int i=0;i<9;i++)printf("\t%ld",T[a][m][i]);puts("");}}
