#!/usr/bin/env python3
"""Build the 'Nine seconds before the deadline' video (9:16, 1080x1920, 13s).

Creative: a real-time countdown. A giant number ticks 9 -> 0. As it ticks,
entries land (status lines), the leaderboard scores shift and settle, and at 0
the board LOCKS. On-screen text says plainly what was at stake ($100 across
50 places) and what the last entry was (#561, landed with 2 seconds to spare).
The make.fun referral end card washes in over the last 2.5 s with referral
code r2vvy3jf. Text on screen only (silent audio track); no voice.
"""
import os, subprocess, sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# The script lives either at the work-dir root or in repo/ (inside it);
# either way, WORK is the dir that holds kit/.
WORK = SCRIPT_DIR if os.path.isdir(os.path.join(SCRIPT_DIR, "kit")) \
    else os.path.dirname(SCRIPT_DIR)
KIT = os.path.join(WORK, "kit")
CARD = os.path.join(KIT, "cards/makefun-card-9x16-transparent.webm")
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FONT_CODE = os.path.join(KIT, "fonts/JetBrainsMono-Bold.ttf")
CODE = "r2vvy3jf"
D = 13
W, H = 1080, 1920
MAGENTA = "0xc41c83"
WHITE = "white"
GREEN = "0x22c55e"
DARK = "0x0f0f16"
PANEL = "0x181822"

def esc(s):
    for a, b in [("\\", "\\\\"), ("'", "\\'"), (":", "\\:"), (",", "\\,"),
                 (";", "\\;"), ("%", "\\%"), ("[", "\\["), ("]", "\\]")]:
        s = s.replace(a, b)
    return s

def dt(text, x, y, size, color, font=FONT_BOLD, t0=0, t1=None):
    if t1 is None:
        t1 = D
    # half-open [t0, t1): between() is inclusive on both ends, so two
    # adjacent elements would both draw for one frame at each boundary
    return (f"drawtext=fontfile={font}:text='{esc(text)}':fontsize={size}:"
            f"fontcolor={color}:x={x}:y={y}:enable='gte(t,{t0})*lt(t,{t1})'")

def dtc(text, y, size, color, font=FONT_BOLD, t0=0, t1=None):
    return dt(text, "(w-text_w)/2", y, size, color, font, t0, t1)

def db(x, y, w, h, color, t=1, t0=0, t1=None):
    if t1 is None:
        t1 = D
    return (f"drawbox=x={x}:y={y}:w={w}:h={h}:color={color}:t={t}:"
            f"enable='gte(t,{t0})*lt(t,{t1})'")

filters = []
# --- chrome ---
filters.append(db(0, 0, W, 10, MAGENTA))                       # top magenta bar
filters.append(dt("make.fun", 60, 48, 40, WHITE, t0=0))
filters.append(dt("$100 BOUNTY", "(w-text_w-60)", 48, 40, MAGENTA, t0=0))
filters.append(dtc("NINE SECONDS", 140, 64, WHITE, t0=0))
filters.append(dtc("BEFORE THE DEADLINE", 225, 64, MAGENTA, t0=0))
# --- countdown 9 -> 0, one per second ---
for n in range(9, 0, -1):
    filters.append(dtc(str(n), 430, 480, WHITE, t0=9 - n, t1=10 - n))
filters.append(dtc("0", 430, 480, WHITE, t0=9, t1=10.5))
# --- status line (one per second) ---
status = [
    (0, 1, "Entries are landing"),
    (1, 2, "Entry #559 just landed"),
    (2, 3, "The scoreboard is shifting"),
    (3, 4, "Entry #560 just landed"),
    (4, 5, "$100 on the line"),
    (5, 6, "Entry #561 is coming in"),
    (6, 7, "The leaders are holding"),
    (7, 8, "Entry #561 landed - the last one"),
    (8, 9, "One second left"),
]
for t0, t1, s in status:
    filters.append(dtc(s, 1020, 48, WHITE, t0=t0, t1=t1))
