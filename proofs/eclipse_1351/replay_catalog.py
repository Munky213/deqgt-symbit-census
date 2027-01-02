import csv,datetime as dt,re,sys,hashlib
from pathlib import Path
print(sys.version)
for line in Path("calendar.sha256").read_text().splitlines():
 h,p=line.split()
 if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h: raise ValueError(p)
def rows(n):
 with open(n,newline="") as f: yield from csv.DictReader(f)
def J(y,m,d):
 a=y-1
 return 365*a+a//4+sum([31,28+int(y%4==0),31,30,31,30,31,31,30,31,30,31][:m-1])+d-2
def inverse(r):
 c,b=divmod(r+1,1461)
 i=min(b//365,3)
 y=4*c+1+i
 m=max(l for l in range(1,13) if J(y,l,1)<=r)
 return y,m,r-J(y,m,1)+1
def rd(s):return J(*map(int,s.split('-')))
def idx(s):return 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split().index(s)+1
nm={};events={}
for start in [1301,1401,1501]:
 y=None
 for raw in Path(f'moon{start}.html').read_text().splitlines():
  l=re.sub('<[^>]*>','',raw)
  if re.match(r'^ 1[345]\d\d ',l):y=int(l[1:5])
  m=re.match(r'^.{8}([A-Z][a-z]{2}) +([0-9]+) +(\d+):(\d+)',l)
  if m and y and y<=1581:
   mo,d,h,t=m.groups()
   nm[J(y,idx(mo),int(d))*86400+int(h)*3600+int(t)*60]=l[:23].strip()
 for raw in Path(f'{start}-{start+99}.html').read_text().splitlines():
  l=re.sub('<[^>]*>','',raw).split()
  if len(l)<9 or not re.fullmatch(r'\d{5}',l[0]) or int(l[1])>1581: continue
  key,y,mo,d,td,delta=l[:6]
  r=J(int(y),idx(mo),int(d))
  assert inverse(r)==(int(y),idx(mo),int(d))
  h,m,s=map(int,td.split(':'))
  events[key]=(r,r*86400+h*3600+m*60+s-int(delta),td,delta)
print('new moons',len(nm),'eclipses',len(events))
keys=list(map(int,events)); assert keys==list(range(min(keys),max(keys)+1))
controls={k:0 for k in range(-4,5)}
diffs=[]
with open('pairs.tsv','w') as f:
 print('id','Julian_YMD','TD','delta_T_s','UT_seconds_of_day','Moon_UT_Julian','Moon_source','difference_s',sep='\t',file=f)
 for key,(r,t,td,de) in events.items():
  n=min(nm,key=lambda x:abs(x-t))
  diffs.append(t-n)
  for k in controls:controls[k]+=int(min(abs(t+86400*k-x) for x in nm)<=3600)
  print(key,inverse(r),td,de,t%86400,inverse(n//86400),nm[n],t-n,sep='\t',file=f)
print('shift days, matches within 3600 seconds',controls,'range seconds',min(diffs),max(diffs))
solar=list(rows('solar.csv'))
targets=set()
for v in solar:
 key=v['NASA_ID']
 r,t,td,de=events[key];a=rd(v['essay_Julian']);targets.update((a,r))
 assert r==rd(v['NASA_Julian']) and dt.date.fromordinal(r).isoformat()==v['Gregorian']
 assert r-a==int(v['NASA_minus_essay'])
 assert inverse(a)==tuple(map(int,v['essay_Julian'].split('-')))
 print(key,'catalog minus essay',r-a,'days',dt.date.fromordinal(r),dt.date.fromordinal(a))
print('uniform date shifts, exact matches',[(k,sum(rd(v['essay_Julian'])+k==events[v['NASA_ID']][0] for v in solar)) for k in range(-4,5)])
lookup={(k%13+1,k%20+1,(k+97)%365+1):k for k in range(18980)}
assert len(lookup)==18980
for v in rows('days.csv'):
 r=dt.date.fromisoformat(v['Gregorian']).toordinal()
 if r in targets:
  q=int(v['signed_round']);p=tuple(int(v[i]) for i in ['numeral','sign','xihuitl'])
  assert 555299+q*18980+lookup[p]==r
  print('inverse',inverse(r),r,p,q,lookup[p]);targets.remove(r)
assert not targets
