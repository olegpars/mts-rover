import subprocess,json
P='d5167987-18e1-4f65-9fb7-9e04b7d8fbd9'
refs=['04ef10ca-56a1-49ed-9286-3f8c2b46a646','999e9770-1854-49c5-b98e-27e3abf72f42','1dc3519d-cfbf-4db5-bd78-8111c31b3e6d','cf130554-82b7-44ad-bd8f-e6435bd8669b','cadf07b1-04a4-4687-8061-3637fd7cc092','cfb908ac-c204-437d-89d0-cc7c5fa12df9']
t=open('prompt-LD1.txt',encoding='utf-8').read()
cmd=['dreamina-canvas','--format','json','--non-interactive','node','create','video','--project-id',P,'--node-id','node_d1r81a0001','--title','LD1 lift+girl 150-335 lineart','--mode','m2v','--model','seedance_2.5','--ratio','16:9','--resolution','480p','--duration','8','--count','1','--prompt',t]
for r in refs: cmd+=['--ref','res:'+r]
o=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8'); print(o.returncode,o.stdout[:1500],o.stderr[:500])
