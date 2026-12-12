import json
css=open("scene.css").read()
js=open("clay.js").read()+"\n"+open("scenes.js").read().rstrip().removesuffix("})();")+"\n"+open("scenes2.js").read()+"\n})();"
open("allscenes.js","w").write(js)
TALK=[['Curiosity','What did AI do this week that surprised you?'],['Trust','When AI gives you an answer, how do you check it?'],['Fairness','Could an AI be unfair without anyone meaning it to be? How?']]
names=['talk','kit','taxi','year','words','river','screens','spark','islands']
figs="".join(f'<h2>{n}</h2><figure class="scene" data-scene="{n}"><div class="stage"><canvas></canvas><div class="labels"></div></div><div class="sc-ui"></div></figure>' for n in names)
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{{margin:0;font:16px/1.6 system-ui;color:#1c1e26}}.w{{max-width:760px;margin:0 auto;padding:16px}}{css}</style></head><body><div class="w">{figs}</div>
<script>window.TALK={json.dumps(TALK)};{js}
document.querySelectorAll('.scene').forEach(f=>{{try{{SCN[f.dataset.scene](f)}}catch(e){{console.error(f.dataset.scene+': '+e.message);f.classList.add('nogl')}}}});</script></body></html>'''
open("test_all.html","w").write(html)
