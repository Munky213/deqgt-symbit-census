const fs=require('fs'),{createCanvas}=require('@napi-rs/canvas'),c=createCanvas(3600,4800),g=c.getContext('2d');g.scale(3,3)
const A=fs.readFileSync('pairs.tsv','utf8').trim().split('\n').slice(1).map(x=>x.split('\t')),d=A.map(a=>Number(a[7])),R=fs.readFileSync('replay.txt','utf8')
if(A.length!==637||d[116]!==-90||A[116][0]!=='07979'||!R.includes('{-4: 0, -3: 0, -2: 0, -1: 0, 0: 637, 1: 0, 2: 0, 3: 0, 4: 0}'))throw Error()
const ink='#132e43',teal='#006c69',rust='#b5411e',gray='#425867',faint='#c9d7d8',paper='#fffefa',mono='DejaVu Sans Mono',ser='DejaVu Serif'
function rect(x,y,w,h,k){g.fillStyle=k;g.fillRect(x,y,w,h)}
function t(str,x,y,size=24,color=ink,bold=false,font='Liberation Sans',align='left'){g.font=(bold?'bold ':'')+size+'px "'+font+'"';g.fillStyle=color;g.textAlign=align;let w=g.measureText(str).width;if(align=='left'&&w+x>1150)console.log('overflow',str,w+x);g.fillText(str,x,y)}
function rule(y){rect(65,y,1070,2,faint)}
function title(a,y){t(a,65,y,30,teal,true)}
rect(0,0,1200,1600,paper);rect(0,0,1200,14,teal)
t('DEQGT    /    HANS LEE SIMMONS',65,65,21,teal,true);t('COMPUTATIONAL REPLAY    •    1301–1581',1135,65,20,gray,true,'Liberation Sans','right')
rule(86);t('The 1351 eclipse date',65,163,65,ink,true,ser)
t('May 25 agrees with the lunar phase table. The three-day gap survives calendar conversion.',65,212,26,ink)
title('A    |    One eclipse, two clocks',276)
t('NASA 07979     /     25 MAY 1351 JULIAN',66,323,21,gray,true)
t('20:52:03 TD  −  393 s  =  20:45:30 UT',65,368,24,ink,true,mono)
t('20:45:30  −  20:47  ≈  −90 s',65,413,26,rust,true,mono)
t('The lunar table gives UT to the minute.',65,453,22,gray)
rect(670,300,465,170,'#e9f3ef')
t('Greatest eclipse',696,335,21,teal,true);t('New moon',1109,335,21,teal,true,'Liberation Sans','right')
rect(714,375,375,3,ink);for(let x of [714,1089]){rect(x-2,362,5,28,ink)}
t('90 s',902,364,21,rust,true,mono,'center');t('74,730 s',693,428,23,ink,true,mono);t('74,820 s*',1110,428,23,ink,true,mono,'right')
t('* Minute label expressed in seconds after midnight.',693,457,18,gray)
rule(494);title('B    |    Signed time difference for all 637 eclipses',540)
t('Greatest eclipse in UT minus nearest new moon in UT, seconds',65,579,23,gray)
const xx=i=>155+i*956/636, yy=v=>759-v*135/1200
for(let v of [-1200,-600,0,600,1200]){rect(155,yy(v),956,v?1:2,v?faint:ink);t(String(v).replace('-','−'),137,yy(v)+7,20,gray,false,mono,'right')}
function dot(i,r,k){g.beginPath();g.arc(xx(i),yy(d[i]),r,0,Math.PI*2);g.fillStyle=k;g.fill()}
d.forEach((v,i)=>dot(i,3.6,'#006c69cc'));dot(116,10,paper);dot(116,7,rust)
for(let i of [0,116,318,500,636])t(A[i][0],xx(i),924,20,i==116?rust:gray,true,mono,'center')
t('NASA catalog ID in chronological order',633,957,20,gray,false,'Liberation Sans','center')
let abs=d.map(Math.abs).sort((a,b)=>a-b)
t('Range  −1034 to +1063 s     •     Median absolute difference  '+abs[318]+' s     •     3,476 new moons',65,999,23,ink,true)
t('Tolerance in seconds',65,1047,22,gray);t('Matched eclipses',65,1082,22,gray)
;[300,600,900,1200,3600].forEach((v,i)=>{let x=370+165*i;t(String(v),x,1047,22,gray,false,mono,'center');t(abs.filter(n=>n<=v).length+':637',x,1082,24,teal,true,mono,'center')})
t('At ±1, ±2, ±3 and ±4 days, each shift yielded 0:637 matches within 3,600 s.',65,1130,25,ink,true)
rule(1156);title('C    |    Both dates shift by eight days',1201)
;[['NASA','25 May','2 June','493230','7 · 12 · 79'],['Essay text','28 May','5 June','493233','10 · 15 · 82']].forEach((r,i)=>{[65,285,514,751,918].forEach((x,j)=>{if(!i)t(['Source','Julian','Gregorian¹','Ordinal','Model²'][j],x,1244,21,gray,true);t(r[j],x,1282+i*37,24,i?rust:teal,true)})})
t('493233 − 493230 = 3 days. A uniform −3 day shift reduces essay agreement from 3:4 to 1:4.',65,1363,24,ink,true)
t('¹ Proleptic Gregorian.   ² Numeral · sign index · annual day under the saved 365-day model.',65,1400,21,gray)
rect(0,1425,1200,175,ink)
t('Scope and sources',65,1464,23,'#acdcd3',true)
t('NASA GSFC, Five Millennium Catalog of Solar Eclipses (07863–08499) and AstroPixels, Moon Phases.',65,1498,21,paper)
t('Both credit Fred Espenak. This tests timing consistency. Local visibility and prediction were untested.',65,1531,21,paper)
t('México Desconocido 172 (1991), indexed text. Original print reading unresolved. Code and hashes in archive.',65,1564,21,paper)
fs.writeFileSync('Eclipse_1351_Review.png',c.toBuffer('image/png'))
