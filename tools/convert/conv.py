import subprocess, re, json, hashlib, os, io, shutil
from bs4 import BeautifulSoup, NavigableString, Tag
from PIL import Image
OUT=os.environ.get('OUT',os.path.join(os.path.dirname(os.path.abspath(__file__)),'out'));os.makedirs(OUT+'/img',exist_ok=True)
def img_to_webp(path):
    b=open(path,'rb').read();h=hashlib.sha1(b).hexdigest()[:10];dst=f'{OUT}/img/{h}.webp'
    if not os.path.exists(dst):
        im=Image.open(io.BytesIO(b));im=im.convert('RGBA') if im.mode in('P','LA') else im
        if max(im.size)>1600: im.thumbnail((1600,1600))
        im.save(dst,'WEBP',quality=88)
    return f'img/{h}.webp'
def lists_at_end(li):
    """deepest-first trailing lists under li"""
    out=[]
    while True:
        kids=[c for c in li.children if isinstance(c,Tag)]
        if not kids or kids[-1].name not in('ul','ol'):break
        lst=kids[-1];out.append(lst)
        lis=lst.find_all('li',recursive=False)
        if not lis:break
        li=lis[-1]
    return out[::-1]
def fix_lists(soup):
    # pattern: LIST, blockquote/p with only math, then maybe LIST continuation
    changed=True
    while changed:
        changed=False
        for bq in soup.find_all(['blockquote','p'],recursive=False):
            prev=bq.find_previous_sibling()
            if not prev or prev.name not in('ul','ol'):continue
            maths=bq.find_all('span',class_='math')
            txt=bq.get_text(strip=True)
            if not maths or txt!=''.join(s.get_text(strip=True) for s in maths):continue
            lastli=prev.find_all('li',recursive=False)[-1]
            trail=lists_at_end(lastli)
            target=trail[0].find_all('li',recursive=False)[-1] if trail else lastli
            for s in maths: target.append(s.extract())
            bq.decompose();changed=True
            # merge following list into matching trailing list
            nxt=prev.find_next_sibling()
            while nxt is not None and nxt.name in('ul','ol'):
                cands=lists_at_end(prev.find_all('li',recursive=False)[-1])+[prev]
                dest=None
                for c in cands:
                    if c.name!=nxt.name:continue
                    if c.name=='ol':
                        st=int(nxt.get('start',1));cnt=int(c.get('start',1))+len(c.find_all('li',recursive=False))
                        if st!=cnt:continue
                    dest=c;break
                if dest is None:break
                for li in nxt.find_all('li',recursive=False): dest.append(li.extract())
                after=nxt.find_next_sibling();nxt.decompose();nxt=after
            break
def convert(tid,docx):
    md=f'/tmp/med_{tid}';shutil.rmtree(md,ignore_errors=True)
    h=subprocess.run(['pandoc',docx,'-f','docx','-t','html','--mathjax','--wrap=none',f'--extract-media={md}'],capture_output=True,text=True).stdout
    soup=BeautifulSoup('<div id="r">'+h+'</div>','html.parser');root=soup.find(id='r')
    fix_lists(root)
    for t in root.find_all(True):
        if t.name in('h1','h2','h3','h4','h5','h6','p','li','table','tr','td','th','blockquote','ul'):
            keep={}
            t.attrs=keep
        if t.name=='ol':
            st=t.get('start');t.attrs={'start':st} if st and st!='1' else {}
    for t in root.find_all('strong'):t.name='b'
    for t in root.find_all('em'):t.name='i'
    for t in root.find_all(['colgroup']):t.decompose()
    for t in root.find_all(['thead','tbody']):t.unwrap()
    for c in root.find_all(['td','th']):
        if not c.find(['p','ul','ol'],recursive=False):
            p=soup.new_tag('p');[p.append(x.extract()) for x in list(c.contents)];c.append(p)
    for lab in root.find_all('label'):
        inp=lab.find('input')
        mark='☑ ' if inp and inp.has_attr('checked') else '☐ '
        if inp:inp.decompose()
        lab.insert(0,NavigableString(mark));lab.unwrap()
    for s in root.find_all('span',class_='math'):
        tex=s.get_text().strip()
        tex=re.sub(r'^\\\[|\\\]$','',tex).strip();tex=re.sub(r'^\\\(|\\\)$','',tex).strip()
        tex=tex.replace('\\text{\\quad\\quad}','\\quad\\quad ')
        pre=soup.new_tag('pre',attrs={'class':'tex'});pre.string=tex
        par=s.parent
        if par.name=='p' and par.get_text(strip=True)==s.get_text(strip=True):par.replace_with(pre)
        else: s.replace_with(pre)
    for im in root.find_all('img'):
        src=im.get('src','');alt=im.get('alt','') or ''
        new=soup.new_tag('img',attrs={'src':img_to_webp(src),'alt':alt})
        fig=soup.new_tag('figure');fig.append(new)
        if alt and not re.match(r'^image\d*\.(png|jpe?g|gif)$',alt):
            cap=soup.new_tag('figcaption');cap.string=alt;fig.append(cap)
        par=im.parent
        if par.name=='p' and not par.get_text(strip=True) and len(par.find_all('img'))==1:par.replace_with(fig)
        else: im.replace_with(fig)
    for a in root.find_all('a'):
        href=a.get('href','');a.attrs={'href':href} if href.startswith('http') else {}
        if not a.attrs:a.unwrap()
        else: a['target']='_blank';a['rel']='noopener'
    for sp in root.find_all('span'):sp.unwrap()
    for p in root.find_all('p'):
        if not p.get_text(strip=True) and not p.find(['img','pre','figure']):p.decompose()
    html=''.join(str(x) for x in root.contents).strip()
    html=re.sub(r'\n+','\n',html)
    return html
