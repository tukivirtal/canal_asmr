"""Surreal ASMR Lab - video finisher (v2).

GET /api/norm?k=<token>&u1=<clip url>&t1=<label>[&u2=<clip url>&t2=<label> ...]
  Builds one vertical 1080x1920 MP4 from 1 to 4 Veo clips, in order:
  - trims each clip: skips a still start; when several clips are joined it
    also drops a still tail and keeps at most CLIP_MAX seconds of each. A
    single clip is kept to its last frame, because the reward is at the end
  - writes the fruit name in gold in the top-left corner of its clip
  - masters the audio to -14 LUFS, true peak -1.5 dB (two passes), the level
    most Shorts play at, so the cut does not sound weaker than the feed
  Response headers: X-Trim (seconds kept from each clip), X-Loudness (measured).

GET /api/norm?k=<token>&url=<clip url>
  Old single-clip mode: audio leveling only, picture untouched.
"""
import hmac
import json
import os
import subprocess
import tempfile
import urllib.request
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ALLOWED_HOST_SUFFIXES = (".aiquickdraw.com", ".kie.ai", ".redpandaai.co")
MAX_INPUT = 60 * 1024 * 1024
MAX_OUTPUT = 4_300_000  # Vercel response limit is 4.5 MB
MAX_CLIPS = 4
W, H, FPS = 1080, 1920, 24
S = W / 720  # label layout was designed at 720 px wide

# Trimming (motion = mean change of a 90x160 gray picture, 8 samples per second)
MW, MH, MFPS = 90, 160, 8
STILL = 1.2      # below this, nothing in the picture is moving
LEAD_MAX = 1.2   # never skip more than this at the start
TAIL_KEEP = 1.5  # seconds kept after the last movement
CLIP_MAX = 7.0   # seconds kept from each clip at most, when several are joined
CLIP_MIN = 4.5   # and at least

FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "fonts", "Cinzel-SemiBold.ttf")
GOLD = (232, 205, 150, 255)
AUDIO_PRE = ("highpass=f=60,"
             "acompressor=threshold=-24dB:ratio=2.5:attack=3:release=80:makeup=1")
LOUD = "I=-14:TP=-1.5:LRA=11"
LIMIT = "alimiter=limit=0.79:level=false"  # hard ceiling about -2 dBFS, so AAC never clips
AUDIO_FILTER = AUDIO_PRE + ",loudnorm=" + LOUD + "," + LIMIT  # single-clip legacy mode
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def host_allowed(url):
    p = urlparse(url)
    host = (p.hostname or "").lower()
    return p.scheme == "https" and any(
        host == s[1:] or host.endswith(s) for s in ALLOWED_HOST_SUFFIXES
    )


def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": "asmr-finisher/2.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read(MAX_INPUT + 1)
    if len(data) > MAX_INPUT:
        raise ValueError("video too large")
    with open(path, "wb") as f:
        f.write(data)


def ffmpeg(args, timeout=240):
    r = subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", *args],
                       capture_output=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode(errors="replace")[-500:])


