# Script histórico: requer texto do PDF extraído via pdftotext -layout, no caminho indicado.
import re, collections, json
pat=re.compile(r'^(\d+)\s+(2026-10-25)\s+(\d\d:\d\d:\d\d)\s+([A-Z]{2})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(.+?)\s+(ERRO|INFO|AVISO|ALERTA)\s+(.+?)\s+Problema ao desmontar a MR\s*$')
rows=0; unmatched=[]; keys={}; eventkeys={}; secs=collections.Counter(); phase=collections.Counter(); phsec=collections.defaultdict(set); uf=collections.Counter(); ufsecs=collections.defaultdict(set); hours=collections.Counter(); archives=collections.Counter(); duplicates=[]; eventdupes=[]; after=[]; fmt=collections.defaultdict(collections.Counter); numbers=[]; ped=[]
with open('tmp/novos/mrnovo.txt') as f:
 for l in f:
  if not re.match(r'^\d+\s+2026-10-25',l): continue
  m=pat.match(l)
  if not m:
   unmatched.append(l[:300]);continue
  num,d,t,u,mu,z,s,urna,line,archive,level,p=m.groups(); num=int(num); numbers.append(num); rows+=1
  sk=(u,mu,z,s); key=(d,t,*sk,urna,line,archive,level,p); k2=(d,t,*sk,urna,level)
  if key in keys:duplicates.append((keys[key],num,key))
  else:keys[key]=num
  if k2 in eventkeys:
   if len(eventdupes)<20: eventdupes.append((eventkeys[k2],num,k2,archive,line))
  else:eventkeys[k2]=num
  secs[sk]+=1; phase[p]+=1; phsec[p].add(sk); uf[u]+=1;ufsecs[u].add(sk)
  hours[t[:2]]+=1; a='principal' if archive=='logd.dat' else 'outro'; archives[a]+=1;fmt[p][a]+=1
  if u=='SP' and z=='0302' and s=='0040':ped.append(key)
  if 'depois' in p and len(after)<5: after.append(key)
print('rows',rows,'unmatched',len(unmatched),unmatched[:6],'sequence',min(numbers),max(numbers),len(set(numbers)), 'unique',len(keys),'sections',len(secs),'eventkeys',len(eventkeys))
print('duplicates',duplicates[:15]);print('eventdup examples',eventdupes[:5])
print('PHASE',phase);print('phase sections', {k:len(v) for k,v in phsec.items()}); print('PHASE BY ARCHIVE',dict(fmt))
print('archive',archives,'hours',sorted(hours.items()),'multiplicity',sorted(collections.Counter(secs.values()).items()))
print('UF:',[(u,uf[u],len(ufsecs[u])) for u in sorted(uf)])
print('ped',ped,'after examples',after)
