const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);
const fs=require('fs');
const H=fs.readFileSync(require('path').join(__dirname,'..','dist','index.html'),'utf8');

ok('modal is two-column',/amlayout/.test(H)&&/amsidecol/.test(H));

R(`V=[{_i:0,id:1,name:'Pilbeam Theatre',state:'QLD',status:'Active',sa2code:'A',sa3code:'30803',ll:[-23,150],postcode:'4700',
  sa2:{em_pct:20,decile:5,ra:'Inner Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  sa3:{em_pct:20,decile:5,ra:'Inner Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  childSA2:{a:[1,1,1],t:1000},childSA3:{a:[1,1,1],t:6000}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];CATCH={};
SA2LOOK={A:{nm:'Rockhampton City',e2:4,d2:4,r2:4,e3:4,d3:4,r3:4,v2:4,v3:4,ch:1000,hv:1,pe2:4,pd2:4,pr2:4,pv2:4,pe3:4,pd3:4,pr3:4,pv3:4,db2:2,pdb2:1,db3:2,pdb3:1},
 B:{nm:'Berserker',e2:8.5,d2:8.5,r2:8.5,e3:4,d3:4,r3:4,v2:8,v3:4,ch:3000,hv:0,pe2:8,pd2:8,pr2:8,pv2:8,pe3:4,pd3:4,pr3:4,pv3:4,db2:30,pdb2:7,db3:30,pdb3:7},
 C:{nm:'Gracemere',e2:7.8,d2:7.8,r2:7.8,e3:4,d3:4,r3:4,v2:7,v3:4,ch:2000,hv:0,pe2:7.8,pd2:7.8,pr2:7.8,pv2:7.8,pe3:4,pd3:4,pr3:4,pv3:4,db2:60,pdb2:8,db3:60,pdb3:8}};
buildInd();recompute();initFilters();
areaState={mode:'edit',i:0,code:'A',geo:'sa2',pc:'',catEdit:true,cat:new Set(['B','C'])};
amInfo();`);

let h=$('amInfo').innerHTML;
// member list with names, children and scores
ok('member list shows community names',/Rockhampton City/.test(h)&&/Berserker/.test(h)&&/Gracemere/.test(h));
ok('home SA2 tagged',/HOME/.test(h));
ok('member children shown',/3,000 kids/.test(h));
ok('each member shows its own index',/>8.5</.test(h)&&/>7.8</.test(h)&&/>4.0</.test(h));
ok('members carry tier colours',/amridx/.test(h));
ok('remove buttons on non-home members in edit mode',(h.match(/amrx/g)||[]).length===2);
// before/after delta
ok('own SA2 score shown',/OWN SA2/.test(h)&&/>4.0</.test(h));
ok('catchment score shown',/CATCHMENT/.test(h)&&/7.5/.test(h));
ok('delta displayed and positive',/\+3.5/.test(h));
ok('tier change called out',/Tier changes: Low → High/.test(h)||/Tier changes: Medium → High/.test(h));
ok('subsidy change flagged when crossing High',/subsidy eligibility changes/.test(h));

// deselect updates live
R('amSelect("B");amInfo();');
h=$('amInfo').innerHTML;
// remaining A(4.0,1000)+C(7.8,2000): (4000+15600)/3000=6.533->6.5
ok('removing a member recalculates the catchment',/6.5/.test(h));
ok('removed member leaves the list',!/Berserker/.test(h));
ok('delta updates',/\+2.5/.test(h));
R('amSelect("B");amInfo();');
ok('re-adding restores the weighted score',/7.5/.test($('amInfo').innerHTML));

// locked (non-edit) view: list visible, no remove buttons
R('areaState.catEdit=false;amInfo();');
h=$('amInfo').innerHTML;
ok('locked view keeps the member list',/Berserker/.test(h));
ok('locked view has no remove buttons',!/amrx/.test(h));
ok('locked view explains usage',/Catchment geography/.test(h));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
