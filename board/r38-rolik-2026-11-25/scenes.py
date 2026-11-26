# Режет каждый ролик по найденным склейкам на 5 сцен и пишет список отбора.
import subprocess,pathlib,json
O=pathlib.Path(__file__).parent/'out'; S=O/'sceny'; S.mkdir(exist_ok=True)
CUTS={'A':[1.6333,4.0833,5.55,6.9167],'B':[1.6333,3.8833,5.55,6.8833],'C':[1.6333,4.1333,5.55,6.9167],'D':[1.55,4.1333,5.55,6.8833],
      'D2-1':[1.6333,4.1333,5.55,6.9167],'D2-2':[1.55,4.1333,5.55,6.9167],'V1-1':[1.55,3.8,5.25,6.9167],'V1-2':[1.6333,4.1333,5.55,6.9167]}
NAMES=['1. Логцентр, общий план','2. Логцентр, погрузка и взлёт','3. Город','4. Заезд в дом','5. Квартира']
batches=[{'title':n,'note':'Отметь «Берём» у одного ролика','items':[]} for n in NAMES]
for v,c in CUTS.items():
    t=[0]+c+[10.05]
    for i in range(5):
        f=S/f'{v}-{i+1}.mp4'
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(t[i]+0.02),'-to',str(t[i+1]-0.02),'-i',str(O/f'mts-rolik-{v}.mp4'),'-c:v','libx264','-crf','16','-preset','fast','-c:a','aac',str(f)],check=True)
        batches[i]['items'].append({'code':f'{v} · {i+1}','file':str(f).replace('\\','/'),'note':f'из ролика {v}'})
p=pathlib.Path('D:/AI_main/Artifacts/mts-rover/otbor-2026-11-25/sceny.json')
json.dump({'title':'МТС: какую сцену из какого ролика','batches':batches},open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',len(list(S.glob('*.mp4'))))
