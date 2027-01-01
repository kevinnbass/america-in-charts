# Equinox's "Cancel Membership" button didn't cancel, and quitting Uber One took up to 32 actions, the FTC says

**From February 2021 to March 2023, a member of the Equinox gyms who pressed "Cancel Membership" in the app "was not actually allowed to cancel their membership", New York's Attorney General found. Equinox settled in May 2025 without admitting the findings. In court papers of December 2025 the Federal Trade Commission (FTC) and 21 states say that two taps were enough to join Uber One and that quitting in the last 48 hours before the next payment took as many as 32 actions. Uber disputes it.**

![Three pages to join Equinox on the website; to quit in the app, a passage of the settlement with the words "was not actually allowed to cancel their membership" marked](CARD.png)

## Five companies

| Company | Way in | Way out, as described | Who says so |
|---|---|---|---|
| Equinox gyms | 3 pages online | "Cancel Membership" in the app did not cancel. Front desk, mail or email, or a chat behind "Something Else" | New York Attorney General's finding, settled May 2025 without admitting it |
| Shutterstock | Free trial online | Turning off auto-renewal stopped only the second year. From about March 2020 a second link, "Cancel plan early", ended the trial | New York Attorney General's finding, settled December 2026 without admitting it |
| SiriusXM | Online, without an agent | An agent, and as many as 7 offers in a call | Court's ruling: broke the federal law on simple canceling; no fraud; affirmed November 2025 |
| Uber One | 2 taps at checkout | At least 12 actions, as many as 32 in the last 48 hours, then a wait | Allegation of the FTC, 21 states and the District of Columbia; Uber disputes it; open in December 2026 |
| Amazon Prime | not counted in these papers | 4 pages, 6 clicks, 15 options | Allegation of the FTC, settled September 2025; Amazon says it always followed the law |

The papers are of different kinds: a court's ruling, two settlements without an admission, and two lawsuits, one settled and one open. They describe different years and count in different units, so the five rows are not a ranking. The years and what has changed since stand in `tables/1_the_way_out_by_company.tsv`.

## Uber One

![Bars: 2 actions to join, at least 12 to quit, as many as 32 to quit in the last 48 hours](CARD_2.png)

| Path | Actions |
|---|---:|
| Join at checkout: check the box, press "Start saving" | 2 |
| Quit, the normal way, at least | 12 |
| Quit by the Help page in the last 48 hours, at least, then a wait | 14 |
| Quit in the last 48 hours through the app and then the Help page, as many as, then a wait | 32 |

The 2 is counted here from paragraphs 30 and 31 of the complaint: check the box at checkout, press "Start saving". The other numbers are the complaint's own. Actions are taps, scrolls and typing. Page 4 says "as many as 32 actions", page 36 "at least 32 actions" for the same path.

## Shutterstock: quit or stay

Two links stood in the account. "Turn auto renewal off" stopped only a second year. "Cancel plan early", there from about March 2020, ended the trial. Somebody who was past the trial paid a fee to quit the year. The Attorney General's example is a plan of $29 a month, against $49 for a plan without a yearly term:

| Month | Fee to quit, February 2021 to May 2024 | The rest of the year | Fee to quit since May 2024 |
|---:|---:|---:|---:|
| 1 | $20 | $319 | $159.50 |
| 2 | $40 | $290 | $145 |
| 3 | $60 | $261 | $130.50 |
| 4 | $80 | $232 | $116 |
| 5 | $100 | $203 | $101.50 |
| 6 | $120 | $174 | $87 |
| 7 | $140 | $145 | $72.50 |
| 8 | $160 | $116 | $58 |
| 9 | $180 | $87 | $43.50 |
| 10 | $200 | $58 | $29 |
| 11 | $220 | $29 | $14.50 |

The old fee was $20 for every month so far. From the eighth month on, it was more than the rest of the year. The new fee is half of what is left: lower late in the year, higher early in it. The fees for months 2 and 8 are the Attorney General's, the others follow from the rules given there.

## What it means
- **Turning off auto-renewal isn't always canceling.** It can end the next contract and leave the present one running.
- **A pause or a freeze isn't canceling.** The payments come back. At Equinox a freeze in the first year made that year longer.
- **Asking isn't the end of it.** Get the cancellation confirmed in writing, with the day on which the subscription ends. The Equinox settlement requires the company to send just that within 72 hours.

## What the other side says
- **Uber:** "Uber does not sign up or charge consumers without their consent, and cancellations can now be done anytime in-app and take most people 20 seconds or less." (April 2025)
- **SiriusXM** told the court that many customers who call to cancel are looking for a discount. Its training also told agents to be "fast, friendly, and efficient" with customers who simply don't want the service anymore.
- **Amazon:** "Amazon and our executives have always followed the law".
- **Equinox and Shutterstock** neither admit nor deny the findings.

## What speaks against a big reading
- SiriusXM won four of the five claims. The judge wrote of its way of canceling: "It may be frustrating, but it is not deceptive." It lost on one federal law, which asks for simple ways to stop a recurring charge.
- The Uber numbers are allegations. In April 2026 the judge threw out one claim, on delivery fees, and the states' own claims with leave to file them again. The rest went on, and the case was open on December 11, 2026.
- The ways out described here have been changed since, or the company says so. None of this describes a screen of today.
- Five companies that authorities picked are not all subscriptions. Nothing here says how often canceling fails.

More in `LIMITS.md`.

## Sources
- **Equinox:** https://ag.ny.gov/sites/default/files/settlements-agreements/equinox-group-llc-assurance-of-discontinuance-2025.pdf
- **Shutterstock:** https://ag.ny.gov/sites/default/files/settlements-agreements/shutterstock-inc-assurance-of-discontinuance-2026.pdf
- **SiriusXM, the ruling:** https://ag.ny.gov/sites/default/files/decisions/453325_2023_people_of_the_state_of_v_people_of_the_state_of_decision_order_on_188.pdf
- **Uber, the complaint:** https://ag.ny.gov/sites/default/files/court-filings/federal-trade-commission-et-al-complaint-2025_0.pdf
- **Uber, the judge's order:** https://www.govinfo.gov/content/pkg/USCOURTS-cand-4_25-cv-03477/pdf/USCOURTS-cand-4_25-cv-03477-7.pdf
- **Amazon, the settlement:** https://gizmodo.com/amazon-will-pay-up-2-5-billion-in-settlement-over-allegedly-tricking-people-into-prime-subscriptions-2000663768

All twelve papers with day and checksum: `sources.tsv`. Every passage used, word for word, with its page: `tables/4_what_the_papers_say.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/passages.tsv` and stops on any changed number. Save the papers under the names in `sources.tsv` and run `python3 build/count.py --check --papers FOLDER`: it compares the checksums and looks up every passage on its page (needs pdftotext). `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
