// Tập 2 · Cáo đỏ thành hồ ly chín đuôi
import {tap,laBan} from '/xuong/may/dao-dien.js';import {caoDuoi,daNho,mon,chuotNhat,quanTra,nuocDang} from '/tai-san/kho/lai.js';
const H='BC14',c1=caoDuoi(1),tr=caoDuoi(1,{trui:1}),W=n=>caoDuoi(n,{trang:1}),CO=['#3f9fc8','#cfe6c0','#8fb85a'],D=daNho(.42,'#6f6a62');
const HD=mon('DC07',{dong:[['Ở trong hang đá',6],['Biến hình chớp mắt',8],['Lông trắng muốt',7],['Chín cái đuôi',9]]});
export const THE=null;
export const CANH=tap([
{b:'BC15',v:[[c1,-.5,0,1.0,1,0,'vaoT:3 diP:.7'],[chuotNhat,.95,0,1.3,1.1,0,'vaoT:2 diP:.8',{ic:[['!',.2]]}]],c:'giua:0+1'},
{b:H,v:[[c1,0,0,.6,1,2.6,'run@.2'],[D,-.7,0,1.2,1.2,0,'roi@.05'],[D,.6,0,1.3,1.5,1,'roi@.14'],[D,.05,0,1.7,1.1,2,'roi@.22']],c:'giua:0',h:'rung@.1 rung@.2 chop:#1a120c:1@0 khoi:#8a7f70'},
{b:H,v:[[c1,0,0,.8,1,0,'lac:.25:3',{ic:[['?',.15,-.4],['?',.35,.4]]}]],c:'can',h:'toi:.55'},
{b:'BC15',v:[['SV12',0,0,.6,1.15,0,'moc',{toi:1}]],c:'gan',h:'chop:#fff0c0'},
{b:H,v:[[c1,-.7,0,.7,1,1.1,'vaoT:1.2 lao:.3@.5 giat@.55',{ic:[['sao',.6],['sao',.68],['sao',.76]]}],[daNho(.9,'#7a7268'),1.0,.1,.4,1.1,0,'']],c:'gan:0+1',h:'rung@.55 chop@.55'},
{b:CO,v:[[c1,0,0,.2,1.05,.6,'nhay:.75:.8']],c:'gan',h:'la:#7fb84a',ve:laBan(0)},
{b:CO,v:[[c1,0,0,.2,1.05,1.5,'nhay:.45:.8 nga@.62',{ic:[['x',.62]]}]],c:'gan',h:'bui',ve:laBan(Math.PI/2)},
{b:'BC05',v:[[c1,0,.92,.25,.8,0,'vaoT nhun@.2',{ic:[['?',.35]]}]],c:'toan:0 / gan:0:.85@.4'},
{b:H,v:[['SV13',0,1.3,.4,1.25,.25,'bay']],c:'gan',h:'bui'},
{b:H,v:[['HU12',0,.75,.4,1.0,0,'']],c:'gan:0:1.15'},
{b:H,v:[[c1,0,0,.8,1,-.2,'gat:.12:9 lac:.5:2.4',{ic:[['TÁCH',.05,-.7,.05],['TÁCH',.3,.7,.1],['TÁCH',.52,-.6,.2],['?',.75]]}]],c:'gan'},
{b:H,v:[[c1,0,0,.5,1,0,'run',{ic:[['!',.1]]}],['SV15',0,1.25,1.1,1.15,0,'phong:1.7:1.4 bay']],c:'giua:0',h:'net rung'},
{b:H,v:[[c1,0,0,.8,1,.3,'nga:.55@.35 nhun:.06',{ic:[['giot',.1,-.4],['giot',.2,.4]]}]],c:'gan',h:'toi:.25 khoi:#8a8f90'},
{b:H,v:[['SV14',0,.05,.7,1.3,-.2,'diP:.25',{ic:[['sao',.6]]}]],c:'gan'},
{b:H,v:[['SV14',0,.05,.7,1.3,.5,'nga@.28',{den:.62,ic:[['z',.36],['z',.45]]}],['SV14',0,.05,.7,1.3,.2,'nhay:.12',{tu:.62,ic:[['!',.66]]}]],c:'gan',h:'chop@.62'},
{b:H,v:[[c1,0,0,.8,1,0,'nhun',{den:.55}],[tr,0,0,.8,1,0,'run nhun',{tu:.55,ic:[['!',.6]]}]],c:'gan',h:'chop@.55 la:#e8762c@.5 rung@.55'},
{b:H,v:[[tr,-.35,0,.9,1,.2,'run:1.6',{ic:[['giot',.15]]}],['SV15',.75,1.0,.2,.55,0,'',{ic:[['tim',.55]]}]],c:'giua:0+1'},
{b:'BC26',v:[['SV16',0,1.2,.6,1.35,.35,'boi']],c:'gan',h:'bot'},
{b:'BC26',v:[['HU11',0,1.0,.6,1.25,.2,'boi:.6',{ic:[['?',.6]]}]],c:'gan',h:'bot'},
{b:H,v:[[W(1),0,0,.8,1,0,'nhun',{mau:['#ffffff','#a89c8a','#6f7f8f','#c9a878','#8a8f98'],vm:1.1}]],c:'gan',h:'sao chop'},
{b:H,v:[[W(1),0,0,.8,1,.4,'lac:.5:2.2',{mo:[1,.22],mau:['#ffffff','#9a8f80'],ic:[['?',.55]]}]],c:'gan'},
{b:H,v:[[W(1),0,0,.8,1,1.1,'run:.4 nhun:.03',{ic:[['z',.2],['z',.5]]}]],c:'gan',h:'tuyet toi:.15'},
{b:H,v:[[W(2),0,0,.8,1,0,'nhun',{den:.5}],[W(3),0,0,.8,1.03,0,'nhun',{tu:.5,den:.74}],[W(5),0,0,.8,1.06,0,'nhun',{tu:.74}]],c:'gan:2',h:'chop@.5 chop@.74 sao@.74'},
{b:H,v:[[W(8),0,0,.8,1.05,0,'lac:.18:2',{ic:[['sao',.05],['!',.42,.6]]}]],c:'gan / vong@.4'},
{b:H,v:[[caoDuoi(9,{trang:1,noi:4}),0,0,.8,1.05,0,'dua:.05',{ic:[['sao',.3,-.5],['tim',.5,.3]]}]],c:'lao',h:'sao@.25'},
{b:H,v:[[W(9),0,0,.4,1,0,'len:.25 run@.5',{ic:[['!',.3]]}],[nuocDang(),0,-.12,0,1,0,'len:.75']],c:'gan:0',h:'rung:.05@.3'},
{b:'BC15',v:[[W(9),0,0,.9,1,0,'toi:.9 nhun',{}]],c:'gan',h:'chop:#fff8dc:1 nhat:.45 sao@.2'},
{b:'BC05',v:[[HD,0,.1,1.6,1.15,0,'moc']],c:'gan:0:1.62'},
{b:'BC15',v:[['SV12',0,0,.9,1.15,0,'moc nhun']],c:'gan',h:'chop:#fff2b0@.4 sao@.4 rung@.4',ten:['HỒ LY','CHÍN ĐUÔI']},
{b:'BC16',v:[['NG08',-.75,0,1.0,1.05,.35,'gat:.12'],['SV12',.75,0,.3,.8,-.5,'run@.4',{ic:[['!',.45]]}]],c:'giua:0+1',h:'bui'},
{b:'BC16',v:[],c:'toan',h:'bui'},
{b:CO,v:[[c1,0,0,.4,1.05,.4,'nhay:.35:.7 nga@.72',{ic:[['sao',.75]]}]],c:'gan',h:'la:#7fb84a'},
{b:'BC33',v:[[quanTra,.25,0,1.0,1,0,''],[chuotNhat,-.62,0,1.35,1.5,.5,'nhun gat:.15',{ic:[['tien',.45]]}]],c:'gan:0+1',h:'bui'}]);
