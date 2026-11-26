import subprocess,pathlib,json,concurrent.futures as cf
D=pathlib.Path(__file__).parent; P='16a50e72-58d5-4e6d-b991-b364403081f4'; O=D/'out'; O.mkdir(exist_ok=True)
J={'A':('fe90167d-e1be-4a11-9613-96505c370b9f','cf035b37-e16f-447e-8c57-a114f17dc397'),
   'B':('868f6b90-39b0-40e0-ae76-b38472bb77cc','22245b3d-cb79-4b92-a225-baa5793b3499'),
   'C':('94da97e2-33f4-4061-b32b-f11331b6e1c6','e0bfb5fe-ec6c-4f03-9b95-9705baa07b89'),
   'D':('b9d7842f-0391-4c5c-9265-8a450a45960b','624e7caa-23f6-468a-b23d-ff9a919852cd')}
run=lambda a:subprocess.run(['dreamina-canvas']+a+['--project-id',P,'--format','json','--non-interactive'],capture_output=True,text=True,encoding='utf-8')
def go(k):
    s,r=J[k]; w=None
    for _ in range(4):
        w=run(['operation','wait',s,'--timeout','25m','--interval','15s'])
        if '"succeeded"' in w.stdout or '"failed"' in w.stdout or '"completed"' in w.stdout: break
    T=O/('tmp-'+k); T.mkdir(exist_ok=True)
    d=run(['resource','download',r,'-o',str(T)])
    f=list(T.glob('*.mp4'))
    if f: f[0].replace(O/f'mts-rolik-{k}.mp4')
    return k,bool(f),w.stdout[:500],d.stdout[:300]
with cf.ThreadPoolExecutor(4) as ex:
    for x in cf.as_completed([ex.submit(go,k) for k in J]): print(*x.result(),sep=' | ',flush=True)
