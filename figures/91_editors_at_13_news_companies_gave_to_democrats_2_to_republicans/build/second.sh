#!/bin/bash
# The second way: ask the tables by employer (another road into the same files), four at a time. Arguments: OUT folder
mkdir -p "$1"; cd "$1"
one(){ n=$1; shift; pat=$1
 lake-psql -q -v ON_ERROR_STOP=1 -c "copy (select cycle,cmte_id,transaction_tp,entity_tp,name_,state,left(zip_code,5),employer,occupation,transaction_amt,other_id,memo_cd,memo_text,sub_id from lake.v_fec_individual_contributions_2014_2024_whole where employer ilike any(array[$pat]) and occupation ~* 'report|editor|producer|correspond|journalis' union all select 2026,cmte_id,transaction_tp,entity_tp,contributor_name,state,left(zip_code,5),employer,occupation,transaction_amt,other_id,memo_cd,memo_text,sub_id from lake.fec_itcont_2026_dec20 where employer ilike any(array[$pat]) and occupation ~* 'report|editor|producer|correspond|journalis') to stdout with (format csv, delimiter E'\t')" > "$n.tsv" 2>"$n.err"; echo "$n $? $(wc -l < "$n.tsv")"; }
export -f one
xargs -P 4 -L1 bash -c 'one "$0" "$1"' <<'Q'
nyt "'%new york times%','%ny times%','%nytimes%'"
wapo "'%washington post%'"
fox "'%fox news%','%fox business%','fnc'"
npr "'%national public radio%','npr','npr,%','npr %'"
bloomberg "'%bloomberg%'"
cnn "'%cnn%','%cable news network%'"
wsj "'%wall street journal%','%dow jones%'"
latimes "'%los angeles times%','%la times%','%l.a. times%'"
ap "'%associated press%','ap'"
usat "'%usa today%','%gannett%'"
reuters "'%reuters%'"
nbc "'%nbc%'"
abc "'%abc %','abc','%abcnews%','%abc'"
cbs "'%cbs%'"
Q
