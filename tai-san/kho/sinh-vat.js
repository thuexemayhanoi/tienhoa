// 60 sinh vật. Mặt nhìn về +z, soi gương qua x=0, chân chạm y=0. Mỗi hàm trả {g,dien(t,o)}.
import {THREE,V,kep,muot,tron,rng,M,qua,ong,chuoi,hop,vong,doi,dich,bungLung,van,dom,nan,da,luoi,nhom,dat,khop,mat,haiMat,soi,cuoi,tam,nhieu,than,noi,tronMau,gan} from './nan.js';
import {thanDai} from '/xuong/may/the-gioi.js';
const S=Math.sin,Co=Math.cos,PI=Math.PI;
const nhip=(t,p=3.7)=>{const k=t%p;return k<.16?S(k/.16*PI):0;};             // chớp mắt
// ---- thú bốn chân dùng chung bộ xương mềm: đầu, 4 chân, đuôi
const boChan=(o)=>{const{x=.2,zt=.36,zs=-.36,cao=.5,r=.09,rb=.1,ban=.1,m,mb,ra=0,gay=.05}=o;const mot=(z,s)=>[ong([x,cao,z],[x+ra,cao*.5,z+gay*s],r*1.25,r,m,{k:.09}),ong([x+ra,cao*.5,z+gay*s],[x+ra,rb*.8,z],r,r*.88,mb||m,{k:.05}),qua([x+ra,ban*.55,z+ban*.35],[ban*.95,ban*.6,ban*1.25],mb||m,{k:.05})];return doi(mot(zt,-1),mot(zs,1.6));};
const xuongThu=(o)=>{const{x=.2,zt=.36,zs=-.36,cao=.5,dau,zd,mem=.16,duoi}=o,W=(sx,z)=>(a,b,c)=>muot(cao*1.05,cao*.55,b)*muot(-.02,.05,a*sx)*muot(Math.abs(zt-zs)*.42,Math.abs(zt-zs)*.24,Math.abs(c-z));const L=[{ten:'ct',goc:[x,cao,zt],w:W(1,zt)},{ten:'cp',goc:[-x,cao,zt],w:W(-1,zt)},{ten:'st',goc:[x,cao,zs],w:W(1,zs)},{ten:'sp',goc:[-x,cao,zs],w:W(-1,zs)}];if(dau)L.push({ten:'dau',goc:dau,w:o.wd||((a,b,c)=>muot(zd-mem,zd+mem,c+(b-dau[1])*(o.ngua??.6)))});if(duoi)L.push({ten:'duoi',goc:duoi,w:o.wu||((a,b,c)=>muot(duoi[2]+.02,duoi[2]-.14,c)*muot(duoi[1]-.22,duoi[1]-.05,b))});return L;};
const buoc=(t,A=.55,v=7)=>({ct:[S(t*v)*A,0,0],sp:[S(t*v+.4)*A,0,0],cp:[S(t*v+PI)*A,0,0],st:[S(t*v+PI+.4)*A,0,0]});
const diThu=(than_,o={})=>(t,p={})=>{const b=p.di?buoc(t,o.A,o.v):{};than_.xoay({...b,dau:[S(t*1.3)*.05+(p.cui||0),S(t*.8)*(o.lac??.16)+(p.quay||0),S(t*1.1)*.04],duoi:[S(t*2)*.08,S(t*(o.vay||4))*(o.bien??.35),0]});};
export const THU={boChan,xuongThu,buoc,diThu,nhip};

export function cao(o={}){const m1=o.m1||'#e8762c',m2=o.m2||'#fff3e2',m3=o.m3||'#3a2119';const L=[qua([0,.62,-.05],[.23,.23,.46],bungLung(m2,m2,0,1),{k:.1}),qua([0,.66,-.04],[.245,.22,.47],(x,y,z)=>tronMau(m2,m1,muot(.50,.60,y+Math.abs(x)*.12)),{k:.1}),ong([0,.70,.30],[0,.98,.50],.15,.13,m1,{k:.12}),qua([0,.72,.42],[.13,.16,.10],m2,{k:.06}),
 qua([0,1.12,.56],[.29,.25,.25],(x,y,z)=>tronMau(m2,m1,muot(1.0,1.10,y+Math.abs(x)*.05-.1*muot(.62,.8,z))),{k:.08}),ong([0,1.05,.74],[0,1.02,.93],.115,.045,(x,y)=>tronMau(m2,m1,muot(1.03,1.07,y)),{k:.09}),qua([0,1.045,.975],[.042,.034,.035],m3,{k:.01,uu:4}),
 doi(qua([.2,1.04,.6],[.13,.10,.13],m2,{k:.05}),ong([.17,1.28,.50],[.255,1.56,.46],.10,.022,m1,{k:.06,dep:.45,truc:[0,0,1]}),ong([.18,1.31,.55],[.243,1.47,.51],.055,.012,'#4a2a20',{k:.01,dep:.35,truc:[0,0,1],uu:3})),boChan({x:.14,zt:.26,zs:-.36,cao:.52,r:.066,ban:.075,m:m1,mb:m3})];
 if(!o.khongDuoi)L.push(chuoi([[0,.66,-.44,.07],[0,.70,-.68,.13],[0,.84,-.90,.17],[0,1.06,-1.02,.13]],m1,{k:.08}),ong([0,1.06,-1.02],[0,1.30,-1.02],.125,.02,m2,{k:.05}));
 const th=gan(nan(L,{k:.06,o:200000}),xuongThu({x:.14,zt:.26,zs:-.36,cao:.52,dau:[0,.9,.44],zd:.42,duoi:o.khongDuoi?null:[0,.66,-.44]}));const e=haiMat([.135,1.14,.765],.078,{mi:m1,mau:o.mau||'#8a5a12',nghien:[-.05,.34,0]});const g=nhom(th,th.theo('dau',e,cuoi([0,.985,.90],.075,.4,{cong:1.6,day:.007})));const d=diThu(th);return{g,than:th,e,dien:(t,p)=>{d(t,p);e.nhay(.14+.86*nhip(t));}};}
