NR==1{n=split($0,h,",");for(i=1;i<=n;i++)c[h[i]]=i;next}
{a=$c["AGEP"]+0;s=$c["SCHL"]+0;if(a<30||a>50||$c["SEX"]!="1"||!(s==16||s==17))next;w=$c["PWGTP"];T+=w;N++;e=$c["ESR"];if(!(e=="1"||e=="2"))next;W+=w;M++;o=$c["OCCP"]+0;
k=o>=6200&&o<=6950?"construction_extraction":o>=7000&&o<=7640?"repair":o>=7700&&o<=8990?"production":o>=9000&&o<=9760?"transport_moving":"rest";g[k]+=w;m[k]++}
END{printf "all %d %d\nworking %d %d\n",N,T,M,W;for(k in g)printf "%s %d %d\n",k,m[k],g[k]}
