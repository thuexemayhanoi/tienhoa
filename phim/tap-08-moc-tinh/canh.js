// Tập 8 · Bọ que thành Mộc Tinh
import {tap} from '/xuong/may/dao-dien.js';import {boQueLai,boCui,phuCui,riuTay,mon,gui,trungChon,ruoi,mangNam,dia,daNho} from '/tai-san/kho/lai.js';
const KHO_='BC30',RUNG='BC31',Q='SV44',tp=phuCui(),tg=phuCui({riu:0}),chau=phuCui({ao:'#c8743a'}),bb=boQueLai({bay:1}),l1=boQueLai({la:1}),l2=boQueLai({la:2});
const DEM=['#0f1a3a','#2a4a5a','#1c2a1c'];
const HD=mon('DC07',{dong:[['Thân cổ thụ nghìn năm',9],['Có mắt, có miệng',7],['Rễ lan khắp rừng',8],['Nhớ mặt người cầm rìu',9]],tong:'một nghìn năm'});
const dem=(...L)=>(x,W,H,t,d)=>{L.forEach(([s,a,X,m],i)=>{const u=t-a*d;if(u<0)return;const k=u<.25?1.5-.5*u/.25:1,al=i<L.length-1&&t>L[i+1][1]*d?.45:1;x.save();x.globalAlpha=al;x.translate(W*X,H*.345);x.scale(k,k);x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.font='900 150px Viet';x.lineWidth=34;x.strokeStyle='#160a0e';x.strokeText(s,0,0);x.fillStyle=m||'#ffd23c';x.fillText(s,0,0);x.restore();});};
export const THE=null;
export const CANH=tap([
{b:KHO_,v:[[Q,0,0,.9,1.15,.5,'nhun:.03 dua:.04']],c:'gan',h:'la:#c98a3a'},
{b:KHO_,v:[[gui,.75,0,.9,1.0,0,''],[tg,-.15,0,.9,1.05,.3,'cui gat:.22:2.4'],[Q,-1.05,0,1.2,.42,.6,'',{ic:[['!',.45]]}]],c:'gan:0+1',h:'la:#c98a3a'},
{b:KHO_,v:[[tp,.45,0,.6,1.05,-.45,'gat:.12:4',{ic:[['tim',.45]]}],[Q,-.62,0,1.2,.75,.8,'run',{ic:[['giot',.2]]}]],c:'gan:0+1',h:'la:#c98a3a'},
{b:RUNG,v:[['SV45',0,0,2.2,1.15,0,'moc',{toi:'#0a0f08'}]],c:'gan',h:'chop:#d8ffb0'},
{b:KHO_,v:[[Q,.15,0,.8,.95,.6,'nhun:.03'],[trungChon(5),-.8,0,1.3,.55,0,'moc@.35',{ic:[['tim',.6]]}]],c:'gan:0+1',h:'la:#c98a3a'},
{b:KHO_,v:[[boCui(8),0,0,.8,1.05,0,'moc',{ic:[['...',.5]]}]],c:'gan',h:'la:#c98a3a'},
{b:'BC05',v:[[Q,0,.92,.25,.62,.4,'vaoT nhun@.2',{ic:[['?',.35]]}]],c:'toan:0 / gan:0:.72@.4'},
{b:'BC19',v:[[Q,0,0,.8,1.1,.5,'run:.3 nghieng:.10',{ic:[['giot',.2],['giot',.45]]}]],c:'gan',h:'khoi'},
{b:'BC19',v:[['SV46',0,0,.8,1.1,0,'']],c:'gan',h:'bui'},
{b:'BC19',v:[['SV46',0,0,.8,1.15,0,'']],c:'gan:0:1.05',h:'mua'},
{b:KHO_,v:[[Q,0,0,.9,1.05,.6,'phong:.8:1.4 nga@.45',{mau:['#ffffff','#b08a5a','#8a6a48'],ic:[['z',.7]]}]],c:'gan',h:'la:#c98a3a toi:.10'},
{b:KHO_,v:[[gui,.35,0,1.0,1.15,0,'nhun@.6'],[Q,.35,1.0,1.0,.55,.6,'roi@.35',{mau:'#a8804f',r:[1.3,0,0]}],[tg,-.65,0,.7,1.05,.5,'gat:.14:4',{ic:[['tim',.45]]}]],c:'gan:0+2',h:'la:#c98a3a'},
{b:KHO_,v:[[gui,0,0,.9,1.35,0,'dua:.06:3'],[Q,0,.95,.9,.62,.5,'dua:.06:3 nhun@.5',{r:[.9,0,0],ic:[['...',.15],['!',.55]]}]],c:'gan:0+1',h:'la:#c98a3a'},
{b:'BC09',v:[['SV47',0,0,1.6,1.05,.1,'dua:.04']],c:'gan'},
{b:'BC09',v:[['SV47',0,0,1.6,1.05,.1,'giat:.35@.72'],[ruoi,.05,1.0,2.35,1.1,0,'vong:.35:5',{den:.74}]],c:'gan:0:1.05',h:'chop@.72 rung@.72',ve:dem(['1',.28,.24],['2',.58,.76,'#ff4a3c'])},
{b:'BC09',v:[['SV47',0,0,1.6,1.05,.1,'nhun:.03',{ic:[['tien',.75]]}]],c:'gan:0:1.05',ve:dem(['3',.08,.20],['4',.2,.5],['5',.32,.80,'#ff4a3c'])},
{b:KHO_,v:[[bb,-.45,0,1.0,.95,.7,'dam:.5@.55'],[tg,.62,0,.6,1.05,-.6,'cui giat@.62 run@.62 raP:3@.82',{ic:[['!',.64]]}]],c:'gan:0+1',h:'chop@.62 rung@.62',ve:dem(['1',.3,.24],['2',.48,.5],['CHỘP!',.62,.5,'#ff4a3c'])},
{b:KHO_,v:[[bb,0,0,.8,1.0,.3,'gat:.05:6',{ic:[['...',.55]]}],[dia,0,.02,2.05,1.3,0,'']],c:'gan:0+1',ve:dem(['1',.15,.18],['2',.27,.34],['3',.39,.5],['4',.51,.66],['5',.63,.82,'#6fdc7a'])},
{b:RUNG,v:[['SV48',0,0,2.6,1.15,.1,'nhun:.03']],c:'gan',h:'bui'},
{b:DEM,v:[[mangNam,0,.02,0,1.0,0,'phong:1.35:4'],['DC31',-1.1,0,-1.0,.62,0,''],['DC31',1.15,0,-.8,.7,1,''],['DC31',.1,0,-1.7,.75,2,'']],c:'gan:0+1+2:1.1',h:'bui:#ffe6a0'},
{b:DEM,v:[[mangNam,0,.02,.4,1.0,0,'moc'],[l1,0,0,.4,1.15,.5,'nhun:.02',{ic:[['!',.55]]}]],c:'gan:1:.9',h:'bui:#ffe6a0'},
{b:DEM,v:[['DC31',-.72,0,-.2,.85,0,'lac:.25:7',{ic:[['gian',.15]]}],['DC31',.72,0,-.2,.85,1,'lac:.25:8',{ic:[['gian',.35]]}],[l1,0,0,1.4,.62,.2,'',{ic:[['...',.5]]}]],c:'gan:0+1+2',h:'bui:#bfd8ff toi:.10'},
{b:RUNG,v:[[l1,0,0,2.4,.95,.5,'nhun:.02',{den:.5}],[l2,0,0,2.4,1.05,.5,'nhun:.02',{tu:.5}]],c:'gan:1',h:'la:#8fc84a chop:#d8ffb0@.5'},
{b:['#3f9fc8','#cfe8c0','#6f9a4a'],v:[[l2,0,0,.6,.95,.6,'nhun:.03',{den:.34}],['DC31',0,0,.4,.75,0,'moc@.34',{tu:.34,den:.68}],['SV45',0,0,.4,1.0,0,'moc@.68',{tu:.68,p:{nham:1}}]],c:'gan:2',h:'la:#8fc84a chop:#d8ffb0@.34 chop:#d8ffb0@.68'},
{b:RUNG,v:[['SV45',0,0,2.2,1.05,0,'nhun:.015',{p:{nham:1}}],['SV19',.05,1.55,2.35,.42,.2,'moc@.25',{}],['SV48',-.85,0,2.6,.45,.3,'moc@.5']],c:'gan:0+1+2',h:'la:#8fc84a tuyet@.5'},
{b:RUNG,v:[['SV45',.35,0,1.8,1.05,-.15,'',{p:{nham:1}}],[chau,-.65,0,2.7,.85,.6,'vaoT:2.4 gat:.12:4@.45',{ic:[['tim',.55]]}]],c:'gan:0+1',h:'bui'},
{b:RUNG,v:[['SV45',0,0,2.2,1.1,0,'nhun:.01',{p:{nham:1},den:.42}],['SV45',0,0,2.2,1.1,0,'nhun:.02',{p:{nham:0},tu:.42}]],c:'can:0:.72',h:'chop:#ffe27a:.5@.42 rung:.10@.42'},
{b:RUNG,v:[['SV45',-.4,0,1.6,1.0,.2,'',{p:{nham:.1}}],[chau,.35,0,2.7,.82,.4,'giat:.5 raP:5@.28 nhay:.15:.3',{ic:[['!',.05]],den:.62}],[riuTay,.35,.35,2.8,.72,0,'nga:1@.3',{tu:.28}]],c:'gan:0+2',h:'rung@.05'},
{b:'BC05',v:[[HD,0,.1,1.6,1.15,0,'moc']],c:'gan:0:1.62'},
{b:RUNG,v:[['SV45',0,0,2.2,1.15,0,'moc nhun:.02']],c:'gan',h:'chop:#d8ffb0@.4 sao@.4 rung@.4',ten:['MỘC TINH']},
{b:RUNG,v:[['SV45',0,.0,1.0,1.0,0,'',{}],['HU20',-.55,.0,2.9,.62,0,''],['NG01',.55,0,2.9,.82,2.7,'cui gat:.25:1.6']],c:'gan:0+1+2',h:'bui khoi:#e8e4dc'},
{b:'BC18',v:[['SV45',0,0,.4,1.0,0,'dua:.03',{ic:[['tim',.4]]}],['SV19',-.8,0,1.4,.8,.4,'nhay:.12:.4'],[Q,.85,0,1.3,.5,-.5,'nhun:.03']],c:'gan:0+1+2',h:'la:#8fc84a'},
{b:KHO_,v:[[Q,-.2,0,.9,1.1,.5,'nhun:.03',{ic:[['?',.45]]}]],c:'gan',h:'la:#c98a3a'},
{b:RUNG,v:[['SV45',0,0,2.2,1.05,.5,'dua:.05:5',{ic:[['tim',.4],['sao',.6]]}],[riuTay,-.62,.55,2.75,.85,0,'dua:.35:6 dam:.3']],c:'gan:0+1',h:'bui'}]);
