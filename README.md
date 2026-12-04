# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/bayu-okto/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/bayu-okto/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One 1024x1024 newspaper front page — "THE WORLD TODAY" — summing up
Thursday 3 December 2026 in six stories: an oil tanker hits a sea mine in
the Strait of Hormuz; a Russian strike hits a Kyiv shopping mall; Nvidia's
Jensen Huang admits its AI chips are being smuggled to China; Houthi
missile debris hits a Riyadh office tower; Nepal declares 3,915 flood
missing dead; and Bitcoin sinks to a two-year low. Every fact was checked
against same-day reporting (see SOURCES below). The image is drawn entirely
in code by `render.py` — no photographs, no copied artwork.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and checks the gate
limits on the way: PNG by its first bytes, at most 1 MiB, at most
1024x1024, every chunk present with a valid CRC. Re-render the image with
`python3 render.py` (needs Pillow and the Liberation fonts).

## SOURCES

Six main stories, all events of (or first reported on) 3 December 2026:

1. **Strait of Hormuz** — Iran's Revolutionary Guards navy said an oil
   tanker exploded and caught fire after hitting a sea mine while leaving
   the Strait of Hormuz by a route Tehran calls unauthorised; Brent fell
   2.5% on the day. Reuters, 3 Dec 2026.
2. **Kyiv** — A Russian strike on a shopping mall in Kyiv's Obolon
   district killed at least four people, Mayor Vitali Klitschko said, on a
   third straight day of attacks on the capital. Reuters, 3 Dec 2026.
3. **Washington** — Nvidia CEO Jensen Huang told the Senate Banking
   Committee he believes computers carrying Nvidia's AI chips are being
   smuggled to China, after a bipartisan grilling over his affair with a
   woman suspected of spying for Beijing. Reuters / Wall Street Journal /
   USA Today, 3 Dec 2026.
4. **Riyadh** — Debris from an intercepted Houthi cruise missile fell on
   an office tower in Riyadh's Olaya district, injuring four people (two
   Saudis, two Egyptians). Saudi Civil Defence via Al Jazeera / QNA,
   3 Dec 2026.
5. **Kathmandu** — Nepal declared dead 3,915 people missing since the
   26 August glacier floods, the country's worst disaster since the 2015
   earthquake. Reuters / AP, 3 Dec 2026.
6. **Crypto** — Bitcoin fell toward $51,000, its lowest since August 2024,
   after the NSA and Big Tech warned that AI advances threaten today's
   encryption; no attack on Bitcoin's cryptography was shown. CoinDesk /
   Wall Street Journal, 3 Dec 2026.

The day in brief: Trump calls the Nobel committee "highly political" as
its chair is ousted (CNN / USA Today); Germany summons Russia's envoy
over damage to its Kyiv embassy (Just Security Early Edition); Gaza
peacekeepers to deploy up to 500 troops within 60 days from Rafah
(Reuters); Denmark and France sign a nuclear-deterrence cooperation pact
(Just Security); Israel's PM-elect Gadi Eisenkot is back on track to
unseat Netanyahu (Just Security); winter storms flood Gaza shelters, over
20,000 tents damaged (Open Chronicle).

---

<sub>Entered on [make.fun](https://make.fun/?ref=1v6q8dxq&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
