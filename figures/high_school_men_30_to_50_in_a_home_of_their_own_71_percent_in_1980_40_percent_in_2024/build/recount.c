/* Second count, written anew: who aged 30 to 50 lives in whose home. Reads one year's files from stdin.
   recount YEAR < records   (1980, 1990, 2000: housing and person records as the Census Bureau ships them)
   recount YEAR "cat HOMES.csv" < persons.csv   (2010, 2019, 2024)
   1980: take out all line ends and the last character 032 first (tr -d '\r\n\032'); a record has 193 characters.
   1990: take out \r and 032; 2000: as it comes. All states one after the other.
   Output columns: year sex school born_us age_group place persons w0 w1..wR  (R = 100 subsamples or 80 replicate weights) */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum {HEAD,SPOUSE,PARTNER,CHILD,REL,NON,INST,OTHGQ};
static const char *PL[]={"own_self_or_spouse","own_partner","rent_self_or_spouse","rent_partner","parents_home_owned","parents_home_rented",
 "other_relative_owned","other_relative_rented","not_related_owned","not_related_rented","institution","other_group_quarters"};
static const char *SC[]={"other","hs","hs_ged","grade12_no_diploma","college_begun_no_year","college4"};
static double W[2][6][2][4][12][101]; static long N[2][6][2][4][12]; static long persons,homes; static double total;
static int num(const char*s,int a,int b){int v=0;for(int i=a-1;i<b;i++){char c=s[i];if(c==' ')c='0';if(c<'0'||c>'9'){fprintf(stderr,"bad digit at %d: %.60s\n",i+1,s);exit(3);}v=v*10+c-'0';}return v;}
static void die(const char*m){fprintf(stderr,"%s\n",m);exit(2);}
static int place(int r,int own){ /* own: 1 owned, 0 rented, -1 no tenure */
  if(r==INST)return 10; if(r==OTHGQ)return 11; if(own<0)die("person in a home without tenure");
  int o=!own; switch(r){case HEAD:case SPOUSE:return o?2:0;case PARTNER:return o?3:1;case CHILD:return o?5:4;case REL:return o?7:6;default:return o?9:8;}}
