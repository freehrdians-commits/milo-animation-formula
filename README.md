[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/freehrdians-commits/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/freehrdians-commits/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

Entry for the [make.fun bounty "Scene-Locked: The Milo Animation Formula"](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) ($2).

`main.py` (Python standard library only, no network) writes the formula to
`/output/entry.txt` — a 955-character scene-locked workflow a studio could hand
to a model: a verbatim character lock for Milo the orange tabby, a prompt
template applied scene by scene from the first rainy street to the lantern's
glow, locked sound design (rain loop and the lantern's hum at fixed levels),
and a concrete tool chain with settings (Midjourney seed 77, Runway 24fps,
ElevenLabs narration, DaVinci teal-amber grade) plus a first-vs-last-frame
drift check.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
