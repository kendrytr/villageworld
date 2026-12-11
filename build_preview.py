from pathlib import Path
import base64,json,re
root=Path(__file__).resolve().parents[1]; out=root.parent/'The_Learning_Village_Play.html'
assets={p.stem:'data:image/svg+xml;base64,'+base64.b64encode(p.read_bytes()).decode() for p in (root/'assets').glob('*.svg')}
css=(root/'style.css').read_text()
for k,v in assets.items():css=css.replace('assets/'+k+'.svg',v)
js='\n'.join(re.sub(r'^import .*?;\s*','', (root/'src'/f).read_text(),flags=re.M).replace('export ','') for f in ['data.js','state.js','audio.js','main.js'])
# Inline dynamic and static asset URLs using the preloaded map. Templates retain their original quoting.
js=re.sub(r'assets/\$\{([^}]+)\}\.svg',r'${ASSET[\1]}',js)
for k in assets:js=js.replace('assets/'+k+'.svg','${ASSET['+json.dumps(k)+']}')
# Static strings in repeated image markup are single-quoted rather than template literals.
js=js.replace("()=>'<img src=\"${ASSET[\"apple\"]}\" alt=\"\">'",'()=>`<img src="${ASSET["apple"]}" alt="">`').replace("()=>'<img src=\"${ASSET[\"apple\"]}\" alt=\"Apple\">'",'()=>`<img src="${ASSET["apple"]}" alt="Apple">`')
# No SW in local preview.
js=re.sub(r"if\('serviceWorker'in navigator.*?;\n",'',js)
js='const ASSET='+json.dumps(assets)+';\n'+js
(root/'tests'/'preview-script.tmp.js').write_text(js)
html=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#304637"><title>The Learning Village</title><style>{css}</style></head><body><main id="app"></main><script>{js}</script></body></html>'
out.write_text(html)
print(out, out.stat().st_size)