static int ag(int a){return a<35?0:a<40?1:a<45?2:3;}
static int rel80(int r){switch(r){case 0:return HEAD;case 1:return SPOUSE;case 2:return CHILD;case 3:case 4:case 5:return REL;case 7:return PARTNER;case 6:case 8:case 9:return NON;case 10:return INST;case 11:return OTHGQ;}die("rel80");return 0;}
static int rel90(int r){if(r==0)return HEAD;if(r==1)return SPOUSE;if(r==2||r==3)return CHILD;if(r>=4&&r<=7)return REL;if(r==10)return PARTNER;if(r==8||r==9||r==11)return NON;if(r==12)return INST;if(r==13)return OTHGQ;die("rel90");return 0;}
static int rel00(int r){if(r==1)return HEAD;if(r==2)return SPOUSE;if(r>=3&&r<=5)return CHILD;if(r>=6&&r<=16)return REL;if(r==19)return PARTNER;if(r==17||r==18||r==20||r==21)return NON;if(r==22)return INST;if(r==23)return OTHGQ;die("rel00");return 0;}
static int rel10(int r){if(r==0)return HEAD;if(r==1)return SPOUSE;if(r>=2&&r<=4)return CHILD;if(r>=5&&r<=10)return REL;if(r==13)return PARTNER;if(r==11||r==12||r==14||r==15)return NON;if(r==16)return INST;if(r==17)return OTHGQ;die("rel10");return 0;}
static int rel19(int r){if(r==20)return HEAD;if(r==21||r==23)return SPOUSE;if(r==22||r==24)return PARTNER;if(r>=25&&r<=27)return CHILD;if(r>=28&&r<=33)return REL;if(r>=34&&r<=36)return NON;if(r==37)return INST;if(r==38)return OTHGQ;die("rel19");return 0;}
/* own hash table: the C library's hsearch collides on the household numbers of 2019 and 2024 and never ends */
static struct{char k[16];int t;}*HT; enum{HN=1<<23};
static unsigned hsh(const char*k){unsigned long x=1469598103934665603UL;for(;*k;k++){x^=(unsigned char)*k;x*=1099511628211UL;}return(x^(x>>29))&(HN-1);}
static void put(const char*k,int t){if(strlen(k)>15)die("long key");unsigned i=hsh(k);while(HT[i].k[0]){if(!strcmp(HT[i].k,k))die("home twice");i=(i+1)&(HN-1);}strcpy(HT[i].k,k);HT[i].t=t;}
static int get(const char*k){unsigned i=hsh(k);while(HT[i].k[0]){if(!strcmp(HT[i].k,k))return HT[i].t;i=(i+1)&(HN-1);}die("home not found");return 0;}
static int split(char*l,char**f,int mx){int n=0;char*p=l;f[n++]=p;for(;*p;p++)if(*p==','){*p=0;if(n<mx)f[n++]=p+1;}else if(*p=='\n'||*p=='\r'){*p=0;break;}return n;}
static int col(char**h,int n,const char*k){for(int i=0;i<n;i++)if(!strcasecmp(h[i],k))return i;fprintf(stderr,"no column %s\n",k);exit(4);}
int main(int c,char**v){int y=atoi(v[1]),R=y<=2000?100:80;char*l=NULL;size_t z=0;ssize_t n;static char*f[700],*h[700];
 if(y<=2000){int ten=0,sub=0,have=0;
  if(y==1980){l=malloc(400);} 
  for(;;){ if(y==1980){ n=fread(l,1,193,stdin); if(n<193)break; l[193]=0; } else { n=getline(&l,&z,stdin); if(n<0)break; if(n<100)continue; }
   if(l[0]=='H'){homes++;have=1;ten=y==1980?num(l,29,29):y==1990?num(l,44,44):num(l,113,113);sub=y==1980?num(l,18,19):y==1990?num(l,27,28):num(l,100,101);continue;}
   if(l[0]!='P'||!have)die("record type");
   int w=y==1980?1:y==1990?num(l,18,21):num(l,13,16); persons++;total+=w;
   int age=y==1980?num(l,8,9):y==1990?num(l,15,16):num(l,25,26); if(age<30||age>50)continue;
   int sx=y==1980?num(l,7,7):y==1990?num(l,11,11):num(l,23,23)-1, r=y==1980?rel80(num(l,2,3)):y==1990?rel90(num(l,9,10)):rel00(num(l,17,18));
   int s=0,us; if(y==1980){int g=num(l,40,41),q=num(l,42,42);s=(g==14&&q==2)?1:g==14?3:(g==15&&q!=2)?4:(g>18||(g==18&&q==2))?5:0;us=num(l,22,24)<=56;}
   else if(y==1990){int g=num(l,51,52);s=g==10?1:g==9?3:g>=14?5:0;us=num(l,47,47)==0;}
   else {int g=num(l,53,54);s=g==9?1:g==8?3:g==10?4:g>=13?5:0;us=num(l,76,76)==1;}
   int own=ten==0?-1:y==1980?ten==1:ten<=2; int p=place(r,own);
   N[sx][s][us][ag(age)][p]++;double*q=W[sx][s][us][ag(age)][p];q[0]+=w;q[1+sub]+=w; }
 } else { HT=calloc(HN,sizeof*HT); FILE*H=popen(v[2],"r"); int a=0,b=0;
  while((n=getline(&l,&z,H))>=0){int k=split(l,f,700); if(!strcasecmp(f[0],"RT")){a=col(f,k,"SERIALNO");b=col(f,k,"TEN");continue;}
   homes++; if(!f[b][0])continue; put(f[a],f[b][0]-'0');}
  pclose(H); int cs=0,ca=0,cx=0,ce=0,cc=0,cr=0,cw=0,c1=0,c80=0; static char hd[20000];
  while((n=getline(&l,&z,stdin))>=0){ if(!strncasecmp(l,"RT,",3)){strcpy(hd,l);int k=split(hd,h,700);cs=col(h,k,"SERIALNO");ca=col(h,k,"AGEP");cx=col(h,k,"SEX");ce=col(h,k,"SCHL");cc=col(h,k,"CIT");cr=col(h,k,y==2010?"RELP":"RELSHIPP");cw=col(h,k,"PWGTP");c1=col(h,k,"PWGTP1");c80=col(h,k,"PWGTP80");if(c80-c1!=79)die("replicates");continue;}
   split(l,f,700);persons++;int w=atoi(f[cw]);total+=w;int age=atoi(f[ca]);if(age<30||age>50)continue;
   int g=atoi(f[ce]),rr=atoi(f[cr]),r=y==2010?rel10(rr):rel19(rr),s=g==16?1:g==17?2:g==15?3:g==18?4:g>=21?5:0,own=-1;
   if(r!=INST&&r!=OTHGQ)own=get(f[cs])<=2;
   int p=place(r,own),sx=atoi(f[cx])-1,us=atoi(f[cc])==1;N[sx][s][us][ag(age)][p]++;double*q=W[sx][s][us][ag(age)][p];q[0]+=w;for(int i=0;i<80;i++)q[1+i]+=atoi(f[c1+i]); }
 }
 fprintf(stderr,"%d persons %ld weighted %.0f homes %ld\n",y,persons,total,homes);
 static const char*AG[]={"30-34","35-39","40-44","45-50"};
 for(int a=0;a<2;a++)for(int s=0;s<6;s++)for(int u=0;u<2;u++)for(int g=0;g<4;g++)for(int p=0;p<12;p++)if(N[a][s][u][g][p]){printf("%d\t%s\t%s\t%s\t%s\t%s\t%ld",y,a?"women":"men",SC[s],u?"us":"elsewhere",AG[g],PL[p],N[a][s][u][g][p]);for(int i=0;i<=R;i++)printf("\t%.0f",W[a][s][u][g][p][i]);putchar('\n');}
 return 0;}
