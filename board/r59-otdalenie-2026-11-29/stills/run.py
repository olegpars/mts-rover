# Запуск стиллов r59: python run.py codex | nb. Последовательно, журнал в <mode>/log.txt.
import json, pathlib, subprocess, sys, time, shutil, re, os
D = pathlib.Path(__file__).parent
mode = sys.argv[1]
cfg = json.loads((D / 'prompts.json').read_text(encoding='utf-8'))
refs, prompts = cfg['refs'], cfg['prompts']
only = sys.argv[2:] or list(prompts)
OUT = D / mode; OUT.mkdir(exist_ok=True)
log = open(OUT / 'log.txt', 'a', encoding='utf-8')
def L(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(map(str, a)); print(s, flush=True); log.write(s + '\n'); log.flush()
HOME = pathlib.Path(os.environ['USERPROFILE'])

def newest(root, pat, t0):
    fs = [p for p in root.rglob(pat) if p.stat().st_mtime > t0]
    return max(fs, key=lambda p: p.stat().st_mtime) if fs else None

for k in only:
    target = OUT / (k + ('.png' if mode == 'codex' else '.jpg'))
    if target.exists():
        L(k, 'уже есть'); continue
    t0 = time.time()
    if mode == 'codex':
        cwd = OUT / 'work' / k; cwd.mkdir(parents=True, exist_ok=True)
        p = (prompts[k] + " Size 1536x1024 landscape. You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure. "
             f"After generation, MOVE the file to {target.as_posix()} and print ONLY the absolute path on the final line.")
        cmd = ['node', os.path.join(os.environ['APPDATA'], 'npm', 'node_modules', '@openai', 'codex', 'bin', 'codex.js'), 'exec', '--skip-git-repo-check', '--sandbox', 'workspace-write', '-C', str(cwd),
               '--output-last-message', str(cwd / 'codex_final.txt')] + [f'--image={r}' for r in refs] + [p]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600)
            (cwd / 'stdout.txt').write_text((r.stdout or '') + '\n---\n' + (r.stderr or ''), encoding='utf-8')
        except subprocess.TimeoutExpired:
            L(k, 'таймаут 600 с')
        if not target.exists():
            f = newest(HOME / '.codex' / 'generated_images', '*.png', t0)
            if f: shutil.copy(f, target)
    else:
        p = (prompts[k] + " Pass these three files to the image generation tool as input/reference images (ImagePaths): "
             + ', '.join(refs) + ". AspectRatio 16:9. Generate exactly one image. Do NOT run any shell/terminal commands and do not try to save or move files.")
        cmd = ['D:/AI_main/tools/agy/bin/agy.exe', '--mode', 'accept-edits', '--output-format', 'json',
               '--add-dir', str(pathlib.Path(refs[0]).parent), '--add-dir', str(pathlib.Path(refs[1]).parent), '-p', p]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600)
            (OUT / (k + '.agy.json')).write_text((r.stdout or '') + '\n---\n' + (r.stderr or ''), encoding='utf-8')
            m = re.findall(r'[A-Za-z]:[\\/][^"\s]*?\.(?:png|jpg|jpeg|webp)', (r.stdout or '').replace('\\\\', '\\'))
            m = [x for x in m if 'brain' in x and pathlib.Path(x).exists()]
            if m:
                src = pathlib.Path(m[-1]); target = target.with_suffix(src.suffix); shutil.copy(src, target)
            if '429' in (r.stdout or '') + (r.stderr or '') or 'RESOURCE_EXHAUSTED' in (r.stdout or '') + (r.stderr or ''):
                L(k, '429 лимит Nano Banana - стоп серии'); break
        except subprocess.TimeoutExpired:
            L(k, 'таймаут 600 с')
        if not target.exists() and not list(OUT.glob(k + '.*g')):
            f = newest(HOME / '.gemini' / 'antigravity-cli' / 'brain', '*.*g', t0)
            if f and f.suffix.lower() in ('.png', '.jpg', '.jpeg'):
                target = target.with_suffix(f.suffix); shutil.copy(f, target)
    ok = target.exists() or bool(list(OUT.glob(k + '.p*g')) + list(OUT.glob(k + '.j*g')))
    L(k, 'OK' if ok else 'НЕТ ФАЙЛА', f'{time.time() - t0:.0f} с')
L('серия завершена')
