"""How an entry on a gift is sorted. Only its letters count, so "HOUSE-WIFE" and "HOUSE WIFE" are one word."""
import re
def letters(s): return re.sub(r"[^A-Z]", "", s.upper())
_home = re.compile(r"HOUSEWI[FV]E|HOUSEWIVE|HOMEMAKE?R|HOMEMAKING|HOMEMAKE$|HOUSEWFE|^HSWF$|STAYATHOME|^(MOTHER|MOM|FULLTIMEMOM|FULLTIMEMOTHER)$")
_law = re.compile(r"ATTORNEY|LAWYER|^ATTY|ATTY$")
_blank = re.compile(r"REQUEST|BESTEFFORT|^(NONE|NA|UNKNOWN|UNK|NOTAVAILABLE|NOTKNOWN|PENDING|NOTAPPLICABLE|INFORMATION|NOTGIVEN|NOTSTATED|NOTPROVIDED|NOTLISTED|X+|NULL|REFUSED|)$")
_ne = {"NOTEMPLOYED", "UNEMPLOYED", "NOTCURRENTLYEMPLOYED", "NOTWORKING", "NOTEMPLOYEED", "NOTEMPLOYD"}
def homemaker(s): return bool(_home.search(letters(s)))
def lawyer(s): return bool(_law.search(letters(s)))
def retired(s): return "RETIRED" in letters(s) or letters(s) == "RET"
def not_employed(s): return letters(s) in _ne
def answered(s): return not _blank.search(letters(s))
GROUPS = {"homemaker": homemaker, "retired": retired, "lawyer": lawyer, "not_employed": not_employed}
