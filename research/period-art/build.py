import json, urllib.parse, html, sys
sys.path.insert(0,'.')
from data import T
S={1:("Season 1 · Construction","Harappan to Vedic · eps 1–5","c. 3300–500 BCE · Indus, Ghaggar, Ganga plain"),
   2:("Season 2 · Refusals","Buddha to bhakti, Chola, Devadasi · eps 6–12","c. 500 BCE – 1600 CE · Magadha, Deccan, Tamil south, north India"),
   3:("Season 3 · Modern battle","Peshwa, colonial, Phule, Ambedkar · eps 13–22","c. 1750–1956 · Maharashtra, Bengal, Bihar, Jharkhand"),
   4:("Season 4 · Unfinished war","After 1947 to today · eps 23–25","1947–now · living Dalit and Adivasi art")}
GAPS={1:"No painting on cloth, wood or walls survives from the Indus cities or the Vedic villages. The only brush work is on pots; the only true paintings are rock shelters in central India and the hills, outside the Indus region. Seals are left out: they were tools of traders and officials.",
2:"Chola-era common people left no painting that survives; the Brihadisvara frescoes are royal temple art, so they are left out. Nothing made by Devadasis survives as art. Scroll-showing is recorded in the 7th century, but the oldest surviving scrolls are 19th century. Indian trade cottons of the 13th–16th century survive (found at Fustat, Egypt), but no open-licence photo with a clear Indian origin turned up in this search.",
3:"Battala woodcuts: only one open image. Bengal patua scrolls older than the 20th century: none found with an open licence. Ambedkar's papers (Mooknayak, Bahishkrit Bharat): not searched here; most mastheads may still be under copyright.",
4:"Works by living or recently dead artists are under copyright, so these are photos of community works, mostly openly licensed by the photographer. Dalit Godna painting (Dusadh women, 1970s onward) and modern Dalit artists: no openly licensed images found."}
ST={"people":("People's art","ok"),"mixed":("Mixed patronage","mx"),"caution":("Caution: court or colonial","cn")}
def img(t,w=480): return "https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(t)+"?width="+str(w)
def page(t): return "https://commons.wikimedia.org/wiki/File:"+urllib.parse.quote(t.replace(' ','_'))
e=html.escape
out=[];n=0;counts={}
for s in (1,2,3,4):
  ts=[x for x in T if x['s']==s]
  out.append(f'<section class="season s{s}" id="s{s}"><header class="band-h"><h2>{e(S[s][0])}</h2><p class="sub">{e(S[s][1])}</p><p class="sub2">{e(S[s][2])}</p></header>')
  for tr in ts:
    lab,cls=ST[tr['status']]
    out.append(f'<div class="trad"><div class="th"><h3>{e(tr["name"])}</h3><span class="tag {cls}">{lab}</span></div>'
      f'<p class="meta"><b>When:</b> {e(tr["date"])} · <b>Where:</b> {e(tr["place"])}</p><p class="meta"><b>Whose art:</b> {e(tr["who"])}</p>'
      +(f'<p class="note">{e(tr["note"])}</p>' if tr["note"] else '')+'<div class="row">')
    for (f,name,date,lic,guide) in tr['imgs']:
      n+=1;counts[s]=counts.get(s,0)+1;pid=f"S{s}-{n:02d}"
      out.append(f'<figure class="card" data-id="{pid}" data-name="{e(name)}"><a href="{img(f,1600)}" target="_blank" rel="noopener"><img loading="lazy" src="{img(f)}" alt="{e(name)}"></a>'
        f'<figcaption><div class="cap-top"><span class="pid">{pid}</span><button class="pick" aria-pressed="false" title="Mark as a favourite">☆</button></div>'
        f'<b>{e(name)}</b><span class="d">{e(date)}</span><span class="g">{e(guide)}</span>'
        f'<span class="l">{e(lic)} · <a href="{page(f)}" target="_blank" rel="noopener">source</a></span></figcaption></figure>')
    out.append('</div></div>')
  out.append(f'<div class="gap"><b>Honest gaps.</b> {e(GAPS[s])}</div></section>')
body="\n".join(out)
tpl=open('tpl.html').read()
open('art-picker.html','w').write(tpl.replace('%%BODY%%',body).replace('%%N%%',str(n)))
print(n,counts)
