# Три версии 04.12 поверх v12 (../../v12-final). Рецепт надписи и руки - 1:1 из r76-sverka-os-2026-12-02/final-2026-12-02/_work/versii.py,
# только основа другая: вместо mezz-14s-4K-bez-nadpisi.mp4 - v12. Лёгкие копии - 1080p H.264 (в 02.12 были 4K H.264 15 Мбит/с).
# 1: без надписи = v12 побайтно (копия файла). 2: надпись Intro_Title (первая 1,0 с файла, 4K lanczos, держится последний кадр HOLD 2,0)
# с 12,208 до 14,0, звук копией. 3: 15 с - Intro_Copm_v2_alpha.mov с 1,0 с файла поверх ролика, ролик сдвинут на 1,0 с
# (первая секунда - первый кадр ролика под потоком), надпись с 13,208 до 15,0, звук adelay 1000 + apad, AAC 192k 48 кГц.
import subprocess, shutil, sys
D = 'D:/AI_main/Artifacts/mts-rover/site/board/r81-4k-shoty-2026-12-04/FINAL-4K-2026-12-04/'
M = D + '../v12-final/МТС 5G - 14 с 4K - v12 - логцентр LC3 4K.mp4'
FB = 'D:/AI_main/Artifacts/mts-rover/feedback-2026-11-27/'
TITLE, HAND = FB + 'Intro_Title.mov', FB + 'Intro_Copm_v2_alpha.mov'
W, H, T, HOLD = 3840, 2160, 12.208, 2.0
H265 = ['-c:v', 'libx265', '-crf', '16', '-preset', 'medium', '-tag:v', 'hvc1', '-pix_fmt', 'yuv420p', '-x265-params', 'log-level=error']
LITE = ['-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
        '-c:a', 'copy', '-movflags', '+faststart']
def title(t0, end): return (f'fps=24,scale={W}:{H}:flags=lanczos,format=yuva420p,tpad=stop_mode=clone:stop_duration={HOLD},'
                            f'setpts=PTS-STARTPTS+{t0}/TB[t];[b][t]overlay=0:0:eof_action=pass:enable=\'between(t,{t0},{end})\'[o]')
V = {
 'МТС 5G - 14 с 4K - с надписью': (['-i', M, '-t', '1.0', '-i', TITLE],
     '[0:v]format=yuv420p[b];[1:v]' + title(T, 14), ['-map', '[o]', '-map', '0:a', '-c:a', 'copy', '-t', '14']),
 'МТС 5G - 15 с 4K - с рукой и надписью': (['-i', M, '-ss', '1.0', '-i', HAND, '-t', '1.0', '-i', TITLE],
     '[0:v]tpad=start=24:start_mode=clone,format=yuv420p[b0];[1:v]fps=24,setpts=PTS-STARTPTS,format=yuva444p[h];'
     '[b0][h]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[b];[2:v]' + title(T + 1.0, 15) + ';[0:a]adelay=1000|1000,apad[a]',
     ['-map', '[o]', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', '15']),
}
only = sys.argv[1:]
def lite(src, name):
    out = D + name + ' (лёгкая 1080p).mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src] + LITE + [out], check=True); print(out)
n1 = 'МТС 5G - 14 с 4K - без надписи'
if not only or any(o in n1 for o in only):
    shutil.copyfile(M, D + n1 + '.mp4'); print(D + n1 + '.mp4'); lite(D + n1 + '.mp4', n1)
for name, (ins, fc, tail) in V.items():
    if only and not any(o in name for o in only): continue
    out = D + name + '.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc] + tail + H265 + ['-movflags', '+faststart', out], check=True)
    print(out); lite(out, name)
