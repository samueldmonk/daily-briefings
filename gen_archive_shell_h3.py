# Regenerate archive.html list from archive/ snapshots, keeping the existing shell (h3.day markup).
import os,re,sys,datetime
R=sys.argv[1]; A=os.path.join(R,'archive'); P=os.path.join(R,'archive.html')
s=open(P,encoding='utf-8').read()
i=s.index('<h3 class="day">'); j=s.index('<footer class="disc">')
pat=re.compile(r'^(cyber|wallstreet|mma)-(\d{4})-(\d{2})-(\d{2})-(\d{2})(\d{2})\.html$')
names={'cyber':'The Cyber Wire','wallstreet':'The Closing Bell','mma':'The Octagon'}
ed={};bad=0;n=0
for f in os.listdir(A):
    m=pat.match(f)
    if not m: bad+=1; continue
    sec,y,mo,d,hh,mm=m.groups(); ed.setdefault((y,mo,d),{}).setdefault(hh+mm,{})[sec]=f; n+=1
out=[]
for k in sorted(ed,reverse=True):
    dt=datetime.date(int(k[0]),int(k[1]),int(k[2]))
    out.append('<h3 class="day">%s, %d %s %d</h3>\n<div class="panel" style="padding:6px 10px"><table><tr><th>Edition</th><th>Snapshots</th></tr>\n'%(dt.strftime('%A'),dt.day,dt.strftime('%B'),dt.year))
    for t in sorted(ed[k],reverse=True):
        h=int(t[:2]);ap='AM' if h<12 else 'PM'
        links=' &middot; '.join('<a href="archive/%s">%s</a>'%(ed[k][t][sc],names[sc]) for sc in ('cyber','wallstreet','mma') if sc in ed[k][t])
        out.append('<tr><td class="tm">%d:%s %s ET</td><td>%s</td></tr>\n'%(h%12 or 12,t[2:],ap,links))
    out.append('</table></div>\n')
neds=sum(len(v) for v in ed.values())
s=s[:i]+''.join(out)+'<footer class="disc">%d snapshots across %d editions and %d days. Unparsed filenames: %d.</footer>'%(n,neds,len(ed),bad)+s[s.index('</footer>',j)+9:]
open(P,'w',encoding='utf-8').write(s); print(n,neds,len(ed),bad)
