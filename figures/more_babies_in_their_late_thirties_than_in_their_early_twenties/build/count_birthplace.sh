#!/bin/bash
# counts the births by age and birthplace of the mother in CDC's public birth files of 2024 and 2025; tables/9_birthplace_of_mother_2024_2025.tsv holds the sums
# columns 75-76 = age, 84 = birthplace (1 = in the 50 states or the District of Columbia, 2 = elsewhere, U.S. territories included, 3 = not stated), 104 = resident status. Resident status 4 (lives abroad) is left out
set -euo pipefail
export LC_ALL=C
for f in "$@"; do unzip -p "$f" | cut -b75-76,84,104 | sort | uniq -c > "$(basename "$f").birthplace"; done
