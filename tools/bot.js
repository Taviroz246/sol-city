(opt)=>{const s=__sol,D=s.D,S=()=>s.S,N=96,id=s.id,out=[],T={},ev=[];let lastTile='',pend=0,lastEx=0,sheets=0,visits=0,wasB=true,mark={},fail0=0,wait=0;window.__virt=true;
 let why='lain';const W={},stock={};const purp=(n,f)=>(...a)=>{const o=why;if(why==='lain'||n==='jelajah')why=n;const v=f(...a);why=o;return v};
 const add=(k,dt)=>{W[why]=(W[why]||0)+dt;const key=(S().lv?'c':'s')+':'+k;T[key]=(T[key]||0)+dt};const cnt=()=>{let n=0;const e=s.ex;for(let i=0;i<e.length;i++)n+=e[i];return n};
 const click=()=>{const b=[...document.querySelectorAll('#ov:not([hidden]) #sheet .grid:last-child button')];if(b.length){sheets++;b[b.length-1].click()}else s.close()};
 const log=(t)=>{out.push([+(S().time/60).toFixed(1),t])};
 let ps=null,drn=[0,0,0,0,0,0,0,0];const step=()=>{let g=0;const a0=S().st[6]+S().st[7]+S().st[1]+S().st[0];while(s.paused&&g++<5)click();if(!s.place&&s.inBase()&&!S().lv){const u=s.unplaced().find(b=>b.i!=='smelt'||S().bs.store);if(u)s.startPlace(u.i)}if(s.place){if(opt.near&&s.place.i==='smelt'){s.place.x=44;s.place.y=83}s.endPlace(true)}const dt=.05,wasMelt=!!s.melt;__adv(dt*1000);s.tick(dt);if(S().lv||!s.inBase()){const a1=S().st[6]+S().st[7]+S().st[1]+S().st[0];if(a1>a0)T.drone=(T.drone||0)+a1-a0}
  if(wasMelt){add('scene',dt);T.scene=(T.scene||0)+dt;return}
  const p=s.P,tile=S().lv+':'+(S().x|0)+','+(S().y|0);if(p.mv||p.hop){pend+=dt;if(tile!==lastTile){lastTile=tile;const n=cnt()+S().lv*1e6;add(n>lastEx&&Math.abs(n-lastEx)<5e5?'explore':'retrace',pend);pend=0;lastEx=n}}else if(p.mine&&!p.path)add('mine',dt);else add(s.inBase()?'base':'idle',dt);
  const b=s.inBase()&&!S().lv;if(b&&!wasB)visits++;wasB=b;if(S().fails>fail0){fail0=S().fails;log('KEHABISAN O2 (lantai '+S().lv+')')}
  while(S().log.length>(mark.l||0)){const e=S().log[mark.l||0];mark.l=(mark.l||0)+1;ev.push([+(e[0]/60).toFixed(1),e[1]])}};
 const run=(f,m=90)=>{let t=0;while(!f()&&t<m){step();t+=.05}return f()};
 const go=(x,y,q=.5)=>{const p=s.route((a,b)=>Math.hypot(a-x,b-y)<=q,x,y);s.P.mine=null;if(!p)return false;s.P.path=p.length?p:null;run(()=>!s.P.path&&!s.P.hop);return Math.hypot(S().x-.5-x,S().y-.5-y)<=q+1};
 const total=()=>S().ore.reduce((a,b)=>a+b,0),room=()=>D.bag[S().bag]-total(),nd=()=>s.need();
 const hatch=()=>{if(S().seen.hatch)return;for(const q of s.KEYS){const m=s.LV[1].lm.find(o=>o.k===q.k);let g=0;while(!S().seen[q.i]&&g++<12){if(S().lv!==1)dive(1);const seen=s.LV[1].ex[id(m.x,m.y+1)]||s.LV[1].ex[id(m.x+1,m.y+1)];if(!seen){seek(()=>s.LV[1].ex[id(m.x,m.y+1)]||s.LV[1].ex[id(m.x+1,m.y+1)]);continue}s.P.path=s.route((x,y)=>Math.hypot(x+.5-m.x-1,y+.5-m.y-1.3)<1.7,m.x,m.y);run(()=>!s.P.path||S().seen[q.i]||tight());if(tight(2)&&!S().seen[q.i])home();else if(!S().seen[q.i])run(()=>S().seen[q.i],1)}log(q.n)}
  if(S().lv!==1)dive(1);go(60,29,.9);s.hatchTap();log('palka kebuka')};
 const port=(l,i)=>{if(l===1&&i===1)hatch();const p=s.LV[l].port[i],sy=p.side||1;go(p.x,p.y+sy,.9);s.travel(p);run(()=>S().lv===p.to,3);run(()=>false,.5)};
 const home=()=>{while(S().lv)port(S().lv,0);go(48,87,1.2);run(()=>total()===0&&S().o2>=D.tank[S().tank]-1,14);desk()};
 const press=q=>{const b=document.querySelector(q);if(b&&!b.disabled){b.click();return true}return false};
 const buyNext=()=>{for(;;){const L=['bag1','drill1','tank1','pole1','drill2','smelt','tank2','bag2','drill3'];const S1=S();const have={bag1:S1.bag>0,drill1:S1.drill>0,tank1:S1.tank>0,pole1:S1.npole>0,drill2:S1.drill>1,smelt:S1.sown,tank2:S1.tank>1,bag2:S1.bag>1,drill3:S1.drill>2};const w=L.find(k=>!have[k]);if(!w)return;
   if(w==='smelt'){if(!S1.seen.f1){const i=L.indexOf(w);const c=S1.tank<2?['tank',D.tankP[1]]:null;return}if(s.ready('smelt')){s.benchMenu();press('[data-w="smelt"]');click();run(()=>S().bs.smelt,3);log('Smelter jalan, belt '+s.belts().n+' tile');continue}return}
   if(w==='pole1'){if(!S1.built)return;s.toolMenu();const ok=press('#uP');s.close();if(!ok)return;log('beli Pole');continue}
   const k=w.slice(0,-1),i={bag:0,drill:1,tank:2}[k];s.toolMenu();const ok=press('#u'+i);s.close();if(!ok)return;log({bag:'Tas ',drill:'Bor ',tank:'Tabung '}[k]+(S()[k]+1)+' (eks '+S().trips+')')}};
 const desk=()=>{const S1=S();if(S1.sown){const w=S1.st[16]>0&&!S1.eng?16:S1.rv&&S1.drill===2&&S1.st[15]<10&&S1.st[7]>0?7:S1.drill>1&&!S1.rv&&S1.st[10]<10&&S1.st[2]>0?2:'fuel';if(S1.sm.m!==w){S1.sm.m=w}}if(S1.sown&&S1.drill<3&&!opt.nodrone)S1.dr.k=S1.st[7]+S1.st[15]<10?7:6;if(S1.st.some(n=>n>0))s.sell();if(!S1.sales)return;buyNext();
  if(!S1.built&&S1.seen.d1&&S1.seen.d2&&S1.seen.d3){S1.built=1;if(!opt.nodrone)S1.dr={k:1,c:null,t:0};else S1.dr={k:null,c:null,t:0};sheets++;log('Drone jadi');s.goals()}
  if(S1.seen.cave&&!S1.heater&&s.ready('heat')){s.benchMenu();press('[data-w="heat"]');click();log('Pemanas jadi')}
  if(S1.built&&!opt.nodrone){const k6=S1.got[6]>0,k7=S1.got[7]>0;for(const w of['bor','muat'])if((S1.heater||!k6)&&(S1.sown?S1.fuel>=D.fuel||s.freeAll()[6]>=0:true)&&s.ready(w)&&(w==='bor'?S1.db:S1.dm)<3){const c=w==='bor'?D.drone.cost.bor[S1.db]:D.drone.cost.muat[S1.dm];c.forEach(([k,n])=>S1.st[k]-=n);S1[w==='bor'?'db':'dm']++;log('Drone '+w+' level '+((w==='bor'?S1.db:S1.dm)+1))}
   if(k6&&k7&&!S1.heater&&S1.seen.cave)S1.want='heat';else if(S1.sown){S1.want=null;if(S1.drill>2)S1.dr.k=6}else if(!S1.db)S1.want='bor';else if(!S1.dm)S1.want='muat';else{S1.want=null;S1.dr.k=k7?7:k6?6:1}}
  run(()=>S().o2>=D.tank[S().tank]-1,8)};
 const tight=(m=1)=>S().o2<nd()*1.12+3*m;
 // walking distances over ground already seen
 const flood=()=>{const d=new Float32Array(N*N).fill(1e9),q=[[S().x|0,S().y|0]];d[id(...q[0])]=0;for(let h=0;h<q.length;h++){const[x,y]=q[h],c=d[id(x,y)],a=S().lv?0:s.lvlOf(s.LV[0],x,y);for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]]){const X=x+u,Y=y+v,j=id(X,Y);if(X<0||Y<0||X>=N||Y>=N||d[j]<1e9||!s.ex[j]||s.solid(X,Y)||(!S().lv&&(s.G[j]===2||Math.abs(s.lvlOf(s.LV[0],X,Y)-a)>.5)))continue;d[j]=c+1;q.push([X,Y])}}return{d,q}};
 const frontier=hint=>{const{d,q}=flood(),A=s.LV[S().lv].air;let b=null,bs=1e9,any=false;for(const[x,y]of q){const j=id(x,y);if(d[j]<1)continue;let u=0;for(let k=-1;k<2;k++)for(let m=-1;m<2;m++)if(!s.ex[id(x+m,y+k)])u++;if(!u)continue;any=true;const t=d[j]*.88/4.2+A[j]/4.2*1.15+2+7;if(t>S().o2)continue;const c=d[j]*.88+(hint&&!opt.nohint?1.6*Math.hypot(x-hint[0],y-hint[1]):0)-u*.4;if(c<bs){bs=c;b=[x,y]}}return b||(any?'far':null)};
 const known=k=>s.nodes.filter(o=>o.q>0&&!o.bad&&(k===undefined?o.k<4||o.k>5:k.includes(o.k))&&s.can(o)&&s.ex[id(o.x,o.y)]);
 const mineNear=(ks,max=1e9,stop)=>{while(room()>0){if(stop&&stop())break;const c=known(ks).sort((a,b)=>Math.hypot(a.x-S().x,a.y-S().y)-Math.hypot(b.x-S().x,b.y-S().y))[0];if(!c||Math.hypot(c.x-S().x,c.y-S().y)>max)break;const A=s.LV[S().lv].air,dist=Math.hypot(c.x-S().x,c.y-S().y)*1.25;let a=1e9;for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]])a=Math.min(a,A[id(c.x+u,c.y+v)]);if(a>1e8||S().o2<dist/4.2+a/4.2*1.15+5+s.dur(c)){if(a>1e8){c.bad=1;continue}break}s.goMine(c);if(!s.P.mine){c.bad=1;continue}run(()=>!s.P.mine||tight());if(s.P.mine){s.P.mine=null;s.P.path=null;break}}};
 // go out looking for something; comes home when the air says so
 const seek=purp('jelajah',(cond,hint,name)=>{let n=0,far=0;while(!cond()&&n++<60){if(!S().lv&&s.inBase())desk();let stop='';for(;;){if(cond())break;const h=typeof hint==='function'?hint():hint,f=frontier(h);if(!f){stop='none';break}if(f==='far'){stop='far';break}s.P.path=s.route((a,b)=>a===f[0]&&b===f[1],f[0],f[1]);if(!s.P.path){s.ex[id(f[0],f[1])]=1;break}run(()=>!s.P.path||cond()||tight(1.5));s.P.path=null;if(tight(1.5)){stop='o2';break}}
   if(cond())return true;if(stop==='far'||stop==='o2'){far=stop==='far'&&S().o2>D.tank[S().tank]*.8?far+1:0;mineNear(undefined,9);const lv=S().lv;home();if(far>1){money(1)}if(lv)dive(lv)}else if(stop==='none')return false}return cond()});
 const dive=lv=>{if(!S().lv)port(0,0);if(lv>1&&S().lv<2)port(1,1)};
 const money=purp('uang',(n=1)=>{for(let i=0;i<n;i++){if(S().lv)home();desk();const cave=S().open&&S().drill>1&&s.LV[1].nodes.some(o=>o.k===2&&s.LV[1].ex[id(o.x,o.y)]);if(cave){dive(1);mineNear([2]);home();continue}
   let best=null,bv=0;for(const k of[0,1,6,7]){const c=known([k]);if(!c.length)continue;const A=s.LV[0].air,dist=c.map(o=>Math.hypot(o.x-48,o.y-85)).sort((a,b)=>a-b)[Math.min(2,c.length-1)],b=D.bag[S().bag],q=Math.min(b,c.reduce((a,o)=>a+o.q,0)),v=q*D.ore[k].v/(q*s.dur(c[0])+2.5*dist/4.2+q/4*1.2+4);if(v>bv){bv=v;best=k}}if(best===null){seek(()=>known().length>3);continue}mineNear([best]);if(room()>3)mineNear(undefined,12);home()}});
 const get=purp('bahan',(k,n,done=()=>false)=>{let g=0;while(!done()&&S().st[k]<n&&g++<25){if(!known([k]).length){const h=k===6?[77,60]:[16,70];if(!seek(()=>known([k]).length>0,h))break}mineNear([k],1e9,()=>S().ore[k]+S().st[k]>=n+(S().sown?1e9:0));if(room()>3)mineNear(undefined,9);home()}});
 const until=(c,f,m=60)=>{let i=0;while(!c()&&i++<m)f();return c()};
 // ---- the plan follows the goal line
 if(opt.map)for(const l of s.LV)l.ex.fill(1);
 mineNear([0]);home();log('jualan pertama');until(()=>S().bag>0,()=>money());
 if(!known([1]).length)seek(()=>known([1]).length>0);log('Tholin ketemu');until(()=>S().drill>0,()=>money());
 for(const[k,h]of[['d1',[18,60]],['d2',[80,60]],['d3',[54,28]]]){const p=s.parts3.find(p=>p.i===k);if(!seek(()=>S().seen[k]||(s.ex[id(p.x,p.y)]&&Math.hypot(p.x-S().x,p.y-S().y)<8),()=>Math.hypot(p.x-S().x,p.y-S().y)<17?[p.x,p.y]:h)){log('gagal '+k);money(2)}go(p.x,p.y,1);log('bagian drone '+k+(S().seen[k]?'':' BELUM'))
   if(tight(3)||room()<4)home();else mineNear(undefined,8)}
 home();until(()=>S().npole>0,()=>money());{const c=[];const{q}=flood();for(const[x,y]of q)if(Math.hypot(x-48,y-85)<=11.4&&!s.solid(x,y))c.push([Math.hypot(x-51,y-46),x,y]);c.sort((a,b)=>a[0]-b[0]);go(c[0][1],c[0][2]);s.pole();log('Pole kepasang')}
 if(!S().got[6]){seek(()=>known([6]).length>0,[77,60]);mineNear([6]);home()}log('Methane pertama');if(!S().got[7]){seek(()=>known([7]).length>0,[16,70]);mineNear([7]);home()}log('Meteor pertama');
 seek(()=>S().seen.cave,[51,46]);log('mulut gua ketemu');home();
 until(()=>S().heater,()=>{const m=S().st[6]<12?6:7;get(m,m===6?12:8,()=>S().heater);desk()},20);
 go(51,46,.9);document.getElementById('heatB').click();run(()=>S().open&&!s.melt,12);log('es cair');dive(1);log('masuk gua');
 seek(()=>S().seen.f2||s.LV[1].ex[id(60,28)]);S().seen.hs=1;log('palka lantai 2 kelihatan');if(S().lv)home();
 until(()=>S().sown,()=>{if(S().st[7]<6)get(7,6,()=>S().sown);else money()},25);
 until(()=>S().drill>1,()=>money());
 dive(1);if(!known([2]).length)seek(()=>known([2]).length>0);mineNear([2]);home();log('Night Quartz pertama');
 until(()=>S().tank>1,()=>money());
 const doIt=n=>{const d=s.doing();if(!d||!d[0].startsWith(n)){log('TIDAK ADA TOMBOL '+n+' '+(d&&d[0]));return false}d[1]();return true};let z=0;
 const drive=(x,y,q)=>{if(!S().rv)return;if(!S().ride){go(S().rv.x-.5,S().rv.y-.5,1.4);s.ride()}const ok=go(x,y,q);if(!ok)log('rover nyangkut '+(S().x|0)+','+(S().y|0))};
