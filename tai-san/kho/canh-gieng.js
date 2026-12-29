// Bốn cảnh mở đầu tập 1 trong giếng làng, cũng là bối cảnh BC01–BC04. Mỗi mục là một hàm dựng cảnh, trả về {scene, cam, ve(t,d)}.
import {THREE,V,kep,muot,tron,rng,MAT,thanDai,giengCat,matNuoc,luongSang,bongBong,gau,GACH,DAT,quang,nhaTranh,cayCau,dan,giengNgoai,tranh} from '/xuong/may/the-gioi.js';
const LUON={dai:2.5,R:.135};
const cam9=(f,near=.05,far=200)=>new THREE.PerspectiveCamera(f,9/16,near,far);

export const CANH={
// 1. Lươn rơi, nhìn từ đáy giếng lên
1:env=>{const s=new THREE.Scene();s.background=new THREE.Color('#0a0f10');s.fog=new THREE.Fog('#141a17',7,17);const cam=cam9(62);cam.position.set(.22,-.2,.30);
 const t0=GACH(3,4.2),g=new THREE.Mesh(new THREE.CylinderGeometry(1.3,1.3,12,64,1,true),MAT({map:t0,bumpMap:t0,bumpScale:2.4,side:THREE.BackSide,roughness:.8}));g.position.y=6;g.receiveShadow=true;s.add(g);
 const troi=new THREE.Mesh(new THREE.CircleGeometry(9,48),new THREE.MeshBasicMaterial({fog:false,map:tranh(512,512,(x,W)=>{const q=x.createLinearGradient(0,0,W,W);q.addColorStop(0,'#3f97d6');q.addColorStop(1,'#8cc9ea');x.fillStyle=q;x.fillRect(0,0,W,W);const r=rng(5);for(let i=0;i<46;i++){const X=W*.5+(r()-.5)*W*.5,Y=W*.5+(r()-.5)*W*.5,z=14+r()*40,h=x.createRadialGradient(X,Y,0,X,Y,z);h.addColorStop(0,'rgba(255,255,255,.75)');h.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=h;x.fillRect(0,0,W,W);}})}));troi.rotation.x=Math.PI/2;troi.position.y=20;s.add(troi);
 const vanh=new THREE.Mesh(new THREE.TorusGeometry(1.32,.13,12,60),MAT({color:'#9b9484'}));vanh.rotation.x=Math.PI/2;vanh.position.y=12;s.add(vanh);
 const nang=new THREE.DirectionalLight('#fff1d2',3.4);nang.position.set(1.4,20,.8);nang.castShadow=true;nang.shadow.mapSize.set(1024,1024);Object.assign(nang.shadow.camera,{left:-2,right:2,top:2,bottom:-2,far:30});s.add(nang,new THREE.HemisphereLight('#cfe9ff','#6b5638',1.5));const duoi=new THREE.PointLight('#ffd9a0',9,8,1.4);duoi.position.set(.6,-.6,.8);s.add(duoi);
 const L=thanDai({...LUON,env,cMat:.56});s.add(L.g);const G=gau();G.position.set(-.72,9.4,-.55);s.add(G);
 const bui=bongBong(40,env,.012);s.add(bui);const r=rng(2),B=Array.from({length:40},()=>[(r()-.5)*2,r()*9,(r()-.5)*2,.6+r()]);
 return{scene:s,cam,ve(t,d){const u=t/d,y=tron(5.2,.42,Math.pow(u,1.25)),tr=(y+.2)/9.2,lk=.19*(1-.75*u);L.cap(V(.22-.20*tr+lk*Math.sin(t*4.2),y,.31-.32*tr+lk*Math.cos(t*3.4)),(q,v)=>v.set(.75*Math.sin(q*9-t*19)*(.25+q),1,.75*Math.cos(q*8-t*17)*(.25+q)),{len:V(-.12,0,-1),nhay:0,toMat:1.12,conMat:.62,ha:.55+.35*Math.abs(Math.sin(t*9)),nhin:[Math.sin(t*7)*.3,-.1]});bui.dat(i=>{const b=B[i];return[b[0],(b[1]+t*.4)%9+.6,b[2],b[3]];});G.rotation.z=Math.sin(t*2)*.12;cam.up.set(0,0,-1);cam.position.x=.22+.02*Math.sin(t*23)*u;cam.lookAt(.02,9,-.02);}};},

// 2. Rơi tõm xuống nước, giếng cắt dọc
2:env=>{const s=new THREE.Scene();s.background=new THREE.Color('#1b1109');const cam=cam9(38);s.add(giengCat({cao:9,sau:4.2,env}));const n=matNuoc(1.14,env);s.add(n);
 const kinh=new THREE.Mesh(new THREE.PlaneGeometry(2.36,4.2),new THREE.MeshBasicMaterial({color:'#07343f',transparent:true,opacity:.36,depthWrite:false}));kinh.position.set(0,-2.1,.16);kinh.renderOrder=5;s.add(kinh);
 const den=new THREE.SpotLight('#fff0cf',210,22,.17,.55,1.5);den.position.set(.25,10.5,.35);den.target.position.set(0,-3,-.45);den.castShadow=true;den.shadow.mapSize.set(1024,1024);den.shadow.camera.near=1;s.add(den,den.target,new THREE.HemisphereLight('#a9c7cc','#4a3522',.75));const truoc=new THREE.DirectionalLight('#ffe2b8',.95);truoc.position.set(-2,3,6);s.add(truoc);
 const tia=luongSang(12,.7,1.0,'#fff2cf',.30);tia.position.set(.05,3.6,-.62);s.add(tia);
 const L=thanDai({...LUON,env,cMat:.52});s.add(L.g);const bb=bongBong(70,env,.05),gi=bongBong(46,env,.05);s.add(bb,gi);const r=rng(9),B=Array.from({length:70},()=>[(r()-.5)*1.1,r(),(r()-.5)*.6-.3,.35+r()*1.1,.8+r()*1.3]),J=Array.from({length:46},()=>[(r()-.5)*2.3,2.2+r()*3,(r()-.5)*1.2,.4+r()*1.2]);const T=.42;
 return{scene:s,cam,ve(t,d){const e=t-T,y=e<0?.1-e*9.5:.1-2.3*(1-Math.exp(-e*2.1)),q0=kep(e/1.5);n.song(t,.012,T,.20);
  L.cap(V(.16*Math.sin(kep(e,0,9)*1.9),y,-.28+.05*q0),(q,v)=>{const a=muot(.1,1,q0);v.set(tron(.12*Math.sin(q*9-t*16),1.25*Math.sin(q*6.2-t*3.2+1.2),a),tron(1,.75+.25*q,a),tron(.05,-.35*Math.cos(q*5-t*2.4),a));if(a>0&&q<.12)v.z-=a*1.4*(1-q/.12);},{len:V(0,q0,1.001-q0),nhay:q0>.6?.1:0,toMat:1.08,conMat:.72,ha:.5*(1-q0),nhin:[.5*Math.sin(t*3),.7*q0]});
  bb.dat(i=>{const b=B[i];if(e<0)return[0,0,0,0];const h=y+.9*b[1]+ (e*b[4])%2.6;return[b[0]*(.35+.5*b[1])+.03*Math.sin(t*9+i),Math.min(-.03,h),b[2],h>-.03?0:b[3]*muot(0,.15,e)];});gi.dat(i=>{const j=J[i];if(e<0||e>1.2)return[0,0,0,0];const h=j[1]*e-4.9*e*e;return[j[0]*e*.75,h,-.35+j[2]*e*.6,h<0?0:j[3]];});
  const cy=tron(.75,-1.95,muot(T+.05,d*.62,t));cam.position.set(.0+.10*Math.sin(t*.8),cy+.1,6.0-.8*muot(0,d,t)+(e>0?.05*Math.exp(-e*6)*Math.sin(e*60):0));cam.lookAt(0,cy,-.3);}};},

// 3. Cận mặt lươn: đói? ngạt? buồn?
3:env=>{const s=new THREE.Scene();s.background=new THREE.Color('#06252b');s.fog=new THREE.Fog('#08323a',1.4,5.2);const cam=cam9(30);const t0=GACH(3,1.6),g=new THREE.Mesh(new THREE.CylinderGeometry(1.5,1.5,6,48,1,true),MAT({map:t0,bumpMap:t0,bumpScale:2,side:THREE.BackSide}));g.position.y=.5;s.add(g);
 const den=new THREE.SpotLight('#dffbe9',60,9,.5,.7,1.4);den.position.set(.5,4,.5);den.target.position.set(0,0,0);den.castShadow=true;den.shadow.mapSize.set(1024,1024);s.add(den,den.target,new THREE.HemisphereLight('#8fd8d6','#24403a',1.0));const k=new THREE.DirectionalLight('#ffe6be',1.7);k.position.set(-1.4,.9,2.6);const v=new THREE.DirectionalLight('#58e0ff',2.2);v.position.set(1.6,.8,-2);s.add(k,v);
 const tia=luongSang(4.6,.5,1.1,'#bff5e4',.30);tia.position.set(.25,1.2,-1.0);s.add(tia);const L=thanDai({...LUON,env,cMat:.58,vang:.5});s.add(L.g);const bb=bongBong(34,env,.03);s.add(bb);const r=rng(6),B=Array.from({length:34},()=>[(r()-.5)*1.5,r()*3,-.2-r()*1.1,.3+r()]);
 return{scene:s,cam,ve(t,d){const u=t/d,q1=muot(.15,.22,u)*(1-muot(.40,.45,u)),q2=muot(.41,.47,u)*(1-muot(.57,.62,u)),q3=muot(.58,.67,u);const yaw=-.42*q1+.42*q2+.06*q3+.03*Math.sin(t*2),pit=.02-.20*q3+.10*q2;const chop=[.25,1.52].some(b=>Math.abs(t-b)<.07)?1:0;
  L.cap(V(.02+yaw*.10,.02-.03*q3+.012*Math.sin(t*1.8),.0),(q,w)=>{const h=V(Math.sin(-yaw),Math.sin(-pit),-1.0),b=V(.95*Math.sin(q*6.3+.6+t*.7),.55*Math.cos(q*5.2+t*.5),-.55-.35*Math.cos(q*7)),m=muot(.07,.26,q);w.lerpVectors(h,b,m);},{nhay:Math.max(chop,.08+.50*q3),buon:q3,toMat:1,conMat:1-.18*q2,vui:.15-1.15*q3-.45*q1,ha:.0+.55*q2*Math.abs(Math.sin(t*8)),nhin:[-.75*q1+.75*q2,.55*q2-.55*q3+.25*(1-q1-q2-q3)]});
  bb.dat(i=>{const b=B[i];if(i<8&&q2>.05){const e=(t*1.3+i*.17)%1;return[.06+.05*Math.sin(i*2+t*6)+yaw*.1,-.02+e*.55,.12,.55*q2*(1-e*.4)];}return[b[0],(b[1]+t*.28)%3-1.2,b[2],b[3]];});cam.position.set(.10*Math.sin(t*.5),.05,1.72-.20*u);cam.lookAt(0,-.045,0);}};},

// 4. Vài triệu năm sau: làng đêm, nó trồi lên khỏi giếng
4:env=>{const s=new THREE.Scene();s.background=tranh(16,512,(x,W,H)=>{const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0b1a33');g.addColorStop(.55,'#23466b');g.addColorStop(.8,'#4a7187');g.addColorStop(1,'#1d2e35');x.fillStyle=g;x.fillRect(0,0,W,H);});s.fog=new THREE.Fog('#2a4a60',12,40);const cam=cam9(46);
 const dt=DAT(9,9,'#5a4a35'),dat=new THREE.Mesh(new THREE.PlaneGeometry(70,70),MAT({map:dt,bumpMap:dt,bumpScale:1.5}));dat.rotation.x=-Math.PI/2;dat.receiveShadow=true;s.add(dat,giengNgoai());
 const tg=new THREE.Mesh(new THREE.CircleGeometry(2.5,64),new THREE.MeshBasicMaterial({color:'#fff6d8',fog:false}));tg.position.set(1.6,10.2,-24);const hao=new THREE.Mesh(new THREE.PlaneGeometry(19,19),new THREE.MeshBasicMaterial({map:quang('rgba(255,238,190,.75)','rgba(255,238,190,0)'),transparent:true,fog:false,depthWrite:false,blending:THREE.AdditiveBlending}));hao.position.set(1.6,10.2,-23.9);s.add(hao,tg);
 const tr=new THREE.DirectionalLight('#bcd6ff',3.0);tr.position.set(5,12,-7);tr.castShadow=true;tr.shadow.mapSize.set(2048,2048);Object.assign(tr.shadow.camera,{left:-10,right:10,top:12,bottom:-6,far:40});s.add(tr,new THREE.HemisphereLight('#7fa8d6','#3a2c1c',.95));const am=new THREE.PointLight('#ff9c3a',26,9,1.7);am.position.set(-1.6,1.7,4.2);s.add(am);
 for(const[x,z,a,k]of[[-4.6,-4.6,.5,1.15],[4.7,-6,-.45,1.2],[-1.2,-11,.1,1.3]]){const h=nhaTranh(1);h.position.set(x,0,z);h.rotation.y=a;h.scale.setScalar(k);s.add(h);}[[-3.4,-1.8,6.4,1],[3.7,-2.6,7.2,2],[5.6,-3.4,5.6,3],[-6.2,-7,7,4],[2.2,-10,6.6,5]].forEach(([x,z,h,k])=>{const c=cayCau(h,k);c.position.set(x,0,z);s.add(c);});
 const L=thanDai({dai:15,R:.62,lung:'#0c1c12',hong:'#1f4a2c',bung:'#8f8a4a',dom:'#07100a',mat:'#ffdf4a',cMat:.36,mao:1.0,khoang:95,rau:1.7,env,vang:.45});s.add(L.g);const D=[['#7a3d2a',-1.75,2.7],['#3f5a4c',-.75,3.7],['#6b5a8a',.7,3.4],['#8a6a2f',1.75,2.6]].map(([m,x,z],i)=>{const p=dan(m);p.position.set(x,0,z);p.scale.setScalar(.92);s.add(p);return{p,x,z,i};});
 const vien=new THREE.DirectionalLight('#8fd0ff',1.5);vien.position.set(-6,5,3);s.add(vien);
 return{scene:s,cam,ve(t,d){const u=t/d,len=muot(.10,.62,u),cao=tron(1.75,4.45,len),lac=.10*Math.sin(t*1.5);
  // cổ cong chữ S nhìn nghiêng ba phần tư, đầu luôn hướng xuống đám người
  const H=[[0,V(-.62-lac,.34+.12*(1-len),-.72)],[.045,V(-.66-lac,.30,-.66)],[.12,V(-.80,-.75,-.30)],[.22,V(.30,-1,.05)],[.33,V(.85,-.85,.10)],[.45,V(.0,-1,0)],[1,V(0,-1,0)]];
  L.cap(V(0,cao+.06*Math.sin(t*2.2),0),(q,v)=>{let i=1;while(i<H.length-1&&H[i][0]<q)i++;v.copy(H[i-1][1]).lerp(H[i][1],muot(H[i-1][0],H[i][0],q));},{len:V(0,1,0),qua:{x:.28,y:.9,z:0},nhay:Math.abs(t-d*.80)<.07?.95:.20,vui:.5,gio:t*2,nhin:[.35,-.45],conMat:1});
  for(const{p,x,z,i}of D){const c=u>.56?muot(.56,1.05,u):0,h=x<0?-1:1;const b=u<.56?.0:1;p.position.x=x+h*c*2.0;p.di(b?t*21+i:t*0);p.position.y=(b?p.nhun:0)+(u>.48&&u<.56?.18*Math.sin((u-.48)/.08*3.14):0);p.rotation.y=b?h*1.5:Math.PI+h*-.15+(u>.3?.0:Math.sin(t*2+i)*.2);p.tay.forEach((a,k)=>{a.rotation.x=b?-2.9+.3*Math.sin(t*30+k*2):0;a.rotation.z=(k?1:-1)*(b?.35:.12);});}
  cam.position.set(.2-.25*u,1.15+.35*u,9.7-.5*u);cam.lookAt(.1,3.45,0);}};}
};
// thẻ giấy theo cảnh: [bắt đầu (tỉ lệ), kéo dài (tỉ lệ), {chu, nho, mau}, vị trí]
export const THE={
 1:[[.10,.90,{chu:'LƯƠN ĐỒNG',nho:'dài 40 cm, chưa biết sợ là gì',mau:'#8a5a12'}]],
 2:[[.16,.84,{chu:'GIẾNG LÀNG',nho:'sâu 10 mét, không thang',mau:'#1d6a72'}]],
 3:[[.17,.83,{chu:'ĐÓI?',rong:.26},{cx:.205,co:58,y:.18}],[.42,.58,{chu:'NGẠT?',rong:.26,mau:'#1d6a72'},{cx:.795,co:58,y:.18}],[.60,.40,{chu:'BUỒN?',rong:.3,mau:'#3d3a8c'},{cx:.5,co:66,y:.135}]],
 4:[[.05,.95,{chu:'VÀI TRIỆU NĂM SAU',nho:'cả làng đi đường vòng',mau:'#b3261e'}]]
};
