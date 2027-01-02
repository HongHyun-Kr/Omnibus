"""Build one self-contained HTML (content + images inlined) that opens by double-click.
Usage: python3 tools/build_standalone.py  ->  dist/omnibus-standalone.html"""
import json, base64, re, os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
site=os.path.join(root,'site')
html=open(os.path.join(site,'index.html'),encoding='utf8').read()
data=json.dumps(json.load(open(os.path.join(site,'content.json'),encoding='utf8')),ensure_ascii=False)
def inline(m):
    p=os.path.join(site,m.group(1))
    return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode() if os.path.exists(p) else m.group(0)
data=re.sub(r'(img/[\w\-.]+\.webp)',inline,data).replace('</','<\\/')
i=html.rfind('<script>')
out=html[:i]+'<script>window.__CONTENT__='+data+';</script>\n'+html[i:]
os.makedirs(os.path.join(root,'dist'),exist_ok=True)
open(os.path.join(root,'dist','omnibus-standalone.html'),'w',encoding='utf8').write(out)
print('dist/omnibus-standalone.html',round(len(out)/1e6,2),'MB')
