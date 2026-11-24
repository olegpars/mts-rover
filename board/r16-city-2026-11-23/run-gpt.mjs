// Генерация ChatGPT-кадров r16 через Codex CLI (подписка). node run-gpt.mjs [параллельность]
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn } from 'node:child_process';
const here = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const jobs = JSON.parse(fs.readFileSync(path.join(here, 'jobs.json'), 'utf8')).filter(j => j.model === 'ChatGPT');
const par = +process.argv[2] || 4;
fs.mkdirSync(path.join(here, 'images'), { recursive: true });
const gen = path.join(os.homedir(), '.codex', 'generated_images');
function newest(dir) {
  if (!fs.existsSync(dir)) return null;
  const f = fs.readdirSync(dir).filter(x => /\.(png|jpe?g|webp)$/i.test(x)).map(x => path.join(dir, x));
  f.sort((a, b) => fs.statSync(b).mtimeMs - fs.statSync(a).mtimeMs);
  return f[0] || null;
}
function run(job) {
  return new Promise(res => {
    const out = path.join(here, 'images', job.id + '.png');
    if (fs.existsSync(out)) return res('skip');
    const wd = path.join(here, 'work', job.id); fs.mkdirSync(wd, { recursive: true });
    const refList = job.refs.map((r, i) => `image ${i + 1} = ${job.refnames[i]}`).join('; ');
    const prompt = `Use your built-in image generation tool exactly once to make one image from the attached reference images (${refList}). Generate a 16:9 landscape image. Image prompt:\n\n${job.prompt}\n\nDo not write code, do not draw it yourself. After it is generated, reply with one short line.`;
    const args = ['exec', '--json', '-m', 'gpt-6.1-sol', '--skip-git-repo-check', '--sandbox', 'workspace-write', '-C', wd, ...job.refs.flatMap(r => ['--image', r]), '-'];
    const log = fs.createWriteStream(path.join(wd, 'run.jsonl'));
    const p = spawn('"C:/Users/Super Oleg/AppData/Roaming/npm/codex.cmd"', args.map(a => /[ ;]/.test(a) ? '"' + a + '"' : a), { shell: true });
    let thread = null, buf = '';
    p.stdout.on('data', d => { log.write(d); buf += d; const m = buf.match(/"thread_id":"([^"]+)"/); if (m) thread = m[1]; });
    p.stderr.on('data', d => log.write(d));
    p.stdin.end(prompt);
    p.on('close', code => {
      log.end();
      const src = thread && newest(path.join(gen, thread));
      if (src) { fs.copyFileSync(src, out); res('ok ' + path.basename(src)); }
      else res('NO IMAGE code=' + code + ' thread=' + thread);
    });
  });
}
const q = [...jobs]; let active = 0;
await new Promise(done => {
  const next = () => {
    if (!q.length && !active) return done();
    while (active < par && q.length) {
      const j = q.shift(); active++;
      const t = Date.now();
      run(j).then(r => { console.log(new Date().toISOString().slice(11, 19), j.id, r, Math.round((Date.now() - t) / 1000) + 's'); active--; next(); });
    }
  };
  next();
});
console.log('done');
