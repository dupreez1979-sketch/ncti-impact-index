// Explore is switched off: it must be invisible and unreachable, and the rest
// of the app must behave exactly as it did before Explore existed.
const {boot}=require('./harness.js');
const SEED=require('./seed.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);

R('SA2LOOK='+JSON.stringify(SEED.LOOK)+';SA2GEO='+JSON.stringify(SEED.GEO)+';GEO_READY=true;');
R(`V=[{_i:0,name:'Alpha Hall',state:'NSW',status:'Active',sa2code:'101021007',ll:[-35,149],
  sa2:{em_pct:25,decile:2,ra:'Inner Regional Australia',em_sub:2,seifa_sub:9,rem_sub:2.5,dv2_sub:3,census:{}},
  sa3:{em_pct:40,decile:2,ra:'Outer Regional Australia',em_sub:6,seifa_sub:9.5,rem_sub:7.5,dv2_sub:5,census:{}},
  childSA2:{a:[300,350,350],t:1000},childSA3:{a:[1200,1450,1350],t:4000}}];DATA.venues=V;`);
R('buildInd();recompute();initFilters();');

// ---- the flag ----
eq('Explore flag is off',R('EXPLORE_ON'),false);

// ---- hidden everywhere ----
eq('top nav Explore hidden',$('nav-explore').style.display,'none');
eq('mobile menu Explore hidden',$('m-explore').style.display,'none');
eq('Map builder rail button hidden',$('wb-mapb').style.display,'none');
const foot=Array.from(w.document.querySelectorAll('.footer-map a'));
const fx=foot.find(a=>a.textContent.trim()==='Explore');
ok('footer Explore link exists but is hidden',fx&&fx.style.display==='none');
const visibleNav=Array.from(w.document.querySelectorAll('.main-nav > a')).filter(b=>b.style.display!=='none').map(b=>b.textContent.trim());
eq('visible top nav is Index, Tours, About',visibleNav.join(' · '),'Index · Tours · About');

// ---- unreachable ----
w.showPage('xmap');
eq('xmap redirects to the Index',R('curPage'),'venues');
ok('Explore map page not shown',!$('page-xmap').classList.contains('active'));
ok('Index page shown instead',$('page-venues').classList.contains('active'));
w.showPage('xlist');eq('xlist redirects to the Index',R('curPage'),'venues');
w.showPage('xchart');eq('xchart redirects to the Index',R('curPage'),'venues');
eq('hash does not point at Explore',w.location.hash,'#/venues');

// ---- routing ----
eq('route rejected: xmap',R('routeOK("xmap")'),false);
eq('route rejected: xlist',R('routeOK("xlist")'),false);
eq('route rejected: xchart',R('routeOK("xchart")'),false);
['venues','map','charts','tours','about'].forEach(p=>eq('route still accepted: '+p,R('routeOK("'+p+'")'),true));

// ---- Explore chrome never appears ----
w.showPage('venues');
eq('Explore toolbar hidden',$('commBar').style.display,'none');
eq('Explore KPIs hidden',$('ckpis').style.display,'none');
eq('Explore filter card hidden',$('commFilterCard').style.display,'none');
eq('Index toolbar visible',$('exploreBar').style.display,'');
eq('Subsidy rail button visible',$('wb-basket').style.display,'');

// ---- docks unaffected ----
R('openDock("model",true)');eq('model dock opens',R('dockOpen'),'model');
R('openDock("basket",true)');eq('subsidy dock opens',R('dockOpen'),'basket');
R('openDock("mapb",true)');eq('map builder request falls back to subsidy',R('dockOpen'),'basket');

// ---- the rest of the app still works ----
['venues','map','charts','tours','about'].forEach(p=>{
 let err=null;try{w.showPage(p);}catch(e){err=e.message;}
 ok('showPage('+p+') runs clean',err===null,err);
 ok('page-'+p+' active',$('page-'+p).classList.contains('active'));});
w.showPage('venues');
ok('venue index still computed',Math.abs(R('V[0].cIndex')-4.9)<0.05,R('V[0].cIndex'));
R('F.tier.clear();F.tier.add("Medium");render()');
eq('Index filters still work',R('filtered().length'),1);
R('F.tier.clear();render()');
const navOn=()=>['nav-venues','nav-explore','nav-tours','nav-about'].filter(i=>$(i).classList.contains('active'));
['venues','tours','about'].forEach(p=>{w.showPage(p);eq('exactly one nav item active on '+p,navOn().length,1);});

// ---- the code is still there, ready to switch back on ----
ok('community data loader still present',R('typeof loadComm')==='function');
ok('map builder still present',R('typeof renderCatalogue')==='function');
ok('catalogue still defined',R('CAT.length')===7);
ok('Explore pages still in the document',!!$('page-xmap')&&!!$('page-xlist')&&!!$('page-xchart'));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
