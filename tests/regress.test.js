// Regression: the Index, Tours and About sections must be untouched by Explore.
const {boot}=require('./harness.js');
const SEED=require('./seed.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

R('SA2LOOK='+JSON.stringify(SEED.LOOK)+';');
R('SA2GEO='+JSON.stringify(SEED.GEO)+';GEO_READY=true;');
R(`V=[{_i:0,name:'Alpha Hall',state:'NSW',status:'Active',sa2code:'101021007',ll:[-35,149],
  sa2:{em_pct:25,decile:2,ra:'Inner Regional Australia',em_sub:2,seifa_sub:9,rem_sub:2.5,dv2_sub:3,census:{}},
  sa3:{em_pct:40,decile:2,ra:'Outer Regional Australia',em_sub:6,seifa_sub:9.5,rem_sub:7.5,dv2_sub:5,census:{}},
  childSA2:{a:[300,350,350],t:1000},childSA3:{a:[1200,1450,1350],t:4000}},
 {_i:1,name:'Beta Hall',state:'NSW',status:'Active',sa2code:'101021008',ll:[-31,150],
  sa2:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
  sa3:{em_pct:40,decile:2,ra:'Outer Regional Australia',em_sub:6,seifa_sub:9.5,rem_sub:7.5,dv2_sub:5,census:{}},
  childSA2:{a:[900,1100,1000],t:3000},childSA3:{a:[1200,1450,1350],t:4000}}];DATA.venues=V;`);
R('COMM.sa2='+JSON.stringify(SEED.SA2)+';COMM.sa3='+JSON.stringify(SEED.SA3)+';COMM.state=buildStateRows(COMM.sa2);');
R('buildInd();recompute();initFilters();initCommFilters();renderCatalogue();');

// Index scoring unchanged
R('recompute()');
ok('venue index computed',Math.abs(R('V[0].cIndex')-4.9)<0.05,R('V[0].cIndex'));
eq('venue tier computed',R('V[1].cTier'),'High');

const ON=R('EXPLORE_ON');
const PAGES=['venues','map','charts','tours','about'].concat(ON?['xmap','xlist','xchart']:[]);

// each page opens without throwing
PAGES.forEach(p=>{
 let err=null;try{w.showPage(p);}catch(e){err=e.message;}
 ok('showPage('+p+') runs clean',err===null,err);
 ok('page-'+p+' active',$('page-'+p).classList.contains('active'));});

// Index toolbar restored after a round trip through Explore
w.showPage(ON?'xmap':'venues');w.showPage('venues');
eq('Index toolbar back',$('exploreBar').style.display,'');
eq('Index KPIs back',$('kpis').style.display,'');
eq('Explore toolbar hidden',$('commBar').style.display,'none');
eq('Explore KPIs hidden',$('ckpis').style.display,'none');

// docks
w.showPage('venues');R('openDock("model",true)');eq('model dock opens on Index',R('dockOpen'),'model');
R('openDock("basket",true)');eq('subsidy dock opens on Index',R('dockOpen'),'basket');
if(ON){
 w.showPage('xmap');eq('subsidy swapped out in Explore',R('dockOpen'),'mapb');
 w.showPage('venues');eq('map builder swapped out on Index',R('dockOpen'),'basket');
 R('openDock("model",true)');
 w.showPage('xmap');eq('model dock survives the move to Explore',R('dockOpen'),'model');
}else{
 R('openDock("mapb",true)');eq('map builder unreachable while Explore is off',R('dockOpen'),'basket');
}

// nav exclusivity
const navOn=()=>['nav-venues','nav-explore','nav-tours','nav-about'].filter(i=>$(i).classList.contains('active'));
['venues','tours','about'].concat(ON?['xmap']:[]).forEach(p=>{w.showPage(p);eq('exactly one nav item active on '+p,navOn().length,1);});

// header: aria-current follows the page, in the top nav and the mobile menu
const curOn=(sel)=>Array.from(w.document.querySelectorAll(sel)).filter(a=>a.getAttribute('aria-current')==='page').map(a=>a.dataset.nav).join();
if(ON){w.showPage('xlist');eq('top nav aria-current follows Explore',curOn('.main-nav a'),'explore');eq('mobile menu aria-current follows Explore',curOn('.mobile-menu a'),'explore');}
w.showPage('venues');
eq('top nav aria-current follows Index',curOn('.main-nav a'),'venues');
eq('mobile menu aria-current follows Index',curOn('.mobile-menu a'),'venues');
w.showPage('tours');
eq('top nav aria-current follows Tours',curOn('.main-nav a'),'tours');
w.showPage('venues');

// Index filters still independent of Explore filters
w.showPage('venues');R('F.tier.clear();F.tier.add("High");render()');
eq('Index filter applies to venues',R('filtered().length'),1);
if(ON){
 w.showPage('xmap');R('resetCF()');
 eq('Explore is not affected by the Index filter',R('commFiltered().length'),3);
 R('CF.tier.add("Low")');
 w.showPage('venues');R('render()');
 eq('Index is not affected by the Explore filter',R('filtered().length'),1);
}
R('F.tier.clear();resetCF();');

// model change updates both sections
R('MODEL.pct.em=100;MODEL.pct.seifa=0;MODEL.pct.rem=0;recompute();');
ok('venue index follows the model',Math.abs(R('V[0].cIndex')-2)<0.05,R('V[0].cIndex'));
ok('community index follows the same model',Math.abs(R('COMM.sa2[0]._idx')-2)<0.05,R('COMM.sa2[0]._idx'));
R('MODEL.pct.em=40;MODEL.pct.seifa=40;MODEL.pct.rem=20;recompute();');

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
