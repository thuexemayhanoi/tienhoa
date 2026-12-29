// Tập 9 · Chó hoang thành chó ba đầu Cerberus
import {tap,cot} from '/xuong/may/dao-dien.js';import {choDau,mon,beDa,xuong_,mauGiay,chuotNhat,daNho,maTrang,danLia,banhMat,ranHaiDau,dia} from '/tai-san/kho/lai.js';
const C1=choDau(1),C1k=choDau(1,{khep:.35}),C2=choDau(2),C3=choDau(3),CUA='BC32',HANG='BC14',NUI='BC17',B=[beDa(1.4,3),0,.55,.9,1,0,''],Y=.55,NHIET=['#0a0a3a','#2a1a6a','#141048'];
const HD=mon('DC07',{dong:[['Ba cái đầu',9],['Không ngủ hết bao giờ',8],['Nhìn thấu, ngửi thấu',7],['Canh đúng một cái cửa',9]],tong:'một cục xương'});
const cung=(x,W,H,t,d)=>{const u=Math.min(1,t/1.2),a0=-Math.PI/2;x.save();x.translate(W/2,H*.40);x.lineCap='round';x.lineWidth=22;x.strokeStyle='rgba(20,10,6,.55)';x.beginPath();x.arc(0,0,330,a0-2.356*u,a0+2.356*u);x.stroke();x.lineWidth=13;x.strokeStyle='#ffd23c';x.beginPath();x.arc(0,0,330,a0-2.356*u,a0+2.356*u);x.stroke();for(const s of[1,-1]){const a=a0+s*2.356*u;x.save();x.translate(330*Math.cos(a),330*Math.sin(a));x.rotate(a+s*Math.PI/2);x.fillStyle='#ffd23c';x.beginPath();x.moveTo(44,0);x.lineTo(-12,-32);x.lineTo(-12,32);x.fill();x.restore();}x.restore();};
export const THE=null;
export const CANH=tap([
{b:'BC15',v:[['SV49',-.1,0,1.2,1.05,.1,'diP:.5',{ic:[['?',.35]]}]],c:'gan'},
{b:NUI,v:[B,['SV49',0,Y,.9,1.05,.5,'nhun:.03',{ic:[['tim',.4]]}]],c:'gan:1',h:'tan'},
{b:'BC15',v:[['SV49',-.55,0,2.0,.85,2.6,'run:.5',{ic:[['!',.15]]}],[xuong_,.42,.75,1.4,1.5,.2,'moc@.55 bay:.06',{ic:[['tim',.65]]}]],c:'gan:0+1:1.05',h:'toi:.22'},
{b:CUA,v:[['SV50',0,0,1.4,1.1,0,'moc',{toi:'#0c0412'}]],c:'gan',h:'chop:#ff9ad0 tan'},
{b:CUA,v:[[C1k,0,0,1.4,1.05,.2,'gat:.22:2.2 dua:.05:1.6',{ic:[['z',.15],['z',.4]]}]],c:'gan'},
{b:'BC05',v:[['SV49',0,.92,.25,.85,0,'vaoT nhun@.2',{ic:[['?',.35]]}]],c:'toan:0 / gan:0:.9@.4'},
{b:'BC09',v:[['SV51',0,.05,1.5,1.2,.4,'']],c:'gan'},
{b:'BC09',v:[['SV51',.0,.05,1.5,1.3,.15,''],['SV51',-1.15,.05,.4,.8,.5,'',{le:1}],['SV51',1.1,.05,.2,.8,-.4,'',{le:2}]],c:'gan:0:.95'},
{b:CUA,v:[[C1,0,0,1.4,1.1,.25,'nhay:.06:.5',{p:{ngu:1,sua:1},ic:[['z',.1,-.6],['!',.3,.6],['z',.5,-.6]]}]],c:'gan',h:'rung:.03'},
{b:CUA,v:[[C1,-.42,0,1.2,.95,.45,'gat:.12:5',{ic:[['gian',.55]]}],[mauGiay('AI ĂN HẾT/CƠM CỦA TAO?',{w:1.0,h:.66}),.62,.45,1.5,1,-.12,'moc@.25']],c:'gan:0+1'},
{b:HANG,v:[['SV54',0,0,.8,1.15,.2,'']],c:'gan',h:'toi:.12'},
{b:NHIET,v:[['SV54',-.4,0,.3,.85,.5,'',{mau:'#4a5ad8'}],[chuotNhat,.45,.02,1.3,1.35,-.3,'diT:.35',{mau:'#ff8a1a',ic:[['!',.45]]}]],c:'gan:0+1',h:'bui:#ff7a3a'},
{b:NHIET,v:[[C1,-.15,0,.5,1.05,.35,'gat:.06:4',{mau:'#ff7a2a',ic:[['!',.3]]}],[chuotNhat,.85,.02,1.2,1.1,-.4,'nhun',{mau:'#ffd23c'}],[maTrang,-1.0,.0,-.4,.8,.3,'',{mau:'#5a7aff'}]],c:'gan:0+1+2',h:'bui:#ff7a3a'},
{b:NUI,v:[B,[C1,-.32,Y,.9,.95,.7,'nhay:.08:.3 lac:.5:3',{p:{sua:1,vay:1},ic:[['!',.05],['!',.35,.6]]}],[daNho(.24,'#ff6a2a'),.62,Y,1.35,1.2,0,'']],c:'gan:1+2',h:'tan rung:.03'},
{b:'BC29',v:[['SV53',0,0,.4,1.1,.35,'']],c:'gan',h:'bui'},
{b:'BC29',v:[['SV53',0,.85,-.2,.85,.3,'gat:.05:3']],c:'gan:0:.85',ve:cot([['Voi',1948,'#7a8aa8'],['Chó',811,'#c98a4a'],['Người',396,'#e0a878']],{y:.675})},
{b:CUA,v:[[C1,-.25,0,1.3,1.0,.6,'gat:.10:14',{ic:[['tim',.45]]}],[dia,.62,.02,1.8,1.3,0,'moc@.35']],c:'gan:0+1',h:'bui:#ffe6a0'},
{b:NUI,v:[B,[C1k,0,Y,.9,1.05,.3,'run ngua:.2',{ic:[['x',.15],['giot',.35],['giot',.5]]}]],c:'gan:1',h:'khoi:#b8c84a tan rung:.02'},
{b:'BC31',v:[['SV52',0,0,2.2,1.1,0,'']],c:'gan',h:'bui'},
{b:'BC31',v:[['SV52',0,.0,2.2,1.0,0,'lac:.10:2']],c:'gan:0:.92',ve:cung},
{b:CUA,v:[[C1,0,0,1.4,1.1,.1,'xoan:2.5 run@.6',{ic:[['sao',.5],['sao',.55],['?',.65]]}]],c:'gan'},
{b:'BC18',v:[[ranHaiDau,0,.02,.8,1.0,0,'dua:.05:5',{ic:[['gian',.35]]}],[dia,0,.02,2.0,1.1,0,'']],c:'gan:0+1',h:'la:#9fc85a'},
{b:CUA,v:[[C1,0,0,1.4,1.0,.1,'nhun:.02',{den:.34}],[C2,0,0,1.4,1.03,.0,'nhun:.03',{tu:.34,den:.66,ic:[['!',.4]]}],[C3,0,0,1.4,1.06,.0,'nhun:.03',{tu:.66,ic:[['sao',.72]]}]],c:'gan:2',h:'chop@.34 chop@.66 sao@.66'},
{b:CUA,v:[[C3,0,0,1.0,.98,0,'gat:.12:8',{ic:[['gian',.4]]}],['DC32',0,0,2.2,1.0,0,'giat:.12@.3']],c:'gan:0+1'},
{b:CUA,v:[[C3,.35,0,.9,.9,-.2,'nhun:.015',{p:{ngu:2},ic:[['z',.1],['z',.35]]}],[maTrang,-.85,0,1.9,.85,.8,'quaP:.35 nhun:.03',{ic:[['...',.4]]}]],c:'gan:0+1',h:'toi:.18'},
{b:CUA,v:[[C3,.2,0,1.0,1.0,-.15,'nhay:.10:.33',{p:{sua:1},ic:[['!',.05,-.7],['!',.33,.7],['!',.62]]}],[maTrang,-.75,0,2.0,.7,-.6,'giat:.4 raT:4@.4']],c:'gan:0',h:'net rung:.07@.05 rung:.07@.33 rung:.05@.62 chop@.05'},
{b:'BC05',v:[[HD,0,.1,1.6,1.15,0,'moc']],c:'gan:0:1.62'},
{b:CUA,v:[['SV50',0,0,1.3,1.1,0,'moc nhun:.02']],c:'gan',h:'chop:#ff9ad0@.4 sao@.4 rung:.12@.4 tan',ten:['CERBERUS']},
{b:CUA,v:[['SV50',0,0,.8,.95,0,'dua:.06:2.4',{ic:[['tim',.45],['z',.65]]}],[danLia,-.72,0,2.0,.72,.2,'dua:.06:4',{ic:[['not',.1],['not',.3]]}],[banhMat,.62,0,2.1,1.35,0,'roi@.45']],c:'gan:0+1+2'},
{b:'BC33',v:[['SV49',0,0,1.0,1.1,.5,'gat:.12:6',{ic:[['tim',.35]]}],[dia,.55,.02,1.75,1.1,0,'']],c:'gan:0+1'},
{b:CUA,v:[['SV50',0,0,1.2,1.05,0,'nhun:.015',{ic:[['?',.15,-.6],['?',.3,.6],['...',.55]]}]],c:'gan:0:1.0',h:'tan'}]);
