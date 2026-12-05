const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

R(`V=[
 {_i:0,id:1,name:'Alpha Hall',state:'NSW',status:'Active',sa2code:'101021008',ll:[-31,150],
  sa2:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
  sa3:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
  childSA2:{a:[1,1,1],t:3000},childSA3:{a:[1,1,1],t:3000}},
 {_i:1,id:2,name:'Beta Hall',state:'QLD',status:'Active',sa2code:'315031409',ll:[-26,146],
  sa2:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
  sa3:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
  childSA2:{a:[1,1,1],t:2000},childSA3:{a:[1,1,1],t:2000}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];
buildInd();recompute();initFilters();`);

// both venues index 9.2 -> cSub 1.0 (>=8 full). Select both at basketFee 12500 -> sub 25000.
eq('venue subsidy is full',R('V[0].cSub'),1);
R('sel.add(0);sel.add(1);renderBasket();');

// ---- resolveSources semantics ----
let res=JSON.parse(R('JSON.stringify(resolveSources(25000,{},[]))'));
eq('no sources: total 0',res.total,0);
eq('no sources: full amount remaining',res.remaining,25000);
ok('no auto fund line',res.rows.length===0&&res.fund===undefined);
res=JSON.parse(R('JSON.stringify(resolveSources(25000,{},[{kind:"manual",name:"Playing Australia",amount:10000},{kind:"manual",name:"CTI Fund",amount:10000}]))'));
eq('two sources total',res.total,20000);
eq('balance still needed',res.remaining,5000);
eq('not over',res.over,false);
res=JSON.parse(R('JSON.stringify(resolveSources(25000,{},[{kind:"manual",name:"CTIF",amount:30000}]))'));
eq('over-funded flagged',res.over,true);
eq('remaining clamps at zero',res.remaining,0);

// ---- panel ----
R('sources=[];renderBasket();');
let box=$('sourcesBox').innerHTML;
ok('panel opens with Subsidy required line',/Subsidy required/.test(box));
ok('panel shows the amount',/25,000/.test(box));
ok('empty state invites building from scratch',/from scratch/.test(box));
ok('no hard-coded Investment Fund line',!/fundlbl">Children/.test(box));
ok('CTIF is a dropdown option',/option value="fund"/.test(box));
R('addSource("pa");setSourceAmount(sources[0].id,10000);');
R('addSource("fund");setSourceAmount(sources[1].id,10000);');
box=$('sourcesBox').innerHTML;
ok('CTIF added as an ordinary editable row',/Children's Theatre Investment Fund/.test(box)&&/srcrow/.test(box));
ok('total shows 20,000',/Total sources/.test(box)&&/20,000/.test(box));
ok('balance still needed shown',/Balance still needed/.test(box)&&/5,000/.test(box));
R('setSourceAmount(sources[1].id,15000);');
box=$('sourcesBox').innerHTML;
ok('fully funded state',/Fully funded/.test(box));
R('setSourceAmount(sources[1].id,25000);');
box=$('sourcesBox').innerHTML;
ok('over-funded state with amount',/Over-funded/.test(box)&&/10,000/.test(box));

// ---- KPI ----
R('render()');
const kpis=$('kpis').textContent;
ok('KPI row shows Subsidy required',/Subsidy required/.test(kpis));
ok('KPI shows the amount',/\$25,000/.test(kpis),kpis.slice(0,200));
// changes with the model: raise the full-subsidy point so cSub drops
R('MODEL.sub.floor=0.5;MODEL.thr.high=6.3;MODEL.sub.full=10;recompute();render();');
ok('KPI follows the model',!/\$25,000/.test($('kpis').textContent));
R('MODEL.sub.full=8;recompute();render();');

// ---- report path ----
R('sources=[{id:1,kind:"manual",name:"Playing Australia",amount:10000}];');
res=JSON.parse(R('JSON.stringify(resolveSources(25000,{}))'));
eq('report sees explicit rows only',res.rows.length,1);
eq('report remaining',res.remaining,15000);

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
