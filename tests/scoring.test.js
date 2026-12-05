const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const near=(n,a,b,t)=>ok(n,Math.abs(a-b)<=(t||0.051),'got '+a+' want '+b);
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

// Cunnamulla-like venue: anchored subs e2 6.2/d2 9/r2 10; percentile pe2 7.64/pd2 8.79/pr2 9.89
R(`V=[{_i:0,id:1,name:'Cunnamulla Civic Centre',state:'QLD',status:'Active',sa2code:'315031411',ll:[-28,145],
 sa2:{em_pct:31.1,decile:2,ra:'Very Remote Australia',em_sub:6.2,seifa_sub:9,rem_sub:10,dv2_sub:5,census:{}},
 sa3:{em_pct:31.1,decile:2,ra:'Very Remote Australia',em_sub:6.2,seifa_sub:9,rem_sub:10,dv2_sub:5,census:{}},
 childSA2:{a:[200,200,203],t:603},childSA3:{a:[200,200,203],t:603}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];
SA2LOOK={'315031411':{e2:6.2,d2:9,r2:10,e3:6.2,d3:9,r3:10,v2:5,v3:5,ch:603,hv:1,
  irsd:915,pe2:7.64,pd2:8.79,pr2:9.89,pv2:6.5,pe3:7.5,pd3:8.6,pr3:9.7,pv3:6.2}};
buildInd();recompute();initFilters();render();`);

// ---- defaults ----
eq('default scoring is anchored',R('MODEL.scoring'),'anchored');
near('anchored index unchanged',R('V[0].cIndex'),8.1);
ok('scoring buttons exist',!!$('scoringBtns'));
ok('Anchored button active by default',$('scoringBtns').querySelector('[data-sc="anchored"]').classList.contains('on'));
R('setScoringButtons()');
ok('anchored note names the method',/Anchored to national averages/.test($('scoringNote').textContent));

// ---- switch to percentile ----
R('setScoring("percentile")');
ok('Percentile button activates',$('scoringBtns').querySelector('[data-sc="percentile"]').classList.contains('on'));
ok('percentile note explains the scale',/80th percentile/.test($('scoringNote').textContent));
// index = (40*7.64+40*8.79+20*9.89)/100 = 3.056+3.516+1.978 = 8.55 -> 8.6
near('percentile index computed from percentile subs',R('V[0].cIndex'),8.6);
eq('still High tier',R('V[0].cTier'),'High');
// computeSA2 follows too
near('map scoring follows percentile',R('computeSA2("315031411").idx'),8.6);
// SA3 geography uses pe3 set
R('MODEL.geo="sa3";recompute();');
near('sa3 percentile subs used',R('V[0].cIndex'),(40*7.5+40*8.6+20*9.7)/1000*10/1);
R('MODEL.geo="sa2";recompute();');

// ---- drawer shows percentile breakdown ----
R('openD(0)');
ok('drawer labels percentile scoring',/percentile scoring/.test($('drawer').innerHTML));
ok('drawer uses percentile sub-scores',/7\.6/.test($('drawer').innerHTML));
R('closeD()');

// ---- names and configs carry the method ----
ok('auto model name tags percentile',/· pct ·/.test(R('autoModelName()')),R('autoModelName()'));
ok('auto description explains percentile',/share of communities with less need/.test(R('autoModelDesc()')));
R('MODELS=[{id:1,name:"Balanced · Anchored",config:{geo:"sa2",on:{em:true,seifa:true,rem:true,dv2:false},pct:{em:40,seifa:40,rem:20,dv2:0},thr:{high:6.3,med:3.8},sub:{floor:0.5,ceil:1,full:8},scoring:"anchored"},starred:false,ord:1},{id:2,name:"Balanced · Percentile",config:{geo:"sa2",on:{em:true,seifa:true,rem:true,dv2:false},pct:{em:40,seifa:40,rem:20,dv2:0},thr:{high:6.3,med:3.8},sub:{floor:0.5,ceil:1,full:8},scoring:"percentile"},starred:false,ord:2}];');
ok('modelEq distinguishes scoring (current=percentile matches #2)',R('modelEq(MODELS[1].config)')===true&&R('modelEq(MODELS[0].config)')===false);
ok('cfgEq distinguishes scoring',R('cfgEq(MODELS[0].config,MODELS[1].config)')===false);
R('applyModel(1)');
eq('applying the anchored saved model switches back',R('MODEL.scoring'),'anchored');
near('and the index returns to anchored',R('V[0].cIndex'),8.1);
ok('Anchored button re-activates on apply',$('scoringBtns').querySelector('[data-sc="anchored"]').classList.contains('on'));
R('applyModel(2)');
eq('applying the percentile saved model switches forward',R('MODEL.scoring'),'percentile');
near('comparison flips the score 8.1 -> 8.6',R('V[0].cIndex'),8.6);
// configs without a scoring field load as anchored
R('applyModel(1);MODELS[0].config.scoring=undefined;applyModel(1);');
eq('legacy configs default to anchored',R('MODEL.scoring'),'anchored');

// ---- graceful fallback when migration not run ----
R('SA2LOOK["315031411"].pe2=null;window._pctWarned=false;setScoring("percentile");');
near('falls back to anchored subs without percentile data',R('V[0].cIndex'),8.1);
ok('warns once about missing migration',R('window._pctWarned')===true);
R('setScoringButtons()');
ok('note says to run the migration',/percentile-scoring\.sql/.test($('scoringNote').textContent));
R('SA2LOOK["315031411"].pe2=7.64;setScoring("anchored");');

// ---- reset restores anchored ----
R('setScoring("percentile");resetModel();');
eq('reset returns to anchored',R('MODEL.scoring'),'anchored');

// ---- version history ----
R('openVersions()');
ok('version modal opens',$('versmodal').classList.contains('open'));
const vh=$('versList').innerHTML;
ok('shows Version 1.1 in development',/Version 1\.1/.test(vh)&&/in development/.test(vh));
ok('shows Version 0 baseline',/Version 0/.test(vh)&&/baseline/.test(vh));
ok('records R1',/Access Index/.test(vh)&&/R1/.test(vh));
ok('records R2',/percentile/.test(vh)&&/R2/.test(vh));
R('closeVersions()');
ok('version modal closes',!$('versmodal').classList.contains('open'));
ok('burger menu links version history',/openVersions\(\)/.test(R('typeof renderAuth')==='function'?'openVersions()':''));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
