import json,subprocess,re,pathlib
D=pathlib.Path(__file__).parent; P='16a50e72-58d5-4e6d-b991-b364403081f4'; M={}
for f in sorted((D/'upload').glob('*.jpg')):
    o=subprocess.run(['dreamina-canvas','resource','upload','--file',str(f),'--project-id',P,'--format','json','--non-interactive'],capture_output=True,text=True,encoding='utf-8').stdout
    m=re.search(r'"resourceId":\s*"([0-9a-f-]+)"',o)
    print(f.stem, m.group(1) if m else o[:400])
    if m: M[f.stem]=m.group(1)
(D/'res.json').write_text(json.dumps(M,indent=1))
