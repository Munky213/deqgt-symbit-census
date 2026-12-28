from datetime import date
from hashlib import sha256
import csv,sys
from pathlib import Path
names="Cipactli Ehecatl Calli Cuetzpalin Coatl Miquiztli Mazatl Tochtli Atl Itzcuintli Ozomatli Malinalli Acatl Ocelotl Quauhtli Cozcaquauhtli Ollin Tecpatl Quiahuitl Xochitl".split()
def phase(r):
 t=r-555299
 return t%13+1,t%20+1,(r-555202)%365+1
lookup={phase(555299+i):i for i in range(18980)}
assert len(lookup)==18980 and phase(555299)==phase(555299+18980)
def write(name,header,rows):
 with open(name+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
def ledger():
 h=bytes(32)
 for r in range(date(1351,1,1).toordinal(),date(2026,12,27).toordinal()+1):
  a,b,c=phase(r)
  q,k=divmod(r-555299,18980)
  assert 555299+18980*q+lookup[a,b,c]==r
  assert (40*(a-1)-39*(b-1))%260==k%260
  row=[date.fromordinal(r).isoformat(),q,k+1,k%260+1,a,b,names[b-1],c]
  h=sha256(h+','.join(map(str,row)).encode()).digest()
  yield row+[h.hex()]
 print('days',r-date(1351,1,1).toordinal()+1,'tip',h.hex(),row)
write('days','Gregorian signed_round position tonalpohualli numeral sign name xihuitl sha256',ledger())
bearers=['Reed','Flint','House','Rabbit']
def year(y):return ((y-1506)%13+1,bearers[(y-1507)%4])
years=[1460,1462,1468,1480,1495,1507,1512,1513,1530,1533,1537,1542]
panels=[(3,) if i==7 else (1,1) if i==9 else (1,) for i in range(1,13)]
def events():
 for i,(y,p) in enumerate(zip(years,panels),1):
  q,k=divmod(y-1507,52)
  z=next(j for j in range(52) if year(1507+j)==year(y))
  assert y==1507+52*q+z
  s='|'.join(map(str,p))
  assert tuple(map(int,s.split('|')))==p
  yield i,y,*year(y),q,s,sum(p),len(p)
write('records','table_id working_year modeled_number modeled_bearer round_from_1507 marks_per_panel marks panels',events())
print('marks panels',sum(map(sum,panels)),sum(map(len,panels)))
def eclipses():
 for j,(y,m,d,n,shift,cat) in enumerate([(1351,5,28,25,8,'07979'),(1404,1,12,12,9,'08098'),(1455,4,16,16,9,'08212'),(1508,1,2,2,10,'08329')]):
  r=date(y,m,n).toordinal()+shift
  q,k=divmod(r-555202,365)
  assert 1521+q==1351+52*j and year(1521+q)==(2,'Reed')
  assert date.fromordinal(r-shift)==date(y,m,n)
  yield cat,date(y,m,d),date(y,m,n),n-d,shift,date.fromordinal(r),1521+q,k+1
write('solar','NASA_ID essay_Julian NASA_Julian NASA_minus_essay shift Gregorian nominal_year day365',eclipses())
print(sys.version)
