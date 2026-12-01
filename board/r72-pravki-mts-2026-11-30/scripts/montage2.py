# r72 montage2: ниша и финал - один перегенерированный ролик (склейка внутри на 2,54 с). Иначе как montage.py.
# r72: монтаж 14 с - вчерашний оригинал без интро и аутро. Надпись (только для проверки) - 12,0-14,0 = 13-15 в 15-с серии агентства.
# python scripts/montage.py <имя> <город> <въезд> <финал> [--title]   файлы в out/ (или путь)
import subprocess, sys, pathlib
D = pathlib.Path(__file__).parent.parent; B = D.parent
name, gorod, vezd, final = sys.argv[1:5]; title = '--title' in sys.argv
F = lambda x: pathlib.Path(x) if pathlib.Path(x).is_absolute() else D / 'out' / x
# (файл, вход, длина) - сумма 14,0; входы - env IN_GOROD, IN_VEZD, IN_FINAL; длины - LEN_LC, LEN_GOROD, LEN_VEZD, LEN_FINAL
import os
SEG = [
 (B / 'r68-openart-1080-2026-11-29/out/G1-logcentr-1080p-openart.mp4', float(os.environ.get('IN_LC', 0.4)), float(os.environ.get('LEN_LC', 3.2))),    # логцентр 0-3,2
 (F(gorod), float(os.environ.get('IN_GOROD', 0.2)), float(os.environ.get('LEN_GOROD', 2.3))),                            # город 3,2-5,5
 (F(vezd), float(os.environ.get('IN_VEZD', 1.5)), float(os.environ.get('LEN_VEZD', 2.0))),                              # въезд 5,5-7,5
 (F(final), float(os.environ.get('IN_FINAL', 1.242)), float(os.environ.get('LEN_FINAL', 6.5))),                        # ниша + финал одним роликом 7,5-14,0
]
TITLE = B.parent.parent / 'feedback-2026-11-27/Intro_Title.mov'
args, fc = [], []
for i, (f, ss, t) in enumerate(SEG):
    args += ['-ss', str(ss), '-t', str(t), '-i', str(f)]
if title: args += ['-t', '1.0', '-i', str(TITLE)]
for i, (f, ss, t) in enumerate(SEG):
    fc.append(f'[{i}:v]fps=24,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p,trim=duration={t},setpts=PTS-STARTPTS[v{i}]')
fc.append(''.join(f'[v{i}]' for i in range(len(SEG))) + f'concat=n={len(SEG)}:v=1:a=0[base]')
# звук: логцентр без дорожки -> вчерашняя дорожка 14 с с того же места; остальное - родной звук куска; вход 0,05 с, выход 0,1 с
AUD = B / 'final-2026-11-29/zvuk/dorozhka-14s.wav'
na = len(SEG) + (1 if title else 0); aud = []
for i, (fl, ss, t) in enumerate(SEG):
    if i == 0: args += ['-ss', str(ss), '-t', str(t), '-i', str(AUD)]; src = f'{na}:a'; na += 1
    else: src = f'{i}:a'
    fc.append(f'[{src}]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={t},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={t-0.1:.2f}:d=0.1[a{i}]')
    aud.append(f'[a{i}]')
fc.append(''.join(aud) + f'concat=n={len(SEG)}:v=0:a=1,volume=4.5dB[aout]')
out = 'base'
if title:
    n = len(SEG)
    fc.append(f'[{n}:v]fps=24,format=yuva420p,tpad=stop_mode=clone:stop_duration=1.0,setpts=PTS-STARTPTS+12/TB[t]')
    fc.append("[base][t]overlay=0:0:eof_action=pass:enable='between(t,12,14)'[o]"); out = 'o'
o = D / 'out' / f'{name}.mp4'
cmd = ['ffmpeg', '-loglevel', 'error', '-y'] + args + ['-filter_complex', ';'.join(fc), '-map', f'[{out}]', '-map', '[aout]', '-t', '14', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
       '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', str(o)]
subprocess.run(cmd, check=True); print(o)
