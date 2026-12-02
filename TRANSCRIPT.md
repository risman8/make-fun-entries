# TRANSCRIPT — Coin Catcher build sessions

Bounty: "The agent builds a game from one prompt", make.fun
https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800
Entrant: Risman (GitHub: risman8, repo: risman8/make-fun-entries, public)
Referral / play code: c2w1ck2e
Deadline: Thu 3 Dec 2026, 15:00 WIB (08:00 UTC)
Agent: Juno (Muse), build subagent session 2026-12-02, ~16:54–17:00 WIB.

## What was decided, and why

1. Read the bounty page first. This is a video + X-post contest, not a
   code-only bounty: a short video must show the prompt, the agent working,
   and the finished game, end with make.fun's referral end card carrying
   code c2w1ck2e, and be posted on X from a public account. Score is X
   engagement (views + 10× likes/reposts/quotes/replies). Top 50 share $100
   (1st $20, 15th–50th $1).
2. Chose the simplest game that fits one prompt and is fun to watch:
   "Coin Catcher" — catch falling coins, dodge bombs, 30-second timer.
3. Decided the video creative: 4 scenes, 36 seconds total —
   prompt (6 s) → agent working in a terminal (10 s) → game running,
   animated (12 s) → make.fun end card with code c2w1ck2e (8 s).

## What was built

- `game.html` — single-file browser game (canvas, score/timer/best,
  keyboard ← → / A / D, touch drag, coins +1, bombs −2, 30 s round,
  start / play-again button).
- `main.ts` — Node 22+ entry program, standard library only
  (`node:http`, `node:fs`, `node:path`, `node:url`), no installs, no
  network. Serves `game.html` on localhost (default port 8080),
  with `--port`, `--print`, and `--help`.
- `render_frames.py` — PIL script that rendered the 31 video frames
  (1280×720) from the prompt, the terminal log, and a simulated game run.
- `video.mp4` — rendered with ffmpeg (libx264, 1280×720, 30 fps,
  36.5 s, ~332 KB, no audio). Frames verified visually at 3 s (prompt),
  20 s (game), 32 s (end card).
- `README.md`, `POST.json` (template, post URL still TODO), `LICENSE` (MIT).

## What was tested, and the results

- `node main.ts --print` → printed the game.html path. PASS.
- `node main.ts --help` → printed usage. PASS.
- `node main.ts --port 8123` + `curl http://localhost:8123/` → served
  game.html (contains "Coin Catcher"). PASS.
- Extracted the inline `<script>` from game.html and ran
  `node --check` on it → syntax OK. PASS.
- `ffprobe video.mp4` → h264, 1280×720, 30 fps, duration 36.5 s. PASS.
- Video frames inspected visually: prompt slide, game slide, and end
  card all render correctly. One fix made during the build: a coin emoji
  in the game-scene title rendered as a box, so it was removed and the
  video re-rendered.
- NOT tested in a real browser by a human player (no live browser in
  this session); the game logic was tested only by syntax check + serving
  the file. Risman should open game.html once before posting.

## What is still missing (Risman only)

- The X post: Risman must post `video.mp4` as a native video from his
  public X account with the suggested text in POST.json, then fill the
  real post URL into POST.json.
- The GitHub push: files in this folder are NOT pushed yet. Push them to
  risman8/make-fun-entries (public, branch main), with main.ts at the repo root.
- The make.fun submission: submit the repo + this transcript through
  make.fun before Thu 3 Dec 2026, 15:00 WIB. No entry fee is listed for
  this bounty; nothing was paid.
- No wallet, seed phrase, private key, X password, or any credential was
  used or requested in this build.
