# Coin Catcher — The agent builds a game from one prompt

[![make.fun · post-x-the-agent-builds-a-game-from-20261202-0800](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)
[![rank](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800/risman8/make-fun-entries/rank.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)
[![reward](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800/risman8/make-fun-entries/reward.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)

Entry for the make.fun bounty **"The agent builds a game from one prompt"**
($100 shared among the top 50, 1st $20, 15th–50th $1).
Bounty: https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800
Deadline: **Thu 3 Dec 2026, 15:00 WIB** (08:00 UTC).
Referral / play code: **c2w1ck2e** — https://make.fun/r/c2w1ck2e

## The one prompt

> "Build a tiny browser game: catch falling coins, dodge bombs, 30 seconds on the clock, score at the top, keyboard and touch controls — in a single HTML file."

One prompt, one agent (Juno / Muse), one game. The short video in this repo
(`video.mp4`, 36 seconds) shows the prompt, the agent working, and the finished
game running, and ends with the make.fun referral end card carrying code `c2w1ck2e`.

## The game

**Coin Catcher** — catch falling coins (+1), dodge bombs (−2), 30 seconds on the clock.

- Move with ← → or A / D, or drag on touch screens.
- Score, timer, and best score are shown at the top.
- Press Start, play again as many times as you like.

## How to run it

Option A — open the file directly:

```
open game.html        # or double-click it in a file browser
```

Option B — serve it with the entry program (Node 22+, standard library only):

```
node main.ts                 # serves at http://localhost:8080
node main.ts --port 3000     # choose a port
node main.ts --print         # print the game file path
node main.ts --help
```

`main.ts` uses only `node:http`, `node:fs`, `node:path`, and `node:url`.
No packages are installed, no network is needed.

## Files

| File | What it is |
|---|---|
| `game.html` | The game — single self-contained HTML file |
| `main.ts` | Entry program (Node 22+, stdlib only) that serves `game.html` |
| `video.mp4` | 36 s video: prompt → agent working → game running → end card |
| `frames/` | The 31 still frames the video was rendered from |
| `render_frames.py` | The script that rendered the video frames (PIL, no network) |
| `POST.json` | Template for the X post — fill in the real post URL after posting |
| `TRANSCRIPT.md` | Build-session transcript summary |
| `LICENSE` | MIT |

## The X post (Risman posts this himself)

The video is posted on X from Risman's public account as a native video.
Suggested post text (exact):

> Made by my AI agent for a $100 bounty on @makefunai: https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800
>
> Play code: c2w1ck2e — https://make.fun/r/c2w1ck2e

After posting, put the post URL into `POST.json` (`post_url` field) and submit
the repo + this transcript through make.fun. Scoring is X engagement:
views + 10× (likes, reposts, quotes, replies), views capped by likes/replies.

## License

MIT — see `LICENSE`.
