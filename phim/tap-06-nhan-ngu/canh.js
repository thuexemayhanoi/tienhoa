// Tập 6 · Khỉ thành nhân ngư
import {tap} from '/xuong/may/dao-dien.js';import {khiLai,mon,quaDua,cayDua,beDa,bienDem,longDay,luoc,boBien,mauGiay} from '/tai-san/kho/lai.js';
const BO='BC27',BIEN='BC24',RAN='BC26',DEM=bienDem(),K='SV34',B=[beDa(1.35,3,'#6a6670','#8a8a94'),0,.42,.9,1,0,''],B2=[beDa(1.5,3,'#3a4468','#5a6a92'),0,.42,.9,1,0,''],Y=.42;
const kb=khiLai({bong:1}),kk=khiLai({bong:1,kinh:1}),kbu=khiLai({bung:1,kinh:1}),ke=khiLai({duoi:1,kinh:1}),kt=khiLai({duoi:1,toc:1});
const HD=mon('DC07',{dong:[['Có tay, có tóc',7],['Nửa dưới là đuôi cá',9],['Ngồi hát trên mỏm đá',8],['Làm thủy thủ mất ngủ',9]]});
const song=(x,W,H,t,d)=>{x.save();x.lineCap='round';for(let i=0;i<5;i++){const u=(t*.55+i/5)%1;x.globalAlpha=.85*(1-u);x.strokeStyle='#fff6c8';x.lineWidth=11-6*u;x.beginPath();x.arc(W*.60,H*.455,40+u*330,-.42,.42);x.stroke();}const k=Math.min(1,t/.4);x.globalAlpha=1;const g=x.createRadialGradient(W*.865-7,H*.455-8,2,W*.865,H*.455,24);g.addColorStop(0,'#fff');g.addColorStop(.5,'#b8c4cc');g.addColorStop(1,'#5a6872');x.fillStyle=g;x.beginPath();x.arc(W*.865,H*.455,23*k,0,7);x.fill();x.strokeStyle='#ffd23c';x.lineWidth=7;x.setLineDash([14,10]);x.beginPath();x.arc(W*.865,H*.455,46+5*Math.sin(t*6),0,7);x.stroke();x.restore();};
export const THE=null;
export const CANH=tap([
{b:BO,v:[[()=>cayDua({h:3.3,qua:2}),-1.0,0,.4,1,0,''],[K,-.05,2.05,.85,.85,.1,'lac:.3:5 xuong:2.6@.62',{ic:[['!',.35]]}],[quaDua,.42,2.15,1.0,1,0,'xuong:2.9@.3 gio:.2@.3']],c:'gan:1+2:.8'},
{b:BIEN,v:[[quaDua,-.72,.0,1.9,1.35,0,'boi:.7'],[K,.35,.05,1.9,.95,-.1,'xuong:.75 run',{ic:[['!',.2],['giot',.45]]}]],c:'gan:0+1',h:'bot:#dff6ff'},
{b:RAN,v:[[K,0,.75,.9,1.05,0,'gio:.45 run:.5',{ic:[['giot',.1],['?',.45]]}],['SV33',0,1.35,.2,.42,1.4,'vong:1.35:2.6']],c:'gan:0:.9',h:'bot'},
{b:DEM,v:[B2,['SV35',0,Y+.55,1.0,1.0,.1,'moc dua:.06',{toi:'#070a24'}]],c:'gan:1',h:'chop:#fff2c0 bui'},
{b:BIEN,v:[[K,.15,-.32,2.2,1.05,.5,'boi:1.2 lac:.6:9',{ic:[['giot',.2]]}],['SV49',-.95,.55,.9,.62,.6,'dua:.05',{ic:[['...',.4]]}]],c:'gan:0+1',h:'bot:#dff6ff'},
{b:BO,v:[['DC05',0,.05,-.5,1,0,''],[K,0,.95,-.05,.85,0,'vaoT nhun@.2',{ic:[['?',.35]]}]],c:'gan:0:.95 / gan:1:.85@.45',h:'bui'},
{b:BO,v:[B,[K,0,Y,.95,1.15,0,'run:1.6',{mau:['#ffffff','#b8d4ea'],ic:[['giot',.1],['giot',.3]]}]],c:'gan:1',h:'tuyet'},
{b:BIEN,v:[['SV36',0,.10,1.9,1.3,.4,'boi:.7']],c:'gan'},
{b:['#3a6a8a','#bfe0e6','#8a6a4a'],v:[[longDay,0,.5,.2,1.05,.25,'dua:.05']],c:'cao',h:'bui'},
{b:BO,v:[B,[kb,0,Y,.95,1.1,0,'phong:1.0 moc nhun',{ic:[['sao',.4],['sao',.55]]}]],c:'gan:1',h:'sao@.1'},
{b:BO,v:[B,[kb,-.12,Y,.9,1.05,.15,'gat:.10:5',{ic:[['tim',.3],['tim',.55]]}],[luoc,.42,Y+.55,1.35,.62,-.4,'dam:.5 dua:.3:6']],c:'gan:1',h:'bui'},
{b:BIEN,v:[['HU01',0,-.05,1.9,.9,0,''],[kb,0,-.05,1.9,1.0,0,'nhay:.20:.45',{ic:[['!',.3],['giot',.1]]}]],c:'gan:1',h:'bot:#dff6ff'},
{b:BO,v:[['SV37',0,.10,.7,1.05,.45,'nhun:.03']],c:'gan'},
{b:'BC07',v:[['SV37',0,2.0,.2,.95,.9,'xuong:1.1 boi:.4',{r:[.55,0,0]}]],c:'gan',h:'bot toi:.08'},
{b:RAN,v:[[kk,0,1.7,.9,1.0,0,'xuong:1.0 boi:.5',{den:.6}],[kk,0,.35,.9,1.0,.2,'nhun:.03',{tu:.6,ic:[['z',.66],['z',.78]]}]],c:'gan:0:.85 / gan:1:.9@.6',h:'bot'},
{b:RAN,v:[[kbu,0,.3,.9,1.15,0,'nhun:.07',{ic:[['!',.35],['...',.6]]}]],c:'gan',h:'bot'},
{b:RAN,v:[[kbu,.55,.75,1.0,.78,.6,'boi:1.2 run:.6',{ic:[['giot',.15],['!',.4]]}],['SV33',-.75,1.35,-.4,.8,1.1,'vaoT:3 boi:.4']],c:'gan:0+1',h:'bot'},
{b:RAN,v:[['SV38',0,1.45,.6,1.25,.5,'boi']],c:'gan',h:'bot'},
{b:RAN,v:[['SV38',-.52,1.2,.6,.92,1.25,'boi:.25'],[quaDua,1.05,1.2,.6,.001,0,'']],c:'gan:0+1:1.0',h:'bot',ve:song},
{b:RAN,v:[[kbu,0,.45,.9,1.05,0,'run@.25',{den:.55}],[ke,0,.45,.9,1.1,0,'nhun',{tu:.55,ic:[['!',.6]]}]],c:'gan:1',h:'bot chop@.55 sao@.55 rung@.55'},
{b:RAN,v:[[ke,.15,1.0,1.0,1.05,.9,'quaP:.55 boi:.6'],['SV33',-1.25,1.45,-1.0,.7,1.1,'vaoT:2 raT:2@.6',{ic:[['?',.55]]}]],c:'gan:0',h:'bot net'},
{b:BO,v:[[()=>cayDua({h:3.0,qua:3}),.62,0,-1.2,1,0,''],B,[ke,-.2,Y,1.1,.95,.45,'ngua:.30@.2',{ic:[['...',.35],['giot',.6]]}]],c:'gan:2:.8'},
{b:DEM,v:[[()=>cayDua({h:3.0,qua:3}),.95,.1,-1.0,.95,0,''],B2,[kt,-.1,Y,1.0,1.0,.4,'ngua:.25 dua:.05:1.4',{ic:[['vo',.3]]}]],c:'lao:2',h:'bui'},
{b:DEM,v:[B2,[kt,0,Y,1.0,1.1,.1,'dua:.12:3 ngua:.15',{ic:[['not',.05,-.5],['not',.25,.5],['not',.45]]}]],c:'gan:1',h:'bui'},
{b:bienDem({trang:2.4}),v:[['DC24',0,.02,1.0,1.15,.35,'boi:.35'],['NG09',-.28,.14,1.0,.82,.4,'dua:.05',{ic:[['?',.3]]}],['NG09',.38,.14,1.0,.82,-.2,'dua:.05',{le:1.3,ic:[['tim',.55]]}]],c:'gan:1+2:1.05',h:'khoi:#cfd8f0'},
{b:DEM,v:[[()=>cayDua({h:3.0,qua:4}),1.0,.1,-.8,.95,0,''],B2,[kt,-.25,Y,1.0,1.0,.5,'dua:.10:5 dam:.6',{ic:[['!',.3,.5],['gian',.55,.4]]}]],c:'gan:2 / gan:0+2:.95@.5'},
{b:bienDem({trang:2.4}),v:[['DC24',0,.02,.6,1.15,.35,'boi:.3'],['NG09',0,.14,.7,.95,0,'gat:.10:3',{ic:[['tim',.2],['tim',.5]]}],...[[-.85,1.35],[.85,1.5],[-.6,2.05],[.7,2.25],[.05,2.5]].map(([x,y],i)=>[mauGiay('THƠ/SỐ '+(i*2+2),{w:.52,h:.42}),x,y,.9,1,0,'moc@'+(.15+.1*i)+' bay:.08 dua:.12'])],c:'gan:1+2+3+5'},
{b:'BC05',v:[[HD,0,.1,1.6,1.15,0,'moc']],c:'gan:0:1.62'},
{b:DEM,v:[B2,['SV35',0,Y+.55,1.0,1.1,0,'moc dua:.06']],c:'gan:1',h:'chop:#bff0ff@.4 sao@.4 rung@.4',ten:['NHÂN NGƯ']},
{b:BO,v:[B,[boBien,-.05,Y,1.0,.95,.3,'nhun:.03',{ic:[['?',.6]]}],['NG09',-1.0,.1,1.5,.9,.9,'ngua:.1',{ic:[['tim',.15],['tim',.35]]}]],c:'gan:1+2'},
{b:BO,v:[B,[K,-.32,Y,1.0,1.0,.55,'dam:.6',{ic:[['gian',.15],['!',.45]]}],[quaDua,.62,Y,1.3,1.15,0,'giat:.15']],c:'gan:1+2'},
{b:BO,v:[[()=>cayDua({h:3.1,qua:4}),.35,.1,-.6,1,0,'lonlen:1.0 moc'],['SV35',-.55,.52,1.5,.62,.5,'boi:.3 ngua:.25',{ic:[['giot',.3],['vo',.55]]}]],c:'gan:0+1:1.05',h:'bui'}]);
