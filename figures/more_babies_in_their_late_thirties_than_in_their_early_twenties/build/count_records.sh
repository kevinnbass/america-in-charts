#!/bin/bash
# counts the births in CDC's public birth files by single year of age of the mother; writes the raw counts that source/record_counts.tsv holds
# files: https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/DVS/natality/  (Nat1970.zip, Nat2019us.zip to Nat2025US.zip); one file about half a minute
# 1970: a half sample, every record counts twice; column 12 = resident status, 41-42 = age, 61-62 = which child
# 2019 to 2025: columns 75-76 = age, 104 = resident status, 179 = which child (1 = first, 9 = not stated). Resident status 4 (lives abroad) is left out
set -euo pipefail
export LC_ALL=C
for f in "$@"; do
  case "$f" in *1970*) c=12,41-42,61-62;; *) c=75-76,104,179;; esac
  unzip -p "$f" | cut -b$c | sort | uniq -c > "$(basename "$f").counts"
done
