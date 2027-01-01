# After a TV ad, an advertiser can check if a phone went to a store: Vizio, 28 million opted-in devices

**With the setting Viewing Data on, a Vizio TV tells Vizio what is playing. Vizio's privacy policy of December 10, 2026 gives this example: an advertiser may identify another device on the TV's IP address and analyze whether a store was visited by a device with location tracking on, such as a smartphone, after the ad was viewed. Vizio's data company Inscape counts more than 28 million opted-in devices.**

![The passage of Vizio's privacy policy with the store visit marked in yellow, and the number 28 million+ devices opted in](CARD.png)

| What | Value | Paper |
|---|---|---|
| Devices opted in, active within the past 365 days | 28 million+ | Inscape, TV Market Trends Q2 2026 |
| The same number in a second paper | 28+ million | VIZIO Ads, Data & Analytics |
| Day of the policy | December 10, 2026 | VIZIO Privacy Policy |
| Walmart completed the purchase of Vizio | December 3, 2024 | Walmart |
| Share of Vizio's gross profit from the segment that is largely advertising | all of it, as Walmart wrote in December 2024 | Walmart |

## What it means
The devices in a home usually share one IP address, the address of its internet connection. The TV knows that an ad was played. A phone with location tracking on can show where it went. The shared address ties the two together.

The policy's words for the store are "a commercial location".

## Two settings, two ways out
![Viewing Data is turned off in the menu under All Settings, Privacy & Legal, Viewing Data; Activity Data by resetting the TV to factory settings and declining the consent](CARD_2.png)

| Setting | What it is | How to turn it off after setup |
|---|---|---|
| Viewing Data | what is playing on the screen | "All Settings > Privacy & Legal > Viewing Data"; on older TVs "All Settings > Admin & Privacy > Viewing Data" |
| Activity Data | settings, inputs, clicks | "resetting your TV to factory settings and declining the Activity Data consent" |

**On the TV, the store check rests on Viewing Data, and that has a plain switch.** Vizio's partners make the same kind of report from WatchFree+ Streaming Data: what somebody watches in Vizio's own streaming service WatchFree+ on a phone, on the web or on another maker's device. The TV's switch doesn't reach that. There the collection "is required to provide the service"; somebody who isn't signed in can stop the disclosure to third parties in the settings of WatchFree+, and for somebody signed in the data is paired with the account. The factory reset is for Activity Data alone. Turning Viewing Data off "will not affect device performance and will trigger deletion of historical Viewing Data logs for that device". A TV without Activity Data loses certain features.

## What the other side says
- "Viewing Data is not collected unless you turn it on during setup or in Settings."
- The reports are made "without connecting the information to any known person".
- Partners may not tie the data to a person unless they have a separate permission.
- "We do not collect precise geolocation through VIZIO OS Products or through VIZIO Services." The location comes from the phone's side.

## What speaks against a big reading
- It is an example in a policy. The policy doesn't say how often advertisers do it, or which ones.
- The 28 million are opted-in devices. They are not homes, not people, and not phones that were checked.
- A shared IP address doesn't show who watched the ad, who carried the phone or whether anything was bought.
- Vizio says that it doesn't use clicks on a chosen title for ads or recommendations unless Viewing Data is on, too.
- Walmart gets the viewing data for its own customer accounts only with a further consent. Some aggregate or pseudonymized data may reach it without one.

More in `LIMITS.md`.

## Sources
1. VIZIO Privacy Policy, updated December 10, 2026: https://www.vizio.com/en/terms/privacy-policy
2. Viewing Data Supplement to the VIZIO Privacy Policy, undated: https://www.vizio.com/en/terms/privacy-policy/viewing-data-privacy-policy
3. Walmart, "Walmart Completes Acquisition of VIZIO", December 3, 2024: https://corporate.walmart.com/news/2024/12/03/walmart-completes-acquisition-of-vizio
4. Inscape, "Report: Inscape TV Market Trends Q2 2026": https://www.inscape.tv/resources/insights/2026/report--inscape-tv-market-trends-q2-2026
5. VIZIO Ads, Data & Analytics: https://platformplus.vizio.com/data-analysis

Days and checksums: `sources.tsv`.

## How to check
- In the policy, go to "Summary Analytics and Reports" and read the example. The two ways out are under "Tell me more".
- `python3 build/count.py --check` makes the tables again from `sources/passages.tsv` and stops on any changed digit or word. With `policy=FILE` it also looks up each passage in a page that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).