def duration(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", path], capture_output=True)
    for line in r.stderr.decode(errors="replace").splitlines():
        line = line.strip()
        if line.startswith("Duration:"):
            h, m, s = line.split(",")[0].split()[1].split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 8.0


def motion_profile(path):
    """Change between consecutive low-res gray frames; value j is at (j+1)/MFPS s."""
    r = subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-i", path,
                        "-vf", f"fps={MFPS},scale={MW}:{MH},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True, timeout=90)
    raw, size = r.stdout, MW * MH
    frames = [raw[i * size:(i + 1) * size] for i in range(len(raw) // size)]
    prof = [sum(abs(a - b) for a, b in zip(frames[i], frames[i - 1])) / size
            for i in range(1, len(frames))]
    # light smoothing: one noisy sample should not decide anything
    return [sum(prof[max(0, i - 1):i + 2]) / len(prof[max(0, i - 1):i + 2])
            for i in range(len(prof))]


def trim_window(path, dur, whole=False):
    """(start, end) in seconds: skip a still start, drop a still tail.
    whole=True keeps everything after the start (single-clip Shorts)."""
    cap = dur if whole else CLIP_MAX
    try:
        prof = motion_profile(path)
    except Exception:
        prof = []
    if len(prof) < 4:
        return 0.0, round(min(dur, cap), 2)
    times = [(j + 1) / MFPS for j in range(len(prof))]
    start = 0.0
    for t, m in list(zip(times, prof))[1:]:  # skip the very first sample
        if m >= STILL:
            start = max(0.0, t - 0.4)
            break
    start = min(start, LEAD_MAX)
    moving = [t for t, m in zip(times, prof) if m >= STILL]
    end = min(dur, moving[-1] + TAIL_KEEP) if moving and not whole else dur
    end = min(end, start + cap)
    if end - start < CLIP_MIN:
        end = min(dur, start + CLIP_MIN)
        start = max(0.0, min(start, end - CLIP_MIN))
    return round(start, 2), round(end, 2)


def label_png(text, path):
    """Full-frame transparent PNG: spaced gold capitals, soft shadow, hairline."""
    text = " ".join(text.upper().split())[:24]
    font = ImageFont.truetype(FONT, int(34 * S))
    spacing = 5 * S
    widths = [font.getlength(ch) for ch in text]
    text_w = int(sum(widths) + spacing * max(len(text) - 1, 0))
    x0, y0 = int(56 * S), int(150 * S)

    def draw_text(draw, color, dx=0, dy=0):
        x = x0 + dx
        for ch, w in zip(text, widths):
            draw.text((x, y0 + dy), ch, font=font, fill=color)
            x += w + spacing

    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text(ImageDraw.Draw(shadow), (0, 0, 0, 200), 0, int(2 * S))
    shadow = shadow.filter(ImageFilter.GaussianBlur(4 * S))
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.alpha_composite(shadow)
    d = ImageDraw.Draw(img)
    draw_text(d, GOLD)
    line_y = y0 + int(52 * S)
    d.line([(x0, line_y), (x0 + min(text_w, int(90 * S)), line_y)], fill=GOLD,
           width=max(2, int(2 * S)))
    img.save(path)


def audio_chain(windows):
    """Audio part of the graph: trimmed clips joined into [am]."""
    parts = []
    for i, (a, b) in enumerate(windows):
        L = b - a
        parts.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,"
                     f"aformat=channel_layouts=stereo,"
                     f"afade=t=out:st={max(L - 0.12, 0):.2f}:d=0.12[a{i}]")
    return parts


def measure_loudness(clips, windows):
    """First loudnorm pass on exactly the audio that will be published."""
    args = []
    for c in clips:
        args += ["-i", c]
    n = len(clips)
    parts = audio_chain(windows)
    parts.append("".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[am]")
    parts.append(f"[am]{AUDIO_PRE},loudnorm={LOUD}:print_format=json[ao]")
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", *args,
                        "-filter_complex", ";".join(parts), "-map", "[ao]",
                        "-f", "null", "-"], capture_output=True, timeout=120)
    txt = r.stderr.decode(errors="replace")
    m = json.loads(txt[txt.rfind("{"):txt.rfind("}") + 1])
    for k in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset"):
        float(m[k])  # raises if the measurement is missing or not a number
    return m


def build(clips, labels, d):
    """clips: local mp4 paths; labels: names (may be empty).
    Returns (output path, windows, loudness measurement or None)."""
    n = len(clips)
    windows = [trim_window(c, duration(c) or 8.0, whole=(n == 1)) for c in clips]
    try:
        m = measure_loudness(clips, windows)
        loud = (f"loudnorm={LOUD}:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
                f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
                f":offset={m['target_offset']}:linear=true")
    except Exception:
        m, loud = None, "loudnorm=" + LOUD

    args, parts = [], []
    for c in clips:
        args += ["-i", c]
    label_idx = {}
    for i, t in enumerate(labels):
        if t:
            p = os.path.join(d, f"l{i}.png")
            label_png(t, p)
            label_idx[i] = n + len(label_idx)
            args += ["-loop", "1", "-framerate", str(FPS), "-t", "10", "-i", p]
    for i, (a, b) in enumerate(windows):
        parts.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,"
                     f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
                     f"crop={W}:{H},unsharp=5:5:0.4:5:5:0,setsar=1,fps={FPS},"
                     f"format=yuv420p[b{i}]")
        if i in label_idx:
            parts.append(f"[{label_idx[i]}:v]format=rgba,fade=in:st=0.3:d=0.6:alpha=1[l{i}]")
            parts.append(f"[b{i}][l{i}]overlay=0:0:eof_action=pass,format=yuv420p[v{i}]")
        else:
            parts.append(f"[b{i}]null[v{i}]")
    parts += audio_chain(windows)
    parts.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][ac]")
    parts.append(f"[ac]{AUDIO_PRE},{loud},aresample=48000,{LIMIT}[a]")
    graph = ";".join(parts)

    total = sum(b - a for a, b in windows) or CLIP_MAX * n
    out = os.path.join(d, "out.mp4")
    factor = 0.93
    for _ in range(3):
        vbit = int((MAX_OUTPUT * 8 / total - 160_000) * factor)
        ffmpeg([*args, "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high",
                "-b:v", str(vbit), "-maxrate", str(int(vbit * 1.3)),
                "-bufsize", str(vbit * 2), "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                "-movflags", "+faststart", out])
        if os.path.getsize(out) <= MAX_OUTPUT:
            break
        factor *= 0.8
    return out, windows, m


def single(src, d):
    out = os.path.join(d, "out.mp4")
    base = ["-i", src]
    tail = ["-af", AUDIO_FILTER, "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", out]
    ffmpeg([*base, "-c:v", "copy", *tail])
    if os.path.getsize(out) > MAX_OUTPUT:
        ffmpeg([*base, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                "-maxrate", "3500k", "-bufsize", "7000k", "-pix_fmt", "yuv420p", *tail])
    return out


class handler(BaseHTTPRequestHandler):
    def _fail(self, code, msg):
        body = msg.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        token = os.environ.get("NORM_TOKEN", "")
        given = (q.get("k") or [""])[0]
        if not token or not hmac.compare_digest(given, token):
            return self._fail(403, "forbidden")

        urls, labels = [], []
        for i in range(1, MAX_CLIPS + 1):
            u = (q.get(f"u{i}") or [""])[0]
            if u:
                urls.append(u)
                labels.append((q.get(f"t{i}") or [""])[0])
        legacy = (q.get("url") or [""])[0]
        if not urls and not legacy:
            return self._fail(400, "no video url")
        for u in urls or [legacy]:
            if not host_allowed(u):
                return self._fail(400, "url not allowed")

        extra = {}
        try:
            with tempfile.TemporaryDirectory() as d:
                if urls:
                    paths = []
                    for i, u in enumerate(urls):
                        p = os.path.join(d, f"c{i}.mp4")
                        download(u, p)
                        paths.append(p)
                    out, windows, m = build(paths, labels, d)
                    extra["X-Trim"] = ",".join(f"{a:.2f}-{b:.2f}" for a, b in windows)
                    if m:
                        extra["X-Loudness"] = f"{m['input_i']} LUFS in"
                else:
                    p = os.path.join(d, "in.mp4")
                    download(legacy, p)
                    out = single(p, d)
                with open(out, "rb") as f:
                    data = f.read()
        except Exception as e:  # report the reason to Make
            return self._fail(502, "processing failed: " + str(e)[:400])
        if len(data) > 4_450_000:
            return self._fail(502, "output too large")
        self.send_response(200)
        self.send_header("Content-Type", "video/mp4")
        self.send_header("Content-Disposition", 'attachment; filename="video.mp4"')
        self.send_header("Content-Length", str(len(data)))
        for k, v in extra.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)
