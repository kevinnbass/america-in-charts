# A Grok 5 shooter takes under 1 MB. Call of Duty asks for 115 GB

**A user asked Grok 5 to build a shooter in the style of Doom. The whole game, Infernal Breach, is 870,336 bytes. It would fit on a floppy disk. Call of Duty asks for 115 GB of free space on a PC, about 132,000 times as much.**

![Two games drawn to one scale: a big square for the 115 GB that Call of Duty asks for, and a dot for the 0.87 MB of the game that Grok 5 built](CARD.png)

| Game | Size | Where it comes from |
|---|---:|---|
| Infernal Breach, built by Grok 5 | 870,336 bytes | every file that the page loads, added up, January 2, 2027 |
| Call of Duty | 115 GB | Steam, minimum requirements: "115 GB available space" |

The files of the game, as loaded and uncompressed:

| File | Bytes |
|---|---:|
| index.html | 2,211 |
| assets/index-Bx-XL9WC.js | 520,792 |
| assets/index-C2D62Zf-.css | 9,524 |
| assets/jobs-BoyZ7Nxe.js | 141,652 |
| assets/worker-BqstX8R_.js | 45,874 |
| assets/worker-CJ1JDln2.js | 150,283 |

The user, Derya Unutmaz, wrote: "4 missions, 9 weapons, 11 demons, and one Iron Tyrant to take down. What's crazy is that all of this is under 1 MB!"

## What speaks against a big reading

- The two games aren't alike. One is a big modern production with films, voices and large maps, the other a small game for the browser. Only the size is compared.
- Steam names the space that a PC should have free, not the exact size of the files.
- A person asked for the game and chose what it should be.

More in [LIMITS.md](LIMITS.md).

## How to check

`python3 build/count.py --check` adds the files again. `python3 build/draw.py CARD.png` draws the card (needs Pillow). By hand: open the game's page with the network list of a browser.

## Sources

1. The game: https://infernal-breach.apps.grok.bot/
2. Derya Unutmaz on X, January 2, 2027: https://x.com/DeryaTR_/status/2139376668238360666
3. Call of Duty on Steam: https://store.steampowered.com/app/1938090/Call_of_Duty/
