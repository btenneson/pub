from pathlib import Path
import hashlib, json, re, html
base = 'cs.LO_Logic_in_Computer_Science/deep_mysteries_of_a_simulation_v2'
folder = Path('docs') / base
pdf = 'Deep_Mysteries_of_a_Simulationv2.pdf'
tex = 'Deep_Mysteries_of_a_Simulationv2.tex'
title = 'Deep, Inscrutable Mysteries of a Simulation'
credit = 'Research direction and source manuscript: Brian Tenneson · Commentary and internal review: ChatGPT (Atlas research role)'
summary = 'Ten research frontiers in formal self-awareness, including transfinite reflection, reflective ordinals, authentic discovery, simulation indistinguishability, intrinsic time, proof geometry, and collective certification. The Intrinsic Self-Discovery Conjecture is proposed for investigation; open questions remain open.'
status = 'Internally audited research commentary · v2'
catalog_path = Path('scripts/publications.json')
catalog = json.loads(catalog_path.read_text(encoding='utf-8'))
items = [x for x in catalog['items'] if x['id'] != base]
entry = dict(id=base, href=base+'/', subject='cs.LO_Logic_in_Computer_Science', title=title, kind='Research paper', authors=credit, pdf=base+'/'+pdf, archive_path='docs/'+base+'/'+pdf, source=base+'/'+tex, card_text=summary, classification_note='Research commentary on the author’s source manuscript; internal Atlas review is not machine-checked proof certification.', publication_date='2 December 2026', status=status, pages=7, sha256=hashlib.sha256((folder/pdf).read_bytes()).hexdigest(), order=min(x.get('order',0) for x in items)-1)
catalog['items'] = [entry]+items
catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
url = '/pub/'+base+'/'
esc=html.escape
reader = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><link rel="stylesheet" href="/pub/publications.css"></head><body><main><p><a href="/pub/">Back to library</a></p><h1>'+esc(title)+'</h1><p>'+esc(credit)+'</p><p>2 December 2026 · 7 pages · '+esc(status)+'</p><p>'+esc(summary)+'</p><nav class="links"><a href="'+pdf+'">Open PDF directly</a><a href="'+pdf+'" download>Download PDF</a><a href="'+tex+'" download>LaTeX source</a></nav><iframe class="reader-frame" title="Complete article PDF" src="'+pdf+'"></iframe><p><a href="'+pdf+'">Read PDF directly if the embedded reader is unavailable.</a></p></main></body></html>\n'
(folder/'index.html').write_text(reader,encoding='utf-8')
home = Path('docs/index.html')
page = home.read_text(encoding='utf-8')
marker = '<div class="grid" id="grid">'
assert page.count(marker)==1
start='<!-- deep-mysteries-v2 -->'
end='<!-- /deep-mysteries-v2 -->'
already=start in page
page=re.sub(re.escape(start)+'.*?'+re.escape(end),'',page,flags=re.S)
card=start+'<article class="card" data-subject="cs.LO — Logic in Computer Science" data-kind="Research paper" data-title="'+esc(title)+'"><h2><a href="'+url+'">'+esc(title)+'</a></h2><p>'+esc(credit)+'</p><p>'+esc(summary)+'</p><p>7 pages · '+esc(status)+'</p><p><a href="'+url+'">Read complete article</a> · <a href="'+url+pdf+'" download>PDF</a> · <a href="'+url+tex+'">LaTeX source</a></p></article>'+end
page=page.replace(marker,marker+card,1)
if not already:
    page=re.sub(r'(<p id="count" role="status">)(\d+)( publications</p>)',lambda m:m[1]+str(int(m[2])+1)+m[3],page,count=1)
page=re.sub(r'Slot 1 features [^.]+\.', 'Slot 1 features Deep, Inscrutable Mysteries of a Simulation.', page,count=1)
assert page.split(marker,1)[1].startswith(start)
home.write_text(page,encoding='utf-8')
print('Slot 1 catalog and homepage verified:', title, entry['sha256'])
