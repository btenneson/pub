#!/usr/bin/env python3
import hashlib, html, json, os, re, shutil, subprocess
from pathlib import Path
from urllib.parse import quote
stage=Path('.build/machine-education-001v2')
docs=Path('docs')
stem='The_Mathematics_of_Machine_Education_001v2'
slug='the_mathematics_of_machine_education_001v2'
title='The Mathematics of Machine Education'
subtitle='Lesson Accumulation, Bandwidth Exposure, and Educational Investment in Automated Theorem Provers'
credit='Research Director: Brian Tenneson · Mathematical development: Picard (ChatGPT research role) · Internal mathematical audit: Atlas (ChatGPT research role)'
desc='Atlas-audited mathematical foundations for one-to-one ATP instruction: base-two lesson accumulation, finite peak stabilization, cumulative bandwidth exposure, permanent epistemic yield, professor-specific learning profiles, and resource allocation. A conditional mathematical model; empirical validation and independent formal certification remain open.'
repo=os.environ['GITHUB_REPOSITORY']
is_pub=repo.lower()=='btenneson/pub'
assert is_pub, 'PUB only'
def read(p): return p.read_text(encoding='utf-8')
def write(p,s): p.write_text(s,encoding='utf-8')
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p): return p.relative_to(docs).as_posix()
def run(*a,**kw): return subprocess.run(a,check=True,**kw)
source=stage/(stem+'.tex')
assert digest(source)=='26a69b9e69154236eb5e4fdcf3680cf35f2e430ca5f7444b84f94901c5e8948e', 'Audited source hash mismatch'
run('latexmk','-pdf','-halt-on-error','-interaction=nonstopmode',source.name,cwd=stage)
pdf=stage/(stem+'.pdf')
assert pdf.read_bytes().startswith(b'%PDF-')
info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
count=int(re.search(r'^Pages:\s*(\d+)',info,re.M).group(1))
assert count==11, f'Unexpected page count: {count}'
if is_pub:
    folder=docs/'cs.LO_Logic_in_Computer_Science'/slug
    page=folder/'index.html'
    images=folder/'pages'
else:
    folder=docs/'library/01_Core_Theory/Picard'
    page=docs/(slug+'.html')
    images=docs/'assets'/slug