const desk1=()=>{if(S().st[16]>0)S().sm.m=16};const canR=o=>{const A=s.airR;return[[1,0],[-1,0],[0,1],[0,-1]].some(([u,v])=>A[id(o.x+u,o.y+v)]<1e8)};
 const haul=(ks,x,y)=>{if(x)drive(x,y,2);while(S().rc.reduce((a,b)=>a+b,0)<40&&!tight(6)){const c=s.nodes.filter(o=>o.q>0&&ks.includes(o.k)&&s.can(o)&&s.ex[id(o.x,o.y)]&&canR(o)&&s.lvlOf(s.LV[0],o.x,o.y)===0&&Math.hypot(o.x-S().x,o.y-S().y)<16).sort((a,b)=>Math.hypot(a.x-S().x,a.y-S().y)-Math.hypot(b.x-S().x,b.y-S().y))[0];if(!c)break;s.goMine(c);if(!s.P.mine)break;run(()=>!s.P.mine||tight(6))}};
 const park=()=>{drive(48,89,1.5);run(()=>S().rc.reduce((a,b)=>a+b,0)===0&&S().o2>=D.tank[S().tank]-1,20);s.ride();desk()};
 while(S().st[10]<10&&z++<30){if(S().st[2]+S().st[10]+S().sm.q.filter(q=>q.k===2).length<10){dive(1);mineNear([2]);home()}else{desk();run(()=>S().st[10]>=10,20)}}log('10 Batang Quartz');
 if(!S().seen.wreck){seek(()=>S().seen.wreck,[21,57])}go(21,59,1.2);log('sampai bangkai rover');doIt('Start the rover');run(()=>S().rv&&!s.scn,9);run(()=>false,.2);log('rover hidup');
 drive(38,30,1.5);s.ride();if(!go(35,23,1.6))log('gagal naik bukit');doIt('Turn on');run(()=>S().ant&&!s.scn,9);log('antena nyala');
 drive(38,9,2);haul([2]);drive(52,13,2);haul([2]);drive(68,9,1.3);run(()=>S().seen.gt,1);log('gerbang ketemu, bak '+S().rc.join());park();
 {let k=0;while(S().st[16]+S().st[24]<6&&k++<12){let got=0;const goA=o=>{s.goMine(o);if(!s.P.mine){o.bad=1;return}run(()=>!s.P.mine)};if(!S().ride){go(S().rv.x-.5,S().rv.y-.5,1.4);s.ride()}
  for(;;){const c=s.nodes.filter(o=>o.k===16&&o.q&&!o.bad).sort((a,b)=>Math.hypot(a.x-S().x,a.y-S().y)-Math.hypot(b.x-S().x,b.y-S().y))[0];if(!c)break;const A=Math.min(...[[1,0],[-1,0],[0,1],[0,-1]].map(([u,v])=>s.airR[id(c.x+u,c.y+v)]));if(s.aurN()&&S().au<Math.hypot(c.x-S().x,c.y-S().y)/5+s.dur(c)*c.q+A/7*1.35+4)break;goA(c)}
  const n=s.aurN(),au=S().au;park();log('Aurora '+n+' dibawa, sisa '+Math.round(au)+'s, sampai '+(S().st[16]+S().st[24]+S().sm.q.filter(q=>q.k===16).length))}
  run(()=>{desk1();return S().st[24]>=6},200);s.benchMenu();press('[data-w="eng"]');click();log('MESIN JADI '+S().eng)}
 while(S().drill<3&&z++<12){drive(24,26,2);haul([7]);haul([2],27,10);park();run(()=>S().st[15]>=10||S().st[7]<1,60);desk();log('angkut salju, uang '+Math.round(S().cash)+' batang '+S().st[15])}z=0;
 dive(2);log('lantai 2');until(()=>S().drill>2,()=>money());
 if(opt.salju){if(S().lv)home();drive(10,13,2);for(const[x,y]of[[10,12],[86,6]]){drive(x,y,2.5);const o=s.LV[0].nodes.filter(o=>o.k===4&&o.q).sort((a,b)=>Math.hypot(a.x-S().x,a.y-S().y)-Math.hypot(b.x-S().x,b.y-S().y))[0];s.goMine(o);run(()=>!s.P.mine);run(()=>false,.3);log('Charon salju '+S().charon)}park()}
 const ch=()=>s.LV[2].nodes.filter(o=>o.k===4&&o.q>0&&s.LV[2].ex[id(o.x,o.y)]);let g=0;while(S().charon<3&&g++<25){dive(2);const n0=S().charon;let h=ch().filter(o=>!o.bad);if(!h.length){const r=seek(()=>ch().some(o=>!o.bad));if(!r&&!ch().some(o=>!o.bad)){const w=s.LV[2].nodes.filter(o=>o.k===5&&o.q>0&&s.LV[2].ex[id(o.x,o.y)]);if(!w.length){log('nggak ada Charon lagi');break}s.goMine(w[0]);run(()=>!s.P.mine||tight())}}else{const o=h[0];s.goMine(o);if(!s.P.mine){o.bad=1;continue}run(()=>!s.P.mine||tight());run(()=>false,.3)}
   if(tight(2)||S().charon===3){if(S().charon<3)mineNear([3,2],8);home()}if(S().charon>n0)log('Charon '+S().charon+'/3')}
 if(S().lv)home();log('3 Charon, bahan bakar '+S().fuel+'/60, Batang Quartz '+S().st[10]);mark.fuelAtCharon=S().fuel;const t1=S().time;
 drive(68,9,1.3);doIt('Insert');run(()=>S().map&&!s.scn,9);run(()=>false,.2);log('potongan peta');z=0; drive(48,89,1.5);run(()=>S().o2>=D.tank[S().tank]-1,14);desk();
 log('balik ke pesawat, bahan bakar '+S().fuel+'/60');const tf=S().time;z=0;while(S().fuel<60&&z++<60){if((60-S().fuel)*2>S().st[6]+4){if(S().ride)s.ride();mineNear([6]);if(!total())run(()=>S().fuel>=60,20);home()}else run(()=>S().fuel>=60,30)}mark.tail=(S().time-tf)/60;
 doIt('Lift off');document.querySelector('#sheet .grid:last-child button').click();run(()=>S().won&&!s.scn,20);log('LEPAS LANDAS');
 const S1=S();return{W,min:S1.time/60,tail:mark.tail,won:S1.won,out,ev,T,sheets,visits,trips:S1.trips,fails:S1.fails,mined:S1.mined,got:S1.got,st:S1.st,fuel:S1.fuel,charon:S1.charon,earned:S1.earned,cash:S1.cash,ups:[S1.bag,S1.drill,S1.tank,S1.npole,S1.db,S1.dm],goal:S1.goal,fuelAtCharon:mark.fuelAtCharon,ex:s.LV.map(l=>{const n=l.air.reduce((a,v)=>a+(v<1e8?1:0),0);let e=0;l.air.forEach((v,i)=>{if(v<1e8&&l.ex[i])e++});return Math.round(e/n*100)}),box:['h0','h1','h2','k1','k2','k3','k4'].filter(k=>S1.seen[k])}}
