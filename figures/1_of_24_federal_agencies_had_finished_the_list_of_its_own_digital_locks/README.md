# 1 of 24 big federal agencies had finished the list of its own digital locks

![Three rows of 24 squares: 1 filled for the list, 0 for the bill, 0 for the tests. Below, a line with four dates from 2016 to 2032.](CARD.png)

[The card in words](ALT.txt) · [What speaks against it](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

**The government says that it has urged everybody for more than a decade to move to new digital locks. When its own auditors looked, 1 of 24 big agencies had finished the list of its own.** The lists were due by May 4, 2023. The audit ended in September 2025, two years and four months later.

**What the locks are:** public-key cryptography, the math that two computers use to agree on a secret key, and to prove who they are. The new locks are called post-quantum cryptography. Other encryption isn't meant here.

## What the auditors found

| Step | Finished | Partly | Minimally | Not at all | Agencies |
| --- | ---: | ---: | ---: | ---: | ---: |
| The list of the most important systems with old locks | 1 | 21 | 1 | 1 | 24 |
| What the move will cost | 0 | 21 | 0 | 3 | 24 |
| Tests of the new locks | 0 | 1 | 0 | 23 | 24 |

The audit is GAO-27-108740 of the Government Accountability Office, public since October 6, 2026. The table follows two reports on it, [Cybersecurity Dive](https://www.cybersecuritydive.com/news/government-quantum-encryption-migration-gao/832377/) and [PostQuantum.com](https://postquantum.com/security-pqc/us-cryptographic-inventory-audit/); the split into partly, minimally and not at all is from the second. Neither names the agency that finished.

## The dates

| When | What | Paper |
| --- | --- | --- |
| April 2016 | The standards agency NIST: "we must begin now to prepare our information security systems to be able to resist quantum computing" | [NISTIR 8105](https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf) |
| May 2022 | The goal is 2035 | [National Security Memorandum 10](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2022/05/04/national-security-memorandum-on-promoting-united-states-leadership-in-quantum-computing-while-mitigating-risks-to-vulnerable-cryptographic-systems/) |
| Nov. 18, 2022 | The lists are ordered, "By May 4, 2023, and annually thereafter". The reason: "encrypted data can be recorded now and later decrypted by operators of a future CRQC", a quantum computer that is strong enough | [M-23-02](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf) |
| September 2025 | The audit ends | [PostQuantum.com](https://postquantum.com/security-pqc/us-cryptographic-inventory-audit/) |
| June 22, 2026 | The President's order moves the most important systems up to the end of 2030 (agreeing on keys) and 2031 (signatures) | [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) |
| June 24, 2026 | The plan for it. The last phase is "Full Migration – 2035". The quantum computer "is not yet known to exist" | [M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) |
| Dec. 30, 2026 | The standards agency NIST: "After December 31, 2032: quantum-vulnerable public-key algorithms are planned to be generally disallowed". Its new dates replace the ones in NIST IR 8547, the report that the plan of June 24 told agencies to follow | [NIST](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition) |
| Dec. 30, 2026 | Five agencies: discoveries "by U.S. frontier SI labs have revealed novel findings that pose a risk to some traditional public key cryptography" | [Joint statement](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography) |

## Count it again

`python3 build/count.py` checks the tables against this page and the card in words. With `--papers FOLDER` it also looks for every quotation in the saved papers. The exact words are in [tables/quotations.tsv](tables/quotations.tsv), for and against. Addresses and check sums: [sources.tsv](sources.tsv).
