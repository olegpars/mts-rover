# r70: стиллы девочки из кадров 480p r47 + реф подарка с линией крышки.
# python work/run.py codex|nb K1 [K2 ...] [--n 1]   (по r66/work/run.py; рефы: кадр 480p, затем подарок)
import json, pathlib, subprocess, sys, time, shutil, re, os
D = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
mode = args.pop(0)
n = '1'
if '--n' in args:
    i = args.index('--n'); n = args[i + 1]; del args[i:i + 2]
P = json.loads((D / 'work' / 'prompts.json').read_text(encoding='utf-8'))
GIFT_REF = str(D / 'refs' / 'GIFT-ROOM-OPEN-line-p3.jpg')
HOME = pathlib.Path(os.environ['USERPROFILE'])
def newest(root, pat, t0):
    fs = [p for p in root.rglob(pat) if p.is_file() and p.stat().st_mtime > t0]
    return max(fs, key=lambda p: p.stat().st_mtime) if fs else None
tag = 'codex' if mode == 'codex' else 'nb'
for scene in args:
    cfg = P[scene]
    refs = [str(D / cfg['src']), str(D / cfg['ref2']) if cfg.get('ref2') else GIFT_REF]
    prompt = cfg['prompt'].replace('{GIFT}', P['_gift'])
    k = f'{scene}-{tag}-{n}'
    log = open(D / 'work' / f'log-{k}.txt', 'a', encoding='utf-8')
    def L(*a):
        s = time.strftime('%H:%M:%S ') + ' '.join(map(str, a)); print(s, flush=True); log.write(s + '\n'); log.flush()
    if any(p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp') for p in (D / 'stills').glob(k + '.*')):
        L(k, 'уже есть'); continue
    t0 = time.time(); got = None
    if mode == 'codex':
        cwd = D / 'work' / 'codex' / k; cwd.mkdir(parents=True, exist_ok=True)
        tmp = cwd / 'out.png'
        p = (prompt + " Use the first attached image as the base image for an image edit (not a new picture); the second attached image is only the reference for the rover design. Output size 2048x1152 (16:9 landscape); if that size is not available use 1536x864 or the closest 16:9 landscape size. "
             "Do not post-process, crop, letterbox or composite the generated image. "
             "You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure. "
             f"After generation, copy the file to {tmp.as_posix()} and print ONLY the absolute path on the final line.")
        (cwd / 'prompt.txt').write_text(p, encoding='utf-8')
        cmd = ['node', os.path.join(os.environ['APPDATA'], 'npm', 'node_modules', '@openai', 'codex', 'bin', 'codex.js'), 'exec', '--skip-git-repo-check', '--sandbox', 'workspace-write', '-C', str(cwd),
               '--output-last-message', str(cwd / 'codex_final.txt')] + [f'--image={r}' for r in refs] + ['--', p]
        out = ''
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
            out = (r.stdout or '') + '\n---\n' + (r.stderr or '')
        except subprocess.TimeoutExpired:
            L(k, 'таймаут 900 с')
        (cwd / 'stdout.txt').write_text(out, encoding='utf-8')
        sid = re.search(r'session id:\s*([0-9a-f-]{20,})', out)
        if sid:
            sdir = HOME / '.codex' / 'generated_images' / sid.group(1)
            if sdir.exists(): got = newest(sdir, '*.png', t0)
        if got: shutil.copy(got, D / 'stills' / (k + '.png'))
        elif tmp.exists(): shutil.copy(tmp, D / 'stills' / (k + '.png')); L(k, 'взят out.png (сессия не найдена)')
    else:
        what = 'the rover' if 'ROVER' in refs[1] else 'the gift'
        p = (prompt + f" Pass these files to the image generation tool as the input images (ImagePaths), in this order - the first is the base image to edit, the second is only the reference for {what}: "
             + '; '.join(refs) + ". AspectRatio 16:9. Generate exactly one image at the highest available resolution. Do NOT run any shell/terminal commands and do not try to save or move files.")
        (D / 'work' / (k + '.prompt.txt')).write_text(p, encoding='utf-8')
        cmd = ['D:/AI_main/tools/agy/bin/agy.exe', '--mode', 'accept-edits', '--output-format', 'json',
               '--add-dir', str(D / 'src'), '--add-dir', str(D / 'refs'), '-p', p]
        out = ''
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
            out = (r.stdout or '') + '\n---\n' + (r.stderr or '')
        except subprocess.TimeoutExpired:
            L(k, 'таймаут 900 с')
        (D / 'work' / (k + '.agy.json')).write_text(out, encoding='utf-8')
        m = re.findall(r'[A-Za-z]:[\\/][^"\s]*?\.(?:png|jpg|jpeg|webp)', out.replace('\\\\', '\\'))
        m = [x for x in m if 'brain' in x and pathlib.Path(x).exists() and pathlib.Path(x).stat().st_mtime > t0]
        if m: got = pathlib.Path(m[-1])
        cid = re.search(r'"conversation_id":"([0-9a-f-]+)"', out)
        if not got and cid:  # путь с пробелом («Super Oleg») регулярка выше не ловит - берём из папки разговора
            bdir = HOME / '.gemini' / 'antigravity-cli' / 'brain' / cid.group(1)
            if bdir.exists():
                fs = [q for q in bdir.iterdir() if q.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp') and q.stat().st_mtime > t0]
                if fs: got = max(fs, key=lambda q: q.stat().st_mtime)
        if got: shutil.copy(got, D / 'stills' / (k + got.suffix))
        if '429' in out or 'RESOURCE_EXHAUSTED' in out:
            L(k, '429 лимит Nano Banana - стоп серии'); break
    have = [p for p in (D / 'stills').glob(k + '.*') if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp')]
    L(k, 'OK ' + have[0].name if have else 'НЕТ ФАЙЛА', f'{time.time() - t0:.0f} с')
