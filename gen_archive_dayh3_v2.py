# Regenerate archive.html list (h3.day + panel table shell) from archive/ snapshots.
import os,re,datetime,collections
s=open('archive.html').read()
a=s.index('<h3 class="day">'); b=s.index('<footer class="disc">'); e=s.index('</footer>',b)+9
files=os.listdir('archive'); by=collections.defaultdict(dict); bad=0
for f in files:
    m=re.match(r'(cyber|wallstreet|mma)-(\d{4}-\d{2}-\d{2})-(\d{4})\.html$',f)
    if not m: bad+=1; continue
    by[(m[2],m[3])][m[1]]=f
LBL={'cyber':'The Cyber Wire','wallstreet':'The Closing Bell','mma':'The Octagon'}
def t(hm):
    H=int(hm[:2]); return f"{H%12 or 12}:{hm[2:]} {'AM' if H<12 else 'PM'} ET"
days=sorted({k[0] for k in by},reverse=True); out=[]
for d in days:
    dt=datetime.date.fromisoformat(d)
    out.append(f'<h3 class="day">{dt.strftime("%A")}, {dt.day} {dt.strftime("%B %Y")}</h3>')
    rows=''
    for hm in sorted({k[1] for k in by if k[0]==d},reverse=True):
        links=' &middot; '.join(f'<a href="archive/{by[(d,hm)][x]}">{LBL[x]}</a>' for x in ('cyber','wallstreet','mma') if x in by[(d,hm)])
        rows+=f'<tr><td class="tm">{t(hm)}</td><td>{links}</td></tr>'
    out.append(f'<div class="panel" style="padding:6px 10px"><table><tr><th>Edition</th><th>Snapshots</th></tr>{rows}</table></div>')
n=sum(len(v) for v in by.values())
foot=f'<footer class="disc">{n} snapshots across {len(by)} editions and {len(days)} days. Unparsed filenames: {bad}.</footer>'
open('archive.html','w').write(s[:a]+'\n'.join(out)+'\n'+foot+s[e:])
print(n,len(by),len(days),bad)
