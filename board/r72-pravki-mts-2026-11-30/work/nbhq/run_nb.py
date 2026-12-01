import subprocess, pathlib, re, shutil, os, time, sys
D = pathlib.Path(r'D:/AI_main/Artifacts/mts-rover/site/board/r72-pravki-mts-2026-11-30'); HOME = pathlib.Path(os.environ['USERPROFILE'])
n = sys.argv[1]; k = f'CITY-HQ-nb-{n}'
base = D / 'stills' / 'CITY-codex-2.png'
prompt = (D / 'prompts' / 'city-hq.txt').read_text(encoding='utf-8').strip()
p = (prompt + f" Pass this file to the image generation tool as the input image (ImagePaths) - it is the base image to edit: {base}. AspectRatio 16:9. Generate exactly one image at the highest available resolution. Do NOT run any shell/terminal commands and do not try to save or move files.")
t0 = time.time()
r = subprocess.run(['D:/AI_main/tools/agy/bin/agy.exe', '--mode', 'accept-edits', '--output-format', 'json', '--add-dir', str(D / 'stills'), '-p', p],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
out = (r.stdout or '') + '\n---\n' + (r.stderr or '')
(D / 'work' / 'nbhq' / (k + '.agy.json')).write_text(out, encoding='utf-8')
got = None
cid = re.search(r'"conversation_id":"([0-9a-f-]+)"', out)
if cid:
    bdir = HOME / '.gemini' / 'antigravity-cli' / 'brain' / cid.group(1)
    if bdir.exists():
        fs = [q for q in bdir.iterdir() if q.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp') and q.stat().st_mtime > t0]
        if fs: got = max(fs, key=lambda q: q.stat().st_mtime)
if got: shutil.copy(got, D / 'stills' / (k + got.suffix)); print(k, 'OK', got.suffix, f'{time.time()-t0:.0f} c')
else: print(k, 'НЕТ ФАЙЛА', '429' in out, out[:400])
