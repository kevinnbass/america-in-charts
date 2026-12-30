#!/bin/bash
# acs_counts.sh ZIP OUT [1]  counts pay steps from an American Community Survey person file (csv_pus.zip). With 1 as third word pay is put into the last year's dollars.
# Ages 25 to 44, 35 hours or more, 50 weeks or more, in a household. Mother: PAOC 1 to 3. Father: householder, spouse or partner in a home with the householder's child under 18.
set -euo pipefail; tmp=$(mktemp -d)
for f in $(unzip -Z1 "$1" | grep csv$); do unzip -p "$1" $f | awk -F, -v adj=${3:-0} 'NR==1{for(i=1;i<=NF;i++)p[$i]=i;if(!("STATE" in p))p["STATE"]=p["ST"];next}
{if($p["SERIALNO"]!=cur){out();cur=$p["SERIALNO"];kid=0;m=0} r=$p["RELSHIPP"]+0;a=$p["AGEP"]+0;if(r>=25&&r<=27&&a<18)kid=1
 e=$p["PERNP"]+0;if(a>=25&&a<=44&&r<37&&$p["WKHP"]+0>=35&&$p["WKWN"]+0>=50&&e!=0){if(adj)e=e*$p["ADJINC"]/1000000;b=int(e/2500);if(e<0&&b*2500!=e)b--;m++;s[m]=$p["SEX"]+0;o=$p["PAOC"]+0;f[m]=s[m]==2?(o>=1&&o<=3):(r<=24?-1:0);t[m]=$p["STATE"]+0;d[m]=($p["SCHL"]+0>=21);q[m]=b;w[m]=$p["PWGTP"]}}
function out(  i,k){for(i=1;i<=m;i++){k=t[i]"\t"s[i]"\t"(f[i]==-1?kid:f[i])"\t"d[i]"\t"q[i];W[k]+=w[i];N[k]++}} END{out();for(k in W)print k"\t"W[k]"\t"N[k]}' > $tmp/$f & done; wait
{ printf 'state\tsex\tparent\tbachelor\tstep_of_2500\tpeople\tanswers\n'; cat $tmp/* | awk -F'\t' '{k=$1"\t"$2"\t"$3"\t"$4"\t"$5;W[k]+=$6;N[k]+=$7}END{for(k in W)print k"\t"W[k]"\t"N[k]}' | LC_ALL=C sort -t$'\t' -k1,1n -k2,2n -k3,3n -k4,4n -k5,5n; } > "$2"
