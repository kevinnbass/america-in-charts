# The Soros fund could cover Open Society's advocacy arm for 170 years

![A field of 173 equal blocks and a piece of one more. The first block is red: the $162 million that Open Society Action Fund spent in 2025. All blocks together are the $28 billion Soros fund. Ten blocks make a column, so a column is ten years; a red mark stands at 170 years.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

**Open Society Action Fund, the advocacy arm of George Soros's Open Society, spent $161,518,542 in 2025. The Soros fund has $28 billion. That is 173 times as much.** The card says 170, rounded down. It is a sum, not a plan.

## The sum

| What | Dollars | Where it stands |
| --- | ---: | --- |
| The Soros fund, Soros Fund Management | $28,000,000,000 | Financial Times, Dec. 30, 2026: "the $28bn fund", read in [the excerpt in this post on X](https://x.com/WallStreetApes/status/2138606122592338067) |
| Open Society Action Fund, everything it spent in 2025 | $161,518,542 | [Form 990 for 2025](https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11C.zip), Part I, line 18; file 202603199349303175_public.xml |
| Foundation to Promote Open Society, paid out for charitable purposes in 2025 | $651,929,463 | [Form 990-PF for 2025](https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11D.zip), Part I, line 26, column (d); file 202613189349100441_public.xml |
| Open Society Institute, paid out for charitable purposes in 2025 | $817,022,503 | [Form 990-PF for 2025](https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_11A.zip), Part I, line 26, column (d); file 202633189349101308_public.xml |

$28,000,000,000 / $161,518,542 = 173.4 years of the arm's spending in 2025. If "$28 billion" is rounded up from $27.5 billion, it is still 170.3.

[The same table as a file](tables/the_four_sums.tsv) · [every quotation](tables/quotations.tsv) · [addresses, days and file hashes](sources.tsv). The IRS addresses lead to large ZIP files; the file name says which return in it.

## What speaks against a big reading

1. **The $28 billion is no advocacy budget.** The fund "has managed money for various family entities as well as the Open Society Foundations", the Financial Times writes.
2. **With two of the foundations counted, it is 17 years and not 170.** They paid out $1,468,951,966 in 2025. Together with the arm that is $1,630,470,508 a year.
3. **No investment gains are counted, and no new gifts.** The sum holds the fund and the spending still.
4. **It is one year's spending.** Another year of the arm gives another number.

[All the limits](LIMITS.md).

## What the advocacy arm is

"Advocacy arm" is our word. The group's legal name is Open Society Policy Center Inc, and it does business as Open Society Action Fund. Its [website](https://www.opensocietyactionfund.org/) calls it a non-profit 501(c)(4) organization that "engages in advocacy aimed at influencing public policy on domestic and international issues". Of the $161,518,542 it spent in 2025, $157,745,235 was grants to others (Form 990, Part I, line 13).

## Check it

Python 3.11 or later and [two packages](build/requirements.txt); then `python3 -m playwright install chromium`. From this directory:

```sh
python3 -IB build/count.py --check
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```

The first adds up the table again, holds the page against it, draws the card again and compares every pixel. It ends with `count: PASS`. With the saved documents, `--papers FOLDER` also reads the sums out of the three tax returns and the quotations out of the saved pages. All documents were saved on December 31, 2026.
