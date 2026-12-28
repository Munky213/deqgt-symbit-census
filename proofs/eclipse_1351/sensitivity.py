import csv,hashlib
from pathlib import Path
data=Path('pairs.tsv').read_bytes()
assert hashlib.sha256(data).hexdigest()==Path('pairs.sha256').read_text().split()[0]
a=list(csv.DictReader(data.decode().splitlines(),delimiter='\t'))
assert [int(x['id']) for x in a]==list(range(7863,8500))
d=[int(x['difference_s']) for x in a]
print('range',min(d),max(d),'median abs', sorted(map(abs,d))[318])
for k in (300,600,900,1200,3600): print(k,sum(abs(x)<=k for x in d),len(d))
assert 20*3600+52*60+3-393==74730
assert 74730-(20*3600+47*60)==d[116]==-90
for p in [(7,12,79),(10,15,82)]:
 offset,=[k for k in range(18980) if (k%13+1,k%20+1,(k+97)%365+1)==p]
 print(p,offset,555299-4*18980+offset)
