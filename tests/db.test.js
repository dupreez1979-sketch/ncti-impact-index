const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const near=(n,a,b,t)=>ok(n,Math.abs(a-b)<=(t||0.06),'got '+a+' want '+b);
const tick=()=>new Promise(r=>setImmediate(r));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);
(async()=>{

// supabase stub: record writes
R(`window.__w=[];sbc={from:t=>({
 upsert:(rows,opt)=>{window.__w.push({t,op:'upsert',n:rows.length,rows});return Promise.resolve({error:null});},
 insert:row=>{window.__w.push({t,op:'insert',row});return Promise.resolve({error:null});},
 update:vals=>({eq:()=>Promise.resolve({error:null})})})};
SESSION={user:{email:'kevin@test'}};`);

// two SA2s: one with a venue in it, one 300km away (approx 2.7 deg lat)
R(`V=[{_i:0,id:1,name:'Near Hall',state:'QLD',status:'Active',sa2code:'315031411',ll:[-28.0,145.68],
  sa2:{em_pct:31.1,decile:2,ra:'Very Remote Australia',em_sub:6.2,seifa_sub:9,rem_sub:10,dv2_sub:5,census:{}},
  sa3:{em_pct:31.1,decile:2,ra:'Very Remote Australia',em_sub:6.2,seifa_sub:9,rem_sub:10,dv2_sub:5,census:{}},
  childSA2:{a:[1,1,1],t:600},childSA3:{a:[1,1,1],t:600}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];
SA2LOOK={'315031411':{e2:6.2,d2:9,r2:10,e3:6.2,d3:9,r3:10,v2:5,v3:5,ch:600,hv:1,pe2:7.6,pd2:8.8,pr2:9.9,pv2:6.5,pe3:7.6,pd3:8.8,pr3:9.9,pv3:6.5,db2:null,pdb2:null,db3:null,pdb3:null},
         '315031412':{e2:6.2,d2:9,r2:10,e3:6.2,d3:9,r3:10,v2:5,v3:5,ch:400,hv:0,pe2:7.6,pd2:8.8,pr2:9.9,pv2:6.5,pe3:7.6,pd3:8.8,pr3:9.9,pv3:6.5,db2:null,pdb2:null,db3:null,pdb3:null}};
SA2GEO={type:'FeatureCollection',features:[
 {type:'Feature',properties:{c:'315031411'},geometry:{type:'Polygon',coordinates:[[[145.6,-28.1],[145.8,-28.1],[145.8,-27.9],[145.6,-27.9],[145.6,-28.1]]]}},
 {type:'Feature',properties:{c:'315031412'},geometry:{type:'Polygon',coordinates:[[[145.6,-25.1],[145.8,-25.1],[145.8,-24.9],[145.6,-24.9],[145.6,-25.1]]]}}]};
GEO_READY=true;
buildInd();recompute();initFilters();render();`);

// ---- fifth indicator ----
eq('IND has five indicators',R('IND.length'),5);
eq('fifth is Distance Barrier',R('IND[4][0]'),'db');
ok('builder renders a DB slider',!!$('ind')&&/Distance Barrier/.test($('ind').innerHTML));
eq('DB off by default',R('MODEL.on.db'),false);
ok('INDKEYS used everywhere includes db',R('INDKEYS.includes("db")'));
ok('DB tooltip flags experimental',/experimental/.test(R('INDTIP.db')));

// ---- geometry helpers ----
near('centroid of the square is its centre (lat)',R('polyCentroid(SA2GEO.features[0].geometry)[0]'),-28.0,0.01);
near('haversine sanity: ~111 km per degree lat',R('havKm([-28,145.7],[-27,145.7])'),111.2,1.5);
const mr=JSON.parse(R('JSON.stringify(midrankSubs([["a",10],["b",20],["c",30],["d",null]]))'));
near('midrank percentile low',mr.a,10/6,0.1); // (0.5/3*100)/10=1.67
near('midrank percentile high',mr.c,25/3,0.1); // (2.5/3*100)/10=8.33
eq('null stays null',mr.d,null);

// ---- register snapshot ----
const snap=JSON.parse(R('JSON.stringify(venueRegisterSnapshot())'));
eq('one eligible venue',snap.count,1);
ok('fingerprint stable format',/^v1-/.test(snap.hash));
R('V[0].status="Not active/Closed"');
eq('closed venues excluded',R('venueRegisterSnapshot().count'),0);
R('V[0].status="Active"');

// ---- recompute flow ----
R('document.body.insertAdjacentHTML("beforeend","<div id=dbRecompMsg></div><button id=dbRecomputeBtn></button>")');
R('recomputeDB()');
for(let i=0;i<8;i++)await tick();
const writes=JSON.parse(R('JSON.stringify(window.__w)'));
ok('scores upserted',writes.some(x=>x.t==='sa2_scores'&&x.op==='upsert'));
ok('run logged',writes.some(x=>x.t==='indicator_runs'&&x.op==='insert'));
const run=writes.find(x=>x.t==='indicator_runs').row;
eq('run records the rule',run.venue_rule.includes('Not active/Closed'),true);
eq('run records user',run.user_email,'kevin@test');
eq('run records venue count',run.venue_count,1);
const upRows=writes.find(x=>x.t==='sa2_scores').rows;
const near0=upRows.find(r=>r.sa2_code==='315031411'), far=upRows.find(r=>r.sa2_code==='315031412');
ok('venue SA2 distance ~0 km',near0.db2<5,near0.db2);
near('far SA2 ~333 km',far.db2,333,10);
ok('far SA2 gets the higher percentile',far.pdb2>near0.pdb2);
near('percentiles are midrank of 2 values',near0.pdb2,2.5,0.1);
near('',far.pdb2,7.5,0.1);
ok('SA2LOOK updated locally',R('SA2LOOK["315031412"].db2')>300);

// ---- DB in the model ----
R('MODEL.on.db=true;MODEL.pct={em:0,seifa:0,rem:0,dv2:0,db:100};recompute();');
near('DB-only model scores from pdb2',R('V[0].cIndex'),2.5);
R('MODEL.scoring="percentile";recompute();');
near('DB identical under percentile scoring (percentile-only indicator)',R('V[0].cIndex'),2.5);
R('MODEL.scoring="anchored";MODEL.on.db=false;MODEL.pct={em:40,seifa:40,rem:20,dv2:0,db:0};recompute();');

// ---- maintenance modal ----
R('MAINT_RUNS=[{id:1,indicator:"db",run_at:"2026-10-25T00:00:00Z",user_email:"kevin@test",venue_count:1,venue_rule:"r",venue_hash:venueRegisterSnapshot().hash,method:"m",notes:""}];');
R('document.body.insertAdjacentHTML("beforeend","<div id=maintBody></div>")');
R('renderMaint()');
ok('status: up to date when hashes match',/Up to date/.test($('maintBody').innerHTML));
R('MAINT_RUNS[0].venue_hash="v9-zzz";renderMaint();');
ok('status: stale when register changed',/recompute recommended/.test($('maintBody').innerHTML));
ok('run history rendered',/kevin@test/.test($('maintBody').innerHTML));
ok('experimental badge shown',/experimental/.test($('maintBody').innerHTML));

// ---- reminders on venue change ----
R('window.__toasts=[];toast=(m)=>window.__toasts.push(m);SA2LOOK["315031411"].pdb2=2.5;maintTouchRegister();');
ok('register-change reminder fires',/stale/.test(R('window.__toasts.join("|")')));

// ---- version history ----
R('openVersions&&openVersions()');
ok('version 1.2 recorded',/Version 1\.2/.test($('versList').innerHTML)&&/Distance Barrier/.test($('versList').innerHTML));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
})();
