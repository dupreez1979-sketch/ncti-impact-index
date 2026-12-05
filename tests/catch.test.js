const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const near=(n,a,b,t)=>ok(n,Math.abs(a-b)<=(t||0.06),'got '+a+' want '+b);
const tick=()=>new Promise(r=>setImmediate(r));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);
(async()=>{

R(`window.__w=[];sbc={from:t=>({
 insert:rows=>{window.__w.push({t,op:'insert',rows});return Promise.resolve({error:null});},
 delete:()=>({eq:(k,id)=>{window.__w.push({t,op:'delete',id});return Promise.resolve({error:null});}}),
 update:vals=>({eq:()=>Promise.resolve({error:null})})})};`);

// Venue in SA2 A (index 4.0, 1000 kids). Catchment adds B (8.5, 3000) and C (7.8, 2000) — the review's worked example.
R(`V=[{_i:0,id:1,name:'Review Example Theatre',state:'QLD',status:'Active',sa2code:'A',sa3code:'AAAAA',ll:[-20,145],postcode:'4700',
  sa2:{em_pct:20,decile:5,ra:'Outer Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  sa3:{em_pct:20,decile:5,ra:'Outer Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  childSA2:{a:[300,350,350],t:1000},childSA3:{a:[1,1,1],t:6000}},
 {_i:1,id:2,name:'Other Hall',state:'QLD',status:'Active',sa2code:'B',sa3code:'AAAAA',ll:[-21,146],postcode:'4701',
  sa2:{em_pct:40,decile:1,ra:'Remote Australia',em_sub:8.5,seifa_sub:8.5,rem_sub:8.5,dv2_sub:8.5,census:{}},
  sa3:{em_pct:20,decile:5,ra:'Outer Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  childSA2:{a:[1,1,1],t:3000},childSA3:{a:[1,1,1],t:6000}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];
SA2LOOK={A:{e2:4,d2:4,r2:4,e3:4,d3:4,r3:4,v2:4,v3:4,ch:1000,hv:1,pe2:4,pd2:4,pr2:4,pv2:4,pe3:4,pd3:4,pr3:4,pv3:4,db2:5,pdb2:2,db3:5,pdb3:2},
 B:{e2:8.5,d2:8.5,r2:8.5,e3:4,d3:4,r3:4,v2:8.5,v3:4,ch:3000,hv:1,pe2:8.5,pd2:8.5,pr2:8.5,pv2:8.5,pe3:4,pd3:4,pr3:4,pv3:4,db2:50,pdb2:8,db3:50,pdb3:8},
 C:{e2:7.8,d2:7.8,r2:7.8,e3:4,d3:4,r3:4,v2:7.8,v3:4,ch:2000,hv:0,pe2:7.8,pd2:7.8,pr2:7.8,pv2:7.8,pe3:4,pd3:4,pr3:4,pv3:4,db2:80,pdb2:9,db3:80,pdb3:9}};
CATCH={};buildInd();recompute();initFilters();render();`);

// ---- geography option ----
ok('Catchment geo button exists',w.document.querySelectorAll('#geo [data-g]').length===3);
eq('geo label',R('geoLabel("catch")'),'Catchment');

// ---- fallback: no catchment = own SA2 ----
near('SA2 geo baseline index',R('V[0].cIndex'),4.0);
R('setGeo("catch")');
near('catch geo without catchment falls back to own SA2',R('V[0].cIndex'),4.0);
eq('children unchanged under fallback',R('V[0].cChild'),1000);

// ---- the review's worked example: A(4.0,1000) B(8.5,3000) C(7.8,2000) ----
R('CATCH={1:["A","B","C"]};recompute();render();');
// weighted: (4*1000+8.5*3000+7.8*2000)/6000 = (4000+25500+15600)/6000 = 45100/6000 = 7.5167 -> 7.5
near('catchment index is the child-weighted mean (review example ≈7.5)',R('V[0].cIndex'),7.5);
eq('catchment children are the catchment sum',R('V[0].cChild'),6000);
eq('tier follows the catchment score',R('V[0].cTier'),'High');
ok('subsidy follows the catchment score',R('V[0].cSub')>0);
// venue without catchment unaffected
near('other venue stays on own SA2',R('V[1].cIndex'),8.5);
// marker in list
ok('venue list marks the catchment venue',/⬢/.test(w.document.getElementById('tbody').innerHTML));

// ---- dedupe: both venues share community B ----
R('CATCH={1:["A","B","C"],2:["B"]};recompute();');
eq('children counted once across overlapping catchments',R('uniqueChild(V)'),6000);
R('setGeo("sa2")');
near('switching back to SA2 restores single-area scoring',R('V[0].cIndex'),4.0);
R('setGeo("catch")');

// ---- percentile scoring flows through communities ----
R('MODEL.scoring="percentile";recompute();');
near('catchment under percentile uses percentile community subs',R('V[0].cIndex'),7.5,0.1);
R('MODEL.scoring="anchored";recompute();');

// ---- drawer banner ----
R('openD(0)');
ok('drawer shows the catchment banner',/Custom catchment · 3 communities/.test($('drawer').innerHTML));
ok('drawer notes child-weighted averages',/child-weighted averages/.test($('drawer').innerHTML));
R('closeD();openD(1)');
ok('fallback venue gets the no-catchment note',/no custom catchment/.test($('drawer').innerHTML));
R('closeD()');

// ---- Maintain area modal flow ----
R('GEO_READY=true;SA2GEO={type:"FeatureCollection",features:[]};');
R(`document.getElementById('amName')&&(0);areaState={mode:'edit',i:0,code:'A',geo:'sa2',pc:'4700',catEdit:false,cat:new Set(['B','C'])};amCatButtons();`);
ok('Edit catchment button visible for admins',$('amCatEdit').style.display==='');
R('toggleCatEdit()');
eq('edit mode on',R('areaState.catEdit'),true);
ok('lock button appears with count',/Lock in catchment \(3\)/.test($('amCatLock').textContent));
ok('Use this area hidden while editing',$('amUseBtn').style.display==='none');
// toggling membership
R('amSelect("C")');
eq('clicking a member removes it',R('areaState.cat.has("C")'),false);
R('amSelect("C")');
eq('clicking again adds it back',R('areaState.cat.has("C")'),true);
R('window.__toasts=[];const _t=toast;toast=(m,u,e)=>window.__toasts.push(m);amSelect("A");');
ok('own SA2 cannot be removed',/always part/.test(R('window.__toasts.join("|")')));
// amber styling
const st=JSON.parse(R('JSON.stringify(amStyle({properties:{c:"B"}}))'));
eq('members render amber',st.fillColor,'#FFB703');
// info card summary
R('amInfo()');
ok('catchment summary card rendered',/Catchment · 3 communities/.test($('amInfo').innerHTML));
ok('summary shows the child-weighted catchment score',/CATCHMENT/.test($('amInfo').innerHTML)&&/7.5/.test($('amInfo').innerHTML));
// lock in writes delete+insert and updates CATCH
R('CATCH={};lockCatchment()');
await tick();await tick();
const writes=JSON.parse(R('JSON.stringify(window.__w)'));
ok('lock deletes old rows',writes.some(x=>x.t==='venue_catchments'&&x.op==='delete'));
const ins=writes.find(x=>x.t==='venue_catchments'&&x.op==='insert');
ok('lock inserts the full set incl own SA2',ins&&ins.rows.length===3&&ins.rows.some(r=>r.sa2_code==='A'));
eq('local CATCH updated',R('CATCH[1].length'),3);
eq('edit mode ends after lock',R('areaState.catEdit'),false);
// clear
R('toggleCatEdit();clearCatchment()');
await tick();await tick();
eq('clear removes the catchment locally',R('CATCH[1]'),undefined);

// ---- model naming ----
R('MODEL.geo="catch"');
ok('model name says CATCHMENT',/CATCHMENT/.test(R('autoModelName()')));

// ---- version history ----
R('openVersions()');
ok('catchments recorded in version 1.2',/Venue catchments/.test($('versList').innerHTML));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
})();
