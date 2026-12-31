# Ten rivers do not cause 95% of the ocean's plastic

The ten worst carry less than a fifth of what rivers bring: 18% in the article by Our World in Data, 15.0% by adding up its own table of the 50 largest. The 95% comes from a study of 2017. A study of 2021 with 31,819 river mouths needs more than 1,000 rivers to reach 80%.

![400 squares for all the plastic that rivers bring into the sea: Philippines 36.4 percent, India 12.9, Malaysia, China and Indonesia 20.4, everybody else 30.3, America one square](CARD.png)

| Plastic from rivers into the ocean, 2021 study | Tons a year | Share |
|---|---:|---:|
| World | 979,458 | 100% |
| Asia | | 81.0% |
| Philippines | 356,371 | 36.4% |
| India | 126,513 | 12.9% |
| Malaysia | 73,098 | 7.5% |
| China | 70,707 | 7.2% |
| United States | 2,431 | 0.25% |
| The Pasig River, Manila | | 6.4% |

The Pasig's share is 25.9 times that of the United States. All countries: `tables/by_country.tsv`. Rivers: `tables/top_50_rivers.tsv`.

## Sources
- The claim: https://x.com/onlmaps/status/2101604136630338008
- Schmidt, Krauth and Wagner, 2017, abstract: https://doi.org/10.1021/acs.est.7b02368
- Meijer and others, 2021, abstract: https://doi.org/10.1126/sciadv.aaz5803
- Our World in Data, article: https://ourworldindata.org/ocean-plastics
- Tons by country: https://ourworldindata.org/grapher/plastic-waste-emitted-to-the-ocean
- Top 50 rivers: https://ourworldindata.org/grapher/plastics-top-rivers
- White House order on straws, February 10, 2025: https://www.whitehouse.gov/presidential-actions/2025/02/ending-procurement-and-forced-use-of-paper-straws/

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes both tables again from the saved files, works out the shares a second way and looks for the quotations. `python3 build/build.py` draws the card (needs Pillow).

## What speaks against a big reading
- Both studies are models, not measurements.
- The table says where plastic enters the sea, not who made or used it. Plastic shipped abroad counts where it ends up.
- **Rivers are a part of it.** Our World in Data puts plastic from marine sources such as fishing nets at 20 to 30%. A study of 2023 on floating plastic puts coasts at 39 to 42%, fishing at 45 to 48% and rivers at 12 to 13% ([Kaandorp and others](https://doi.org/10.1038/s41561-023-01216-0)).
- **The Pasig may be too high.** The authors write that their model "overestimates the plastic emissions for this river", against measurements from the end of an unusually dry season in 2019. Single rivers can be off by a factor of 4 to 10 ([page 6](https://edepot.wur.nl/547594)).
- **America's waste isn't only in its rivers.** For 2016 a study estimates 0.14 to 0.41 million tons dumped at home and 0.15 to 0.99 million tons badly handled in countries that took it for recycling ([Law and others](https://doi.org/10.1126/sciadv.abd0288)). That is waste at risk, not plastic in the sea. Our World in Data puts shipped waste of all rich countries at possibly up to 5% of ocean plastic ([article](https://ourworldindata.org/plastic-waste-trade)).
- **The study of 2017 spoke of rivers only.** Its institute added "riverine" to the [press release](https://www.ufz.de/index.php?en=36336&webc_pm=34/2017) "to avoid misinterpretations". One of its authors is also an author of the study of 2021. A correction to the study came out in January 2018; what it changes isn't shown here.

More: [LIMITS.md](LIMITS.md).
