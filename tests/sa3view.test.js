const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

R(`V=[{_i:0,id:1,name:'Pilbeam Theatre',state:'QLD',status:'Active',sa2code:'30803A',sa3code:'30803',ll:[-23,150],postcode:'4700',
  sa2:{em_pct:42.5,decile:5,ra:'Inner Regional Australia',em_sub:8.4,seifa_sub:6,rem_sub:2.5,dv2_sub:6,census:{}},
  sa3:{em_pct:30,decile:6,ra:'Outer Regional Australia',em_sub:6,seifa_sub:5,rem_sub:5,dv2_sub:5,census:{}},
  childSA2:{a:[1,1,1],t:1531},childSA3:{a:[1,1,1],t:9000}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];CATCH={};
SA2LOOK={'30803A':{e2:8.4,d2:6,r2:2.5,e3:6,d3:5,r3:5,v2:6,v3:5,ch:1531,hv:1,pe2:8,pd2:6,pr2:7,pv2:6,pe3:6,pd3:5,pr3:7,pv3:5,db2:2,pdb2:1,db3:18,pdb3:6.3},
 '30803B':{e2:7,d2:7,r2:5,e3:6,d3:5,r3:5,v2:5,v3:5,ch:2400,hv:0,pe2:7,pd2:7,pr2:8,pv2:5,pe3:6,pd3:5,pr3:7,pv3:5,db2:30,pdb2:7,db3:18,pdb3:6.3},
 '30803C':{e2:5,d2:5,r2:5,e3:6,d3:5,r3:5,v2:4,v3:5,ch:5069,hv:0,pe2:5,pd2:5,pr2:8,pv2:4,pe3:6,pd3:5,pr3:7,pv3:5,db2:60,pdb2:8,db3:18,pdb3:6.3},
 '99999Z':{e2:9,d2:9,r2:9,e3:9,d3:9,r3:9,v2:9,v3:9,ch:500,hv:0,pe2:9,pd2:9,pr2:9,pv2:9,pe3:9,pd3:9,pr3:9,pv3:9,db2:200,pdb2:9.5,db3:200,pdb3:9.5}};
buildInd();recompute();initFilters();
areaState={mode:'edit',i:0,code:'30803A',geo:'sa2',pc:'',catEdit:false,cat:new Set()};`);

// SA2 view: SA2 values
R('amInfo()');
let h=$('amInfo').innerHTML;
ok('SA2 view shows SA2 children',/1,531/.test(h));
ok('SA2 view shows SA2-derived EM',/42.3%/.test(h));
ok('no SA3 seed button in SA2 view',!/as the catchment/.test(h));

// SA3 view: all tiles switch to SA3 values
R('areaState.geo="sa3";amInfo();');
h=$('amInfo').innerHTML;
ok('SA3 view children = SA3 member sum',/9,000/.test(h),h.match(/amtile[^<]*/));
ok('SA3 view decile is the SA3 decile',/>6</.test(h));
ok('SA3 view EM is the SA3-derived rate',/30.2%/.test(h));
ok('SA3 remoteness shown',/Outer Regional/.test(h));
ok('tiles labelled sa3',/children 0–14 · sa3/i.test(h));
ok('distance uses SA3 figure',/18\s?km/.test(h)||/>18/.test(h));
ok('seed button offered with member count',/Use this SA3’s 3 communities as the catchment/.test(h));
ok('seed button says nothing saved until lock in',/nothing is saved until you lock in/.test(h));

// seeding
R('window.__toasts=[];toast=m=>window.__toasts.push(m);useSA3AsCatchment();');
eq('catchment seeded with the other members',R('areaState.cat.size'),2);
ok('own SA2 not in the amber set (always included separately)',!R('areaState.cat.has("30803A")'));
ok('members limited to the SA3',!R('areaState.cat.has("99999Z")'));
eq('edit mode switched on',R('areaState.catEdit'),true);
ok('toast explains review-then-lock',/review in amber, then lock in/.test(R('window.__toasts.join("|")')));
// trimming still works after seeding
R('amSelect("30803C")');
eq('a seeded member can be removed',R('areaState.cat.has("30803C")'),false);
// summary card reflects seeded set
R('amInfo()');
ok('catchment summary shows the working set',/Catchment · 2 communit/.test($('amInfo').innerHTML));

// viewers never see the seed button
R('EDIT=false;amInfo();');
ok('no seed button for viewers',!/as the catchment/.test($('amInfo').innerHTML));
R('EDIT=true;');

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
