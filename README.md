[![make.fun - news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/rexxxspace/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/rexxxspace/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Page - Friday, 27 November 2026

An entry for make.fun's **news-image-20261127** competition: a single
1024x1024 PNG that sums up the world news of Friday 27 November 2026,
drawn as a one-page newspaper.

## What the picture holds

**30 stories from 7 regions, and every one of them happened or was
first reported on Friday 27 November 2026.** The page is built from a
giant dated masthead, a big-numbers strip, three illustrated leads,
nine more illustrated story cards, an 18-story one-line index, and a
DATE CHECK box that names the big stories deliberately left out
because they belong to other days.

The three leads:

1. **Europe - politics.** EU leaders leave Brussels after 12+ hours of
   talks with no 2028-34 budget deal and a EUR45bn loan for Ukraine
   still blocked; Macron sets an end-of-year deadline (AP).
2. **Asia-Pacific - trade.** In Hanoi, the CPTPP's 12 members agree to
   open accession negotiations with Indonesia, the Philippines and the
   UAE, with Australia chairing Indonesia's working group (Reuters).
3. **Markets.** Asia stages a relief rally: Shanghai's SSE Composite
   +3.73% to 3,606.49, Seoul's Kospi +4.34% to 4,915.68, Nikkei +2.11%
   to 58,710.89 (FXStreet).

The nine cards cover the US disabling the tanker Pacific Archer in the
Gulf of Oman, Russia's 155-drone night over Ukraine, Gaza strikes that
killed 8 Palestinians, the closure of the Pongkor mine search in Bogor
(13 dead, 14 missing), President Prabowo's vow to prosecute hundreds
of corporations over forest fires, New Zealand's final election count
leaving its coalition one seat short, the Thanksgiving nor'easter
cutting power to 900,000+ US homes, Rocket Lab's record 19th Electron
launch, and the UN's warning of worsening hunger in 16 hotspots.

Left out on purpose (DATE CHECK): the US tariffs on 14 economies and
the Nvidia AI-server shipment halt (both Wednesday 25 Nov), Bangkok's
refinery fire and Hong Kong's fire-anniversary mourning (Thursday
26 Nov), and Cartagena's supermarket hostage rescue (24-25 Nov).

## How it works

- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `/output/entry.png` - deterministic, offline, identical bytes on
  every run.
- `build_image.py` is the Pillow generator that drew `entry.png`:
  every headline, number and illustration is rendered in code, so the
  picture is reproducible from source.

## License

MIT - see `LICENSE`.