folder.mkdir(parents=True,exist_ok=True)
images.mkdir(parents=True,exist_ok=True)
target=folder/pdf.name
shutil.copyfile(pdf,target)
shutil.copyfile(source,folder/source.name)
for old in images.glob('page-*.png'): old.unlink()
run('pdftoppm','-r','130','-png',str(target),str(images/'page'))
pngs=sorted(images.glob('page-*.png'))
assert len(pngs)==count and all(p.stat().st_size>1000 and p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n') for p in pngs)
def href(p): return os.path.relpath(p,page.parent).replace(os.sep,'/')
pdfhref=href(target)
texhref=href(folder/source.name)
back='/pub/' if is_pub else 'index.html'
css='/pub/publications.css' if is_pub else 'assets/style.css'
e=html.escape
nav=' '.join(f'<a href="#page-{n}">{n}</a>' for n in range(1,count+1))
parts=[f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} — 001v2</title><link rel="stylesheet" href="{css}"><style>main{{max-width:960px;margin:auto;padding:16px}}nav{{display:flex;flex-wrap:wrap;gap:12px;margin:1em 0}}.paper-page{{margin:2em 0;border-top:1px solid #aaa;scroll-margin-top:1rem}}img{{display:block;width:100%;height:auto;border:1px solid #aaa;background:white}}pre{{white-space:pre-wrap;overflow-wrap:anywhere}}a{{overflow-wrap:anywhere}}</style></head><body><main><p><a href="{back}">Back to library</a></p><h1>{e(title)}</h1><h2>{e(subtitle)}</h2><p>{e(credit)}</p><p>29 November 2026 · Atlas-audited 001v2 · {count} pages</p><p>{e(desc)}</p><nav><a href="{pdfhref}" target="_blank" rel="noopener">Open PDF</a><a href="{pdfhref}" download>Download PDF</a><a href="{texhref}" download>LaTeX source</a></nav><p>PDF compiled from the unchanged audited source. Full typeset pages and searchable transcripts below; no embedded viewer required.</p><h2 id="pages">Read the complete manuscript</h2><nav aria-label="Jump to page">{nav}</nav>']
for n,img in enumerate(pngs,1):
    transcript=subprocess.check_output(['pdftotext','-f',str(n),'-l',str(n),'-layout',str(target),'-'],text=True).replace('\f','').strip()
    assert transcript, f'Empty page {n}'
    parts.append(f'<section class="paper-page" id="page-{n}"><h3>Page {n} of {count}</h3><p><a href="{pdfhref}#page={n}">Open page in PDF</a> · <a href="#pages">Page index</a></p><a href="{href(img)}"><img loading="lazy" decoding="async" src="{href(img)}" alt="Typeset manuscript page {n}"></a><details><summary>Readable text transcript</summary><pre>{e(transcript)}</pre></details></section>')
parts.append('</main></body></html>')
write(page,'\n'.join(parts))
assert read(page).count('class="paper-page"')==count
prefix='/pub/' if is_pub else ''
pageurl=prefix+(rel(page).removesuffix('index.html') if is_pub else rel(page))
links=f'<a href="{pageurl}">Read complete article</a> · <a href="{prefix+rel(target)}" download>PDF</a> · <a href="{prefix+rel(folder/source.name)}">LaTeX source</a>'
inner=f'<p>{e(credit)}</p><p>{e(subtitle)}</p><p>{e(desc)}</p><p>{links}</p>'
mark='<!-- machine-education-001v2 -->'
endmark='<!-- /machine-education-001v2 -->'
def insert(p,anchor,card,after_first=False):
    s=re.sub(re.escape(mark)+r'.*?'+re.escape(endmark),'',read(p),flags=re.S)
    assert anchor in s, f'Catalog anchor missing: {p}'
    start=s.index(anchor)+len(anchor)
    if after_first:
        end=s.find('</article>',start)
        assert end>=0
        start=end+len('</article>')
    s=s[:start]+mark+card+endmark+s[start:]
    if is_pub:
        n=len(re.findall(r'<article class="card"',s))
        s=re.sub(r'(<p id="count" role="status">)\d+( publications</p>)',lambda m:m[1]+str(n)+m[2],s,count=1)
    write(p,s)
if is_pub:
    card=f'<article class="card" data-subject="cs.LO — Logic in Computer Science" data-kind="Research paper" data-title="{e(title)}"><h2><a href="{pageurl}">{e(title)}</a></h2>{inner}</article>'
    anchor='<div class="grid" id="grid">'
    # Place the new paper in slot 1; keep existing cards.
    insert(docs/'index.html',anchor,card)
    p=docs/'index.html'
    s=re.sub(r'Slot 1 (?:features|restores) [^<]*?Existing featured research remains below; the catalog is preserved\.', 'Slot 1 features The Mathematics of Machine Education (Atlas-audited 001v2). Existing featured research remains below; the catalog is preserved.', read(p), count=1)
    s=s.replace('>1. 6 Multi-Dose Concentration Derivation v6.1 with TOC</a>','>6 Multi-Dose Concentration Derivation v6.1 with TOC</a>')
    write(p,s)
    insert(docs/'cs.LO_Logic_in_Computer_Science/index.html',anchor,card)
    ident=rel(folder)
    entry=dict(id=ident,href=ident+'/',subject='cs.LO_Logic_in_Computer_Science',title=title,kind='Research paper',authors=credit,pdf=rel(target),archive_path='docs/'+rel(target),source=rel(folder/source.name),card_text=desc,classification_note='Atlas-audited conditional research; not independent formal verification.',publication_date='29 November 2026',status='Internally audited research',pages=count,sha256=digest(target),order=-105)
    entry['order']=min([-104]+[x.get('order',0) for x in json.loads(read(Path('scripts/publications.json')))['items'] if x.get('id')!=ident and isinstance(x.get('order'),(int,float))])-1
    for p in (Path('scripts/publications.json'),docs/'search-index.json'):
        d=json.loads(read(p))
        new=entry if p.name=='publications.json' else dict(entry,category='cs.LO — Logic in Computer Science',tags=['machine education','ATP','bandwidth','lesson accumulation','epistemic conversion'],search=title+' '+desc+' '+credit)
        d['items']=[new]+[x for x in d['items'] if x['id']!=ident]
        if 'count' in d:d['count']=len(d['items'])
        write(p,json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    p=docs/'sitemap.xml'
    s=read(p); url='https://btenneson.github.io/pub/'+entry['href']
    if url not in s:write(p,s.replace('</urlset>',f'  <url><loc>{url}</loc></url>\n</urlset>'))
else:
    card=f'<div class="step"><span class="tag">New · Picard / Atlas · 29 November 2026</span><b>{e(title)}</b>{inner}</div>'
    insert(docs/'index.html','<div class="steps">',card)
    p=docs/'catalog.js'; s=read(p)
    a=json.loads(s[s.index('['):s.rindex(']')+1])
    paths=[rel(target),rel(folder/source.name)]
    a=[x for x in a if x.get('link') not in paths]
    n=max(x['id'] for x in a)+1
    new=[dict(id=n,title=title,category='Featured',observation=desc,pages=count,filetype='PDF',path=paths[0].removeprefix('library/'),sha256=digest(target),status='Provisional',companion_of='',subject='01_Core_Theory',link=paths[0],featured=True,available=True,byline=credit,paper_page=rel(page),static_reader=True),dict(id=n+1,title=source.name,category='Source Companion',observation='Unchanged audited LaTeX source.',pages=None,filetype='TEX',path=paths[1].removeprefix('library/'),sha256=digest(source),status='Provisional',companion_of=paths[0].removeprefix('library/'),subject='01_Core_Theory',link=paths[1],featured=False,available=True)]
    write(p,'window.LIBRARY_CATALOG = '+json.dumps(new+a,ensure_ascii=False,separators=(',',':'))+';\n')
for match in re.finditer(r'(?:src|href)="([^"]+)"',read(page)):
    url=html.unescape(match[1]).split('#')[0]
    if not url or url.startswith(('https://','mailto:')):continue
    if url=='/pub/':continue
    resolved=docs/url.removeprefix('/pub/') if url.startswith('/pub/') else page.parent/url
    assert resolved.exists(),f'Broken reader link: {url}'
assert read(docs/'index.html').split('<div class="grid" id="grid">',1)[1].startswith(mark), 'Slot 1 placement failed'
manifest=dict(title=title,pages=count,pdf=rel(target),tex=rel(folder/source.name),reader=rel(page),sha256=digest(target),source_sha256=digest(source),original_pdf_sha256='a6468ab8c79fce23597268b1398f4c248769bf81fcba2a9b4679e08661e37104',pdf_recompiled=True)
write(stage/'publication-manifest.json',json.dumps(manifest,indent=2)+'\n')
print('Verified 11 pages, all page images, text transcripts, reader links and catalog.',flush=True)
