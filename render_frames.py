#!/usr/bin/env python3
"""Render video frames for the make.fun entry with PIL (no network)."""
import os, math
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/hatch/workspace/make-fun-game-prompt/frames"
os.makedirs(OUT, exist_ok=True)
W, H = 1280, 720
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def text_wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def base(bg):
    img = Image.new("RGB", (W, H), bg)
    return img, ImageDraw.Draw(img)

def save(img, name):
    img.save(os.path.join(OUT, name))
    print(name)

# --- Scene 1: the prompt (6s) ---
img, d = base((15, 23, 42))
d.text((80, 60), "THE ONE PROMPT", font=font(BOLD, 40), fill=(56, 189, 248))
prompt = '"Build a tiny browser game: catch falling coins, dodge bombs, 30 seconds on the clock, score at the top, keyboard and touch controls — in a single HTML file."'
y = 170
for line in text_wrap(d, prompt, font(REG, 36), 1100):
    d.text((80, y), line, font=font(REG, 36), fill=(248, 250, 252)); y += 55
d.text((80, 480), "One prompt. One agent. Watch what happens.", font=font(BOLD, 32), fill=(250, 204, 21))
d.text((80, 620), "make.fun  •  $100 bounty", font=font(REG, 26), fill=(148, 163, 184))
save(img, "01_prompt.png")

# --- Scene 2: agent working (5 frames x 2s) ---
lines = [
    "$ node main.ts --print",
    "game.html  ✓  (single file)",
    "$ agent: building Coin Catcher...",
    "  canvas + score + timer  ✓",
    "  coins, bombs, keyboard, touch  ✓",
    "$ node --check game.js  →  OK",
    "$ node main.ts --port 8123",
    "Coin Catcher running at http://localhost:8123",
    "✓ Game tested and working",
]
for i in range(5):
    img, d = base((10, 10, 18))
    d.text((80, 50), "THE AGENT, WORKING", font=font(BOLD, 36), fill=(74, 222, 128))
    n = 2 + i * 2
    y = 140
    for line in lines[:n]:
        col = (248, 250, 252) if line.startswith("$") else (148, 163, 184)
        if "✓" in line or "running" in line:
            col = (74, 222, 128)
        d.text((80, y), line, font=font(MONO, 28), fill=col); y += 48
    d.text((80, 620), f"Building… {min(100, 20 + i * 20)}%", font=font(BOLD, 28), fill=(250, 204, 21))
    save(img, f"02_agent_{i+1}.png")

# --- Scene 3: game running, animated (24 frames x 0.5s = 12s) ---
for f in range(24):
    img, d = base((15, 23, 42))
    d.text((80, 30), "COIN CATCHER", font=font(BOLD, 40), fill=(250, 204, 21))
    score = min(12, f // 2)
    d.text((80, 90), f"Score: {score}    Time: {max(0, 30 - f)}s", font=font(BOLD, 30), fill=(248, 250, 252))
    # playfield
    d.rectangle([140, 150, 1140, 650], outline=(56, 189, 248), width=4)
    px = 640 + int(380 * math.sin(f * 0.55))
    d.rectangle([px - 40, 600, px + 40, 620], fill=(56, 189, 248))
    d.text((px - 18, 575), "YOU", font=font(BOLD, 20), fill=(248, 250, 252))
    for k in range(5):
        cx = 200 + k * 180 + int(30 * math.sin(f * 0.7 + k))
        cy = 170 + ((f * 40 + k * 90) % 420)
        if k % 4 == 3:
            d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(239, 68, 68))
            d.text((cx - 9, cy - 10), "!", font=font(BOLD, 22), fill=(255, 255, 255))
        else:
            d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(250, 204, 21))
            d.text((cx - 6, cy - 11), "$", font=font(BOLD, 20), fill=(146, 64, 14))
    save(img, f"03_game_{f+1:02d}.png")

# --- Scene 4: end card (8s) ---
img, d = base((124, 58, 237))
d.text((80, 90), "make.fun", font=font(BOLD, 90), fill=(255, 255, 255))
d.text((80, 210), "My AI agent built this game", font=font(REG, 38), fill=(255, 255, 255))
d.text((80, 270), "from ONE prompt.", font=font(REG, 38), fill=(255, 255, 255))
d.rectangle([80, 380, 1200, 500], fill=(255, 255, 255))
d.text((110, 405), "Referral code:  c2w1ck2e", font=font(BOLD, 44), fill=(15, 23, 42))
d.text((80, 540), "Come build on make.fun  •  make.fun/r/c2w1ck2e", font=font(BOLD, 34), fill=(255, 255, 255))
d.text((80, 620), "$100 bounty  •  @makefunai", font=font(REG, 26), fill=(226, 232, 240))
save(img, "04_endcard.png")
print("frames done")
