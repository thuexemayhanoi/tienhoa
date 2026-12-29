// Tập 7 · Dê núi thành Chimera
import {tap,cot} from '/xuong/may/dao-dien.js';import {deLai,mon,matDap,matCo,daNho,beGo,binhGom,teBao,vali,dia} from '/tai-san/kho/lai.js';
const CO='BC29',D='SV39',d1=deLai({ran:1}),d2=deLai({ran:1,nanh:1}),d3=deLai({ran:1,nanh:1,bom:1});
const HD=mon('DC07',{dong:[['Đằng trước: sư tử',8],['Ở giữa: dê',7],['Cái đuôi: rắn',7],['Thở ra lửa',9]],tong:'họp chưa xong'});
const ngam=(x,W,H,t)=>{const X=W*(.5+.17*Math.sin(t*3)),Y=H*(.47+.05*Math.sin(t*4.3)),R=120;x.save();x.strokeStyle='#ff3b2f';x.lineWidth=12;x.beginPath();x.arc(X,Y,R,0,7);x.stroke();for(let i=0;i<4;i++){const a=i*Math.PI/2;x.beginPath();x.moveTo(X+Math.cos(a)*R*.6,Y+Math.sin(a)*R*.6);x.lineTo(X+Math.cos(a)*R*1.35,Y+Math.sin(a)*R*1.35);x.stroke();}x.fillStyle='#ff3b2f';x.beginPath();x.arc(X,Y,13,0,7);x.fill();x.restore();};
export const THE=null;
export const CANH=tap([
{b:CO,v:[[D,0,0,.9,1.1,.2,'diP:.55 gat:.06:9']],c:'gan',h:'bui'},
{b:CO,v:[[matCo(6),0,.55,-.1,1.35,0,'moc@.25'],[D,0,0,1.5,.8,.4,'gat:.08:8']],c:'gan:1:.62',h:'bui toi:.12'},
{b:CO,v:[[D,0,0,.9,1.15,.25,'gat:.07:10',{ic:[['?',.2,-.5],['?',.45,.5]]}]],c:'can:0:.72',h:'bui'},
{b:CO,v:[['SV40',0,0,.7,1.1,1.0,'moc',{toi:'#1a0c06'}]],c:'gan',h:'chop:#ffcf7a tan'},
{b:matDap,v:[[D,-.55,.35,0,.62,1.4,''],[D,.55,1.15,-.08,.62,-1.3,'gat:.08:6',{le:1}],[D,-.35,1.95,-.16,.62,1.4,'',{le:2}],[D,.62,2.7,-.24,.62,1.2,'gat:.08:5',{le:.4}]],c:'gan:0+1+2:1.3',h:'bui'},
{b:matDap,v:[[D,-.05,.9,.1,1.0,2.35,'gat:.10:9 dua:.03',{ic:[['tim',.35],['tim',.6]]}]],c:'gan'},
{b:CO,v:[[daNho(.55,'#a89a80',{det:.5}),0,0,.8,1.1,0,''],[D,0,.52,.8,.95,.6,'nhay:.35:.45 nhun:.02',{ic:[['sao',.55]]}].map((x,i)=>i===6?'roi@.15':x)],c:'gan:0+1',h:'bui@.2'},
{b:'BC05',v:[[D,0,.92,.25,.82,0,'vaoT nhun@.2',{ic:[['!',.15],['?',.45]]}]],c:'toan:0 / gan:0:.9@.4'},
{b:'BC19',v:[['SV43',0,0,.7,1.1,.25,'']],c:'gan',h:'khoi'},
{b:'BC19',v:[['SV43',-.62,0,.4,.85,.9,'dam:.7@.3'],['NG05',.72,0,.8,1.0,-.6,'giat:.4@.35 nghieng:-.2@.4',{ic:[['!',.38]]}]],c:'gan:0+1',h:'chop:#f2ffb0@.35 sao:#eaff7a@.35'},
{b:'BC19',v:[['SV43',0,0,.7,1.05,0,'lac:.35:3']],c:'gan',ve:ngam},
{b:CO,v:[[D,0,0,.8,1.0,1.05,'nhun',{den:.5}],[d1,0,0,.8,1.0,1.05,'nhun',{tu:.5,ic:[['!',.55]]}]],c:'gan:1',h:'chop@.5 sao@.5'},
{b:CO,v:[[d1,0,0,.8,1.05,.85,'lac:.12:5',{p:{cai:1},ic:[['gian',.35,-.6],['?',.2,.6]]}]],c:'gan',h:'bui'},
{b:CO,v:[['SV41',0,0,.8,1.2,.6,'di']],c:'gan',h:'bui'},
{b:CO,v:[['SV41',0,.75,.4,1.0,.5,'gat:.12:6']],c:'gan:0:.95',ve:cot([['Komodo',39,'#8a7a5a','yếu'],['Cá sấu',254,'#4f8f4a','hơn 6 lần']])},
{b:CO,v:[['SV41',0,0,.8,1.2,.35,'ngua:.12',{ic:[['giot',.1,-.4],['giot',.25,.4],['x',.62]]}]],c:'gan',h:'bui:#8fe05a'},
{b:CO,v:[[d2,-.62,0,.9,.95,1.2,'lao:0 dam:.8@.2'],['SV42',.62,0,.5,.95,-.9,'nhun:.0',{ic:[['?',.35],['...',.6]]}]],c:'gan:0+1',h:'chop@.22 rung@.22'},
{b:CO,v:[[d2,0,0,.8,1.1,.3,'gat:.09:14',{ic:[['...',.2],['giot',.5]]}]],c:'can:0:.72',h:'bui'},
{b:CO,v:[['SV42',0,0,.7,1.1,.35,'']],c:'gan',h:'bui'},
{b:CO,v:[[beGo('BỜM SẪM'),-.72,0,.1,1,0,''],['SV42',-.72,.14,.0,.78,.1,'',{mau:'#a07858',p:{},ic:[['x',.45]]}],[beGo('BỜM NHẠT'),.72,0,.1,1,0,''],['SV42',.72,.14,.0,.78,-.1,'',{ic:[['tim',.5]]}],['SV42',.0,0,2.3,.52,2.6,'vaoP:2 di']],c:'gan:0+1+2+3'},
{b:CO,v:[[d3,0,0,.8,1.1,.25,'moc nhun:.03',{ic:[['sao',.3],['sao',.45]]}]],c:'gan',h:'chop sao'},
{b:CO,v:[[d3,0,0,.8,1.05,.7,'run@.3',{den:.55}],['SV40',0,0,.7,1.05,.9,'nhun',{tu:.55,ic:[['?',.6],['!',.7]]}]],c:'gan:1',h:'chop@.55 sao@.55 rung@.55'},
{b:'BC18',v:[['SV22',0,.05,.9,1.35,-.6,'nhun:.03']],c:'gan',h:'la:#9fc85a'},
{b:CO,v:[['SV40',-.72,0,.5,.92,1.35,'run@.35'],['HU14',.72,.62,.85,.62,0,'moc@.35 run',{tu:.33}]],c:'gan:0+1',h:'chop:#ffcf7a@.35 rung:.08@.35 tan@.35'},
{b:CO,v:[['SV40',0,0,.8,.95,.7,'',{ic:[['...',.4]]}],['HU18',-1.05,0,.2,.6,0,'nhun'],['HU18',1.05,0,.0,.7,0,'nhun'],['HU18',.55,0,-1.0,.55,0,'nhun']],c:'gan:0',h:'khoi:#6a5a50 tan'},
{b:CO,v:[['SV40',0,0,.7,1.1,.75,'lac:.10:7 run:.5',{ic:[['gian',.1,.6],['?',.3,-.6],['z',.5]]}]],c:'gan / vong@.5',h:'bui'},
{b:CO,v:[['SV42',-.5,0,.6,.85,0,'diP:.9'],[vali,.15,0,1.0,.9,.4,'quaP:.9 nhun'],['SV42',-1.5,0,-.3,.75,0,'diP:.9',{le:.7,ic:[['gian',.3]]}],[vali,-.95,0,.2,.8,.4,'quaP:.9 nhun']],c:'gan:0+1+2:1.05',h:'bui'},
{b:'BC05',v:[[HD,0,.1,1.6,1.15,0,'moc']],c:'gan:0:1.62'},
{b:CO,v:[['SV40',0,0,.7,1.15,.75,'moc nhun:.02']],c:'gan',h:'tan chop:#ffcf7a@.4 sao@.4 rung@.4',ten:['CHIMERA']},
{b:['#2a4a6a','#e0c9a0','#8a6a4a'],v:[[binhGom,0,0,.2,1.05,0,'moc']],c:'gan',h:'bui:#fff2c8'},
{b:['#2a5a8a','#a8dce6','#4f8fa8'],v:[[teBao,0,.25,.2,1.05,0,'moc nhun:.02']],c:'gan',h:'bui'},
{b:'BC28',v:[[D,0,.30,1.0,1.1,.5,'gat:.06:6']],c:'gan',h:'bui'},
{b:CO,v:[['SV40',-.1,0,.6,1.0,.75,'lac:.08:6',{ic:[['?',.1,.6],['...',.35,-.6],['gian',.55]]}],[dia,.75,0,1.5,1.2,0,'']],c:'gan:0+1',h:'bui'}]);