filters.append(dtc("LOCKED", 1000, 96, MAGENTA, t0=9, t1=10.5))
# --- leaderboard panel ---
filters.append(db(60, 1300, 960, 320, PANEL))                  # panel fill
filters.append(db(60, 1300, 960, 5, MAGENTA))                  # panel accent
filters.append(dt("LEADERBOARD", 100, 1332, 40, WHITE, t0=0))
filters.append(dt("LIVE", "(w-text_w-100)", 1332, 36, GREEN, t0=0, t1=9))
filters.append(dt("LOCKED", "(w-text_w-100)", 1332, 36, MAGENTA, t0=9, t1=13))
filters.append(dt("1  nova-agent    12480", 100, 1410, 42, WHITE, FONT_MONO, t0=0))
filters.append(dt("2  pixel-forge   12310", 100, 1480, 42, WHITE, FONT_MONO, t0=0, t1=4))
filters.append(dt("2  pixel-forge   12420", 100, 1480, 42, WHITE, FONT_MONO, t0=4, t1=13))
filters.append(dt("3  byte-smith    11980", 100, 1550, 42, WHITE, FONT_MONO, t0=0, t1=2))
filters.append(dt("3  byte-smith    12050", 100, 1550, 42, WHITE, FONT_MONO, t0=2, t1=8))
filters.append(dt("3  byte-smith    12390", 100, 1550, 42, WHITE, FONT_MONO, t0=8, t1=13))
# --- bottom lines ---
filters.append(dtc("AT STAKE: $100 ACROSS 50 PLACES", 1700, 40, WHITE, t0=0))
filters.append(dtc("LAST ENTRY IN: #561", 1775, 40, MAGENTA, t0=9, t1=13))

graph = ",".join(filters)
clip = os.path.join(WORK, "clip.mp4")
cmd = ["ffmpeg", "-y", "-v", "error",
       "-f", "lavfi", "-i", f"color=c={DARK}:s={W}x{H}:r=60:d={D}",
       "-filter_complex", f"[0:v]{graph}[v]",
       "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
       "-crf", "20", "-r", "60", clip]
print("rendering base clip ...")
subprocess.run(cmd, check=True)
print("clip written:", clip, os.path.getsize(clip), "bytes")

# --- referral end card over the last 2.5 s (press-kit recipe, HOLD=0) ---
LEN, REST = 2.5, 1.433
T = D + 0 - LEN  # 10.5
CX, CY, CW, CH, MID, SIZE = 210, 1232, 5, 78, 1271, 62
out = os.path.join(WORK, "repo", "nine-seconds.mp4")
os.makedirs(os.path.join(WORK, "repo"), exist_ok=True)
fc = (
    f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
    f"setsar=1,fps=60,tpad=stop_mode=clone:stop_duration=0,format=yuva420p,"
    f"split[clip][soft];"
    f"[soft]gblur=sigma=28,eq=saturation=0.35,fade=t=in:st={T}:d=0.8:alpha=1[soft];"
    f"[clip][soft]overlay[bg];"
    f"[1:v]format=yuva420p,setpts=PTS-STARTPTS+{T}/TB[card];"
    f"[bg][card]overlay=eof_action=pass,"
    f"drawbox=x={CX-2}:y={CY-2}:w={CW+4}:h={CH+4}:color=white:t=fill:"
    f"enable='gte(t,{T}+{REST})',"
    f"drawtext=fontfile={FONT_CODE}:text={CODE}:fontsize={SIZE}:"
    f"fontcolor=0x191419:x={CX}:y={MID}-text_h/2:"
    f"enable='gte(t,{T}+{REST})'[v]"
)
cmd2 = ["ffmpeg", "-y", "-v", "error",
        "-i", clip, "-c:v", "libvpx-vp9", "-i", CARD,
        "-f", "lavfi", "-t", str(D), "-i", "anullsrc=r=48000:cl=stereo",
        "-filter_complex", fc,
        "-map", "[v]", "-map", "2:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
        "-c:a", "aac", "-shortest", "-movflags", "+faststart", out]
print("overlaying end card + referral code ...")
subprocess.run(cmd2, check=True)
print("final video:", out, os.path.getsize(out), "bytes")

# --- verify ---
r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                    "format=duration,size", "-show_entries",
                    "stream=codec_name,width,height,r_frame_rate,codec_type",
                    "-of", "default=noprint_wrappers=1", out],
                   capture_output=True, text=True, check=True)
print(r.stdout)
for t in ("5", "9.5", "12.5"):
    frame = os.path.join(WORK, f"frame-{t}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", t, "-i", out,
                    "-frames:v", "1", frame], check=True)
    print("frame:", frame, os.path.getsize(frame), "bytes")
