# Facebook told Biden's White House a true story was "still problematic"

**On March 12, 2021, Facebook explained to the White House how it handled posts about Covid vaccines. Its own meeting notes list eight kinds of posts. One is "True but shocking stories". Facebook's example is a doctor who dies three days after getting the vaccine. The notes say that such a story "is true, but still problematic", and give the response: "don't recommend". On July 16, 2021, Facebook's summary of a meeting with the Surgeon General's staff says that it had "substantially demoted borderline COVID information, even if it is not false".**

![Facebook's meeting notes of March 12, 2021, with the words "is true, but still problematic" and "don't recommend" marked in yellow](CARD.png)

## The papers, in order

| Day | Who to whom | Exact words | Page |
| --- | --- | --- | ---: |
| March 12, 2021 | Facebook's notes of its talk with the White House | "True but shocking stories – here we get into mainstream news content – e.g. doctor dies 3 days after getting COVID vaccine – may be a barrier, is true, but still problematic – appropriate response – don't recommend, when people come across – inform them about vaccine safety, etc." | 162 |
| March 21, 2021 | Facebook to the White House, e-mail | "You also asked us about our levers for reducing virality of vaccine hesitancy content." | 226 |
| March 21, 2021 | the same e-mail | "we have been focused on reducing the virality of content discouraging vaccines that does not contain actionable misinformation. This is often-true content, which we allow at the post level because experts have advised us that it is important for people to be able to discuss both their personal experiences and concerns about the vaccine, but it can be framed as sensation, alarmist, or shocking. We'll remove these Groups, Pages, and Accounts when they are disproportionately promoting this sensationalized content." | 226 |
| March 22, 2021 | a White House official to Facebook, e-mail | "If you're downranking sensational stuff – great – but I want to know how effective you've seen that be from a market research perspective." | 225 |
| July 16, 2021 | Facebook's summary of a meeting with the Surgeon General's staff | "We also explained that we have [...] (D) substantially demoted borderline COVID information, even if it is not false in order to promote responsible actions to address the threat of COVID" | 526 |
| January 7, 2025 | Meta, Facebook's owner, on its website | "We also demote too much content that our systems predict might violate our standards." | web page |

The pages are the printed ones of the House Judiciary Committee's staff report. All thirteen passages are in `tables/1_who_said_what.tsv`. Pictures of the lines as printed are in `sources/`.

![Four more papers of 2021 and 2025, with "often-true content", "great", "even if it is not false" and "We also demote too much content" marked](CARD_2.png)

## The eight kinds of posts

| | Kind | What the notes say to do |
| ---: | --- | --- |
| 1 | Outright health misinfo | "we remove this" |
| 2 | Sensational/alarmist vaccine content | "we limit in search, **don't recommend**, reduce distro" |
| 3 | Promoting vaccine refusal/encouraging alternative remedies | the note breaks off |
| 4 | **True but shocking stories** | "**don't recommend**, when people come across – inform them about vaccine safety, etc." |
| 5 | Objections/skepticism discourse | "approach is largely inform – identify large entities that collect this content and **don't recommend**" |
| 6 | Personal choice/belief | nothing written |
| 7 | Concerns about the institutions or vaccine development process | nothing written |
| 8 | Other vaccination and debates | "experts tell us that we shouldn't intervene" |

Three of the eight carry the words "don't recommend". Only the first kind is removed.

## What it means in plain words

- **"Don't recommend"** means that Facebook doesn't suggest the post to people. It stays up, and somebody who comes across it gets information about vaccine safety.
- **"Demoted"** and "downranking" mean that a post is shown lower in the feed.
- **"Borderline"** is Facebook's word for posts close to its rules that don't break them.
- **"A barrier"** is a barrier to vaccination. The same notes open with "barriers to vaccination content and how our interventions can encourage people to get vaccine".

So being true did not protect a post. What counted was what it might do to somebody's decision to get vaccinated.

## What the other side says

- **Facebook: posts stayed up.** The e-mail of March 21 says that Facebook allows such posts because experts had advised that people must be able to talk about their experiences and worries.
- **Facebook: this was its own policy.** In the notes of March 12 it explains rules that it already had. The papers on this page hold no order from the White House for this kind of post. The e-mail of March 21 does answer a White House question on how Facebook reduces the spread of such posts.
- **The White House official** wrote in the same answer of March 22, 2021: "this is not to play gotcha. It is to get a sense of what you are doing to manage this."
- **Meta, June 16, 2023:** "Our Covid-19 misinformation rules will no longer be in effect globally as the global public health emergency declaration that triggered those rules has been lifted." Countries with an emergency of their own were excepted.
- **Meta, January 7, 2025:** it wrote that it wanted to undo "the mission creep that has made our rules too restrictive and too prone to over-enforcement", and that it was getting rid of most demotions of posts that its systems only predict might break a rule.

## The Supreme Court

In Murthy v. Missouri, June 26, 2024, two States and five people had sued over the government's contacts with the platforms. The Court decided that they had no standing, which means no right to bring this request: "We begin—and end—with standing" (p. 56). It said that it lacked jurisdiction "to reach the merits of the dispute". So it did not decide if the contacts were lawful.

On the record it wrote both things (p. 60): the platforms "had independent incentives to moderate content and often exercised their own judgment", and "the Government defendants played a role in at least some of the platforms' moderation choices".

## What speaks against a big reading

- **These are notes, not a recording.** They give what Facebook's product policy lead said in short form.
- **The doctor is an example.** The notes name no person and no post. They say that the story is true; they don't say what the doctor died of.
- **No number.** The papers don't say how many true posts were held back or how many people didn't see them.
- **The July words are in a summary for Facebook's own staff.** The draft of the e-mail to the Surgeon General's staff, in the same document, speaks of "other false claims" that Facebook shows to fewer people (p. 525).
- **The White House's "great" is about "sensational stuff".** It isn't about true posts as such.
- **Meta's statement of 2025 doesn't name Covid.** It is about its rules in general.
- **The papers were chosen.** The committee's majority printed them in a report that argues the White House coerced the companies.

More in `LIMITS.md`.

## Sources

1. House Judiciary Committee and its Select Subcommittee on the Weaponization of the Federal Government, "The Censorship-Industrial Complex", staff report with exhibits, May 1, 2024, printed pp. 162, 224-226, 525-526 (the PDF counts one more): https://judiciary.house.gov/sites/evo-subsites/republicans-judiciary.house.gov/files/evo-media-document/Censorship-Industrial-Complex-WH-Report_Appendix.pdf
2. Meta, "More Speech and Fewer Mistakes", January 7, 2025: https://about.fb.com/news/2025/01/meta-more-speech-fewer-mistakes/
3. Meta, statement of July 26, 2022, with the update of June 16, 2023: https://about.fb.com/news/2022/07/oversight-board-advise-covid-19-misinformation-measures/
4. Supreme Court, Murthy v. Missouri, 603 U.S. 43, June 26, 2024: https://www.supremecourt.gov/opinions/23pdf/603us1r49_q8l1.pdf

## How to check

- `python3 build/count.py --check` makes both tables again, counts the kinds and the days, and stops on one changed character.
- `python3 build/count.py --check house=FILE.pdf meta=FILE.html` also looks up the passages in the originals that you saved yourself. Pages 225 and 226 are pictures in the PDF: compare them with the pictures in `sources/`.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sha256sum -c MANIFEST.sha256` checks every file.
