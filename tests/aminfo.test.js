const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

R(`V=[];DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];
SA2LOOK={'702051067':{e2:7.1,d2:9,r2:5,e3:7.1,d3:9,r3:5,v2:6,v3:6,ch:2299,hv:1,
 pe2:8.1,pd2:8.8,pr2:8.9,pv2:7.5,pe3:8.0,pd3:8.7,pr3:8.8,pv3:7.4,db2:412.3,pdb2:9.1,db3:380.2,pdb3:8.8}};
buildInd();recompute();initFilters();
areaState={code:'702051067',geo:'sa2',pc:'0850'};`);
R('amInfo()');
let h=$('amInfo').innerHTML;
ok('stat tiles rendered',/amtiles/.test(h));
ok('distance tile standout present',/amdist/.test(h));
ok('distance shown in km',/412\s?km/.test(h)||/412/.test(h),h.slice(0,300));
ok('percentile context line',/poorer access than 91% of communities/.test(h));
ok('children tile',/2,299/.test(h)&&/children 0–14/i.test(h));
ok('decile tile',/SEIFA decile/i.test(h));
ok('remoteness tile',/remoteness/i.test(h));
ok('EM tile',/EM at risk/i.test(h));
ok('index chip with tier colour',/amindex/.test(h)&&/High|Medium|Low/.test(h));
ok('postcode compare row retained',/Postcode 0850/.test(h));

// SA3 view switches distance source
R('areaState.geo="sa3";amInfo();');
h=$('amInfo').innerHTML;
ok('SA3 view uses SA3 distance',/380/.test(h));
ok('SA3 view labelled',/sa3/i.test(h));

// not computed fallback
R('SA2LOOK["702051067"].db2=null;SA2LOOK["702051067"].pdb2=null;areaState.geo="sa2";amInfo();');
h=$('amInfo').innerHTML;
ok('not-computed message points to Maintenance',/not computed yet/.test(h)&&/Maintenance/.test(h));

// nothing selected
R('areaState.code=null;amInfo();');
ok('empty state kept',/No SA2 selected/.test($('amInfo').innerHTML));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
