# India's Emergency: 8.25 million people sterilized in one year, and the World Bank president's notes

**From April 1976 to March 1977, under a national emergency, 8.25 million people were sterilized in India, 6.2 million of them men. On November 6, 1976, police surrounded the village of Uttawar at 3 a.m. and took about 400 men away; from there, men were taken to clinics to be sterilized. On the same day, World Bank President Robert McNamara began a visit to India. His notes on it say: "At long last, India is moving to effectively address its population problem." Nothing shows that he knew of the village.**

![Two lines from Robert McNamara's typed notes, with the words "At long last" and "five million sterilizations" marked, above the events of November 6, 1976, in a village near Delhi](CARD.png)

## The emergency
In June 1975, a court ruled that Prime Minister Indira Gandhi had violated several technical provisions of India's election laws. On June 25 she declared a national emergency. Thousands were arrested, leading opposition figures among them, the press was censored, and strikes were declared illegal. Other troubles stood behind it, too: poor rains, expensive oil, high inflation.

Her 20-point program for the economy left family planning out. Her younger son, Sanjay Gandhi, made it a theme of his own some months later, and the intensive drive began in 1976 (Gwatkin, pp. 31 and 35).

## The numbers
| April 1976 to March 1977 | Millions | Percent |
|---|---:|---:|
| Men (vasectomy) | 6.20 | 75 |
| Women (tubectomy) | 2.05 | 25 |
| All | 8.25 | 100 |

![Bars of sterilizations in India in every year from 1956 to 1982: 2.67 million in 1975-76, 8.25 million in 1976-77, 0.95 million in 1977-78](CARD_2.png)

| April to March | Millions |
|---|---:|
| 1970-71 | 1.33 |
| 1971-72 | 2.19 |
| 1972-73 | 3.12 |
| 1973-74 | 0.94 |
| 1974-75 | 1.35 |
| 1975-76 | 2.67 |
| **1976-77** | **8.25** |
| 1977-78 | 0.95 |
| 1978-79 | 1.48 |
| 1979-80 | 1.78 |
| 1980-81 | 2.05 |
| 1981-82 | 2.79 |
| 1982-83 | 3.98 |

All years from 1956 on: `tables/1_sterilizations_by_year.tsv`. 1976-77 is the printed number. The other years are read off the line of a published chart, to about 0.02 million.

## The village
An Indian journalist's report, which Gwatkin calls closely in line with the later government inquiry, says that loudspeakers ordered the men, "all above 15", to assemble on the road at 3 a.m. "When they emerged, they found the whole village surrounded by the police." As the villagers told it, about 400 men were taken to nearby towns. Many had cases registered against them, and they were taken from there to clinics to be sterilized (Gwatkin, pp. 45-46).

## What the World Bank's papers say
The World Bank released the folder itself.

- **McNamara's notes, point 7:** "At long last, India is moving to effectively address its population problem."
- **Point 7b:** "There have been five million sterilizations in the past seven months."
- **Point 7f:** "The authorities believe that some form of pressure (sterilization laws, loss of government jobs, increase in the marriage age, compulsory abortion), will be required if they are to achieve their fertility objectives." That is his report of what India's authorities believed. It isn't a proposal of his.
- **His talk with the Prime Minister, November 10:** he named family planning among the four most important issues. "Considerable progress was being made in each. He complimented the Prime Minister on her personal leadership in the population area."
- **His talk with the health minister, November 11:** McNamara asked about compulsory sterilization and about pressure. The minister said that he had written to the states, "strongly urging that no coercion be employed and that any instances be severely punished. Nevertheless, a certain number of incidents were probably unavoidable."

## What it means in plain words
An emergency declared in a political crisis gave the government powers, and those powers were then used to lower the number of births. The president of the World Bank wrote the results down as a country at last dealing with its problem.

## What the other side says
- India's population was growing by about 2 percent a year, and the government saw poverty as the real enemy. Its policy of April 1976 opened with that.
- The health minister said that he was against coercion and that complaints were investigated.
- Sterilization was paid. Many took the payment and weren't forced.

## What speaks against a big reading
- **"8 million by force" would be false.** Gwatkin speaks of many thousands who were treated very badly by police and other authorities, and of millions more under strong indirect pressure.
- **Uttawar was an extreme case,** "not typical of Haryana, let alone India as a whole" (p. 46).
- **Nothing shows that McNamara knew of it.** His notes don't name it.
- **The Emergency began in June 1975.** Most of 1975-76 lies in it as well, and sterilizations had already nearly doubled in that year.
- **Sterilizations rose again later,** to about 4 million in 1982-83, without an emergency, and then mostly of women.
- **Other counts differ slightly.** A factsheet of the Indian government has 8.13 million for 1976-77 and 2.64 million for 1975-76.

More in `LIMITS.md`.

## Sources
1. Davidson R. Gwatkin, "Political Will and Family Planning: The Implications of India's Emergency Experience", Population and Development Review 5, no. 1, March 1979, pp. 29-59: https://warwick.ac.uk/fac/arts/scapvc/theatre/research/networksandcollaborations/jnu/colloquiumnov/archive/trina_banerjee/dwatkin_emergency-1.pdf
2. World Bank Group Archives, "Contacts with member countries: India - Correspondence 08", folder 1771080, PDF pp. 17-19, 21, 28-30, 55-58: https://thedocs.worldbank.org/en/doc/694201391199447554-0560011977/original/WorldBankGroupArchivesFolder1771080.pdf
3. Press Information Bureau, Government of India, "The Emergency in India", June 24, 2025: https://www.pib.gov.in/FactsheetDetails.aspx?Id=149224
4. Pramod Kumar Sur, "The Legacy of Authoritarianism in a Democracy", January 2022, figure A.2 on p. 43: https://preprints.apsanet.org/engage/api-gateway/apsa/assets/orp/resource/item/6201e5774e899e79ec467c16/original/the-legacy-of-authoritarianism-in-a-democracy.pdf

Addresses, days and checksums: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). The page of the notes is in `sources/`, as the World Bank scanned it.
