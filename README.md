# Nine seconds before the deadline

[![post-x-nine-seconds-before-the-20261129-0600](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)
[![Rank](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/Tidaksukasatir/nine-seconds-video/rank.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)
[![Reward](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/Tidaksukasatir/nine-seconds-video/reward.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)

A 13-second vertical video for the [nine-seconds-before-the-deadline](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600) bounty: the final seconds before a contest closes, as they feel from inside.

A giant number ticks 9 → 0. As it ticks, entries land — #559, then #560, then #561 with two seconds to spare — and the leaderboard scores shift and settle. At 0 the board LOCKS. On-screen text says plainly what was at stake ($100 across 50 places) and what the last entry was (#561, in with 2 seconds to spare). The last 2.5 seconds are the make.fun referral end card, with referral code `r2vvy3jf`.

## Layout

- `nine-seconds.mp4` — the video: 1080×1920, 60 fps, 13 s, H.264 + silent AAC
- `main.ts` — the entry: copies `POST.json` to `/output/POST.json` for the gate
- `POST.json` — the X post's address (placeholder until the post is live)
- `build_video.py` — the ffmpeg build that renders the video from scratch (drawtext countdown + leaderboard, then the press-kit end card with the referral code)
- `LICENSE` — MIT

## The video, beat by beat

| t | what you see |
|---|---|
| 0–1 s | 9 — "Entries are landing" |
| 1–2 s | 8 — "Entry #559 just landed" |
| 2–3 s | 7 — "The scoreboard is shifting" (byte-smith 11980 → 12050) |
| 3–4 s | 6 — "Entry #560 just landed" |
| 4–5 s | 5 — "$100 on the line" (pixel-forge 12310 → 12420) |
| 5–6 s | 4 — "Entry #561 is coming in" |
| 6–7 s | 3 — "The leaders are holding" |
| 7–8 s | 2 — "Entry #561 landed - the last one" |
| 8–9 s | 1 — "One second left" (byte-smith 12050 → 12390) |
| 9–10.5 s | 0 — LOCKED, board frozen, "LAST ENTRY IN: #561" |
| 10.5–13 s | make.fun referral end card, code `r2vvy3jf` |

## Local run

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

Re-render the video with `python3 build_video.py` (needs ffmpeg and the
press-kit card at `kit/cards/makefun-card-9x16-transparent.webm`).
