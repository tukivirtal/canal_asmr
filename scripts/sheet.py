"""Contact sheet (16 frames, every 0.5 s) + audio level + jumps for each clip.
Usage: python3 -I sheet.py clip1.mp4 [clip2.mp4 ...]"""
import subprocess, sys, os
import numpy as np
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for path in sys.argv[1:]:
    base = os.path.splitext(path)[0]
    tiles = []
    inputs, filt = [], []
    total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                  '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip() or 8)
    for k in range(16):
        t = min(0.25 + 0.5 * k, total - 0.2)  # the last tile must still have a frame
        inputs += ['-ss', f'{t:.2f}', '-i', path]
        filt.append(f"[{k}:v]trim=end_frame=1,setpts=PTS-STARTPTS,scale=270:480,"
                    f"drawtext=fontfile={FONT}:text='{t:.2f}s':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.5[f{k}]")
    rows = []
    for r in range(4):
        filt.append(''.join(f'[f{4*r+c}]' for c in range(4)) + f'hstack=inputs=4[r{r}]')
    filt.append('[r0][r1][r2][r3]vstack=inputs=4[out]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(filt),
                    '-map', '[out]', '-frames:v', '1', '-q:v', '3', base + '_sheet.jpg'], check=True)
    # audio
    e = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    lines = [l.strip() for l in e.splitlines() if l.strip().startswith(('I:', 'Peak:'))]
    # motion at 24 fps
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'fps=24,scale=90:160,format=gray',
                        '-f', 'rawvideo', '-'], capture_output=True)
    f = np.frombuffer(r.stdout, np.uint8).reshape(-1, 160, 90).astype(np.float32)
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    per_half = [round(float(d[int(i*12):int(i*12+12)].mean()), 2) for i in range(len(d)//12)]
    big = [(round((j+1)/24, 2), round(float(v), 1)) for j, v in enumerate(d) if v > 3 * np.median(d) and v > 6]
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                         capture_output=True, text=True).stdout.strip()
    print(os.path.basename(path), 'dur', dur, '|', ' '.join(lines[-2:]))
    print('  motion per 0.5 s:', per_half)
    print('  big jumps:', big[:10])
