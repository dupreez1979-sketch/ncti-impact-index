const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

R(`V=[{_i:0,id:1,name:'Pilbeam Theatre',state:'QLD',status:'Active',sa2code:'A',sa3code:'30803',ll:[-23,150],postcode:'4700',
  sa2:{em_pct:20,decile:5,ra:'Inner Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  sa3:{em_pct:20,decile:5,ra:'Inner Regional Australia',em_sub:4,seifa_sub:4,rem_sub:4,dv2_sub:4,census:{}},
  childSA2:{a:[1,1,1],t:1000},childSA3:{a:[1,1,1],t:6000}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];CATCH={};
SA2LOOK={A:{nm:'Rockhampton City',e2:4,d2:6,r2:2.5,e3:4,d3:4,r3:4,v2:4,v3:4,ch:1000,hv:1,pe2:4,pd2:4,pr2:4,pv2:4,pe3:4,pd3:4,pr3:4,pv3:4,db2:2,pdb2:1,db3:2,pdb3:1},
 B:{nm:'Berserker',e2:8,d2:9,r2:5,e3:4,d3:4,r3:4,v2:8,v3:4,ch:3000,hv:0,pe2:8,pd2:8,pr2:8,pv2:8,pe3:4,pd3:4,pr3:4,pv3:4,db2:30,pdb2:7,db3:30,pdb3:7},
 C:{nm:'Gracemere',e2:6,d2:8,r2:7.5,e3:4,d3:4,r3:4,v2:7,v3:4,ch:2000,hv:0,pe2:7.8,pd2:7.8,pr2:7.8,pv2:7.8,pe3:4,pd3:4,pr3:4,pv3:4,db2:62,pdb2:8,db3:62,pdb3:8}};
buildInd();recompute();initFilters();
areaState={mode:'edit',i:0,code:'A',geo:'sa2',pc:'',catEdit:true,cat:new Set(['B','C'])};
amInfo();`);

const h=$('amInfo').innerHTML;
// per-member second line: full profile
ok('member rows carry EM',/EM 40.3%/.test(h)||/EM 20.1%/.test(h),h.match(/EM [\d.]+%/g));
ok('member rows carry decile',/decile 2/.test(h)&&/decile 5/.test(h));
ok('member rows carry remoteness',/Inner Regional/.test(h)&&/Remote/.test(h));
ok('member rows carry distance',/30 km to venue/.test(h)&&/62 km to venue/.test(h));
ok('home row shows <1 or 2 km',/(<1|2) km to venue/.test(h));
// aggregate strip
ok('aggregate tiles rendered',/amaggs/.test(h));
// weighted km: (2*1000+30*3000+62*2000)/6000 = (2000+90000+124000)/6000 = 36
ok('weighted distance aggregate 36 km',/36 km/.test(h));
ok('distance range shown',/\(2–62\)/.test(h));
// weighted EM: em% = e2/5*25.17 → A 20.14, B 40.27, C 30.20; weighted (20.14*1+40.27*3+30.2*2)/6 = 33.5
ok('weighted EM aggregate ≈33.6%',/33.6%/.test(h),h.match(/[\d.]+%/g));
// weighted decile: A(11-6=5)*1 + B(2)*3 + C(3)*2 => (5+6+6)/6=2.8
ok('weighted decile aggregate 2.8',/2.8/.test(h));
ok('remoteness mix shown as classes',/3 classes/.test(h));
ok('children aggregate',/6,000/.test(h));
ok('weighting note present',/child-weighted across the catchment/.test(h));
// delta strip still present
ok('before/after strip retained',/OWN SA2/.test(h)&&/CATCHMENT/.test(h));
// uniform remoteness shows the class name
R('areaState.cat=new Set();amInfo();');
ok('single community shows its remoteness class, not a count',/Inner Regional/.test($('amInfo').innerHTML)&&!/1 classes/.test($('amInfo').innerHTML));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
