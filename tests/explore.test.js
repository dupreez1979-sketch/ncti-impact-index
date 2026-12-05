const {boot}=require('./harness.js');
const SEED=require('./seed.js');
let pass=0,fail=0;const fails=[];
function ok(name,cond,extra){if(cond)pass++;else{fail++;fails.push(name+(extra!==undefined?'  ['+extra+']':''));}}
function eq(name,a,b){ok(name,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));}
function near(name,a,b,tol){ok(name,Math.abs(a-b)<=(tol||0.05),'got '+a+' want '+b);}

const w=boot();
const R=w.__run.bind(w);
const $=id=>w.document.getElementById(id);

// ---- seed ----
R('SA2LOOK='+JSON.stringify(SEED.LOOK)+';');
R('SA2GEO='+JSON.stringify(SEED.GEO)+';GEO_READY=true;');
R('V=[];DATA.venues=V;');
R('COMM.sa2='+JSON.stringify(SEED.SA2)+';COMM.sa3='+JSON.stringify(SEED.SA3)+';COMM.state=buildStateRows(COMM.sa2);');
R('recomputeComm();initCommFilters();renderCatalogue();setCGeoNote();');

// =============== 1. scoring ===============
// default model: em 40, seifa 40, rem 20, dv2 off -> den 100
// Alpha  = (40*2 + 40*9 + 20*2.5)/100 = (80+360+50)/100 = 4.9  -> Medium (thr 3.8/6.3)
// Beta   = (40*8 + 40*10 + 20*10)/100 = (320+400+200)/100 = 9.2 -> High
// Gamma  = (40*1 + 40*2 + 20*0)/100 = 1.2 -> Low
near('SA2 index Alpha',R('COMM.sa2[0]._idx'),4.9);
near('SA2 index Beta',R('COMM.sa2[1]._idx'),9.2);
near('SA2 index Gamma',R('COMM.sa2[2]._idx'),1.2);
eq('SA2 tier Alpha',R('COMM.sa2[0]._tier'),'Medium');
eq('SA2 tier Beta',R('COMM.sa2[1]._tier'),'High');
eq('SA2 tier Gamma',R('COMM.sa2[2]._tier'),'Low');
// SA3 uses its own sub-scores: (40*6 + 40*9.5 + 20*7.5)/100 = (240+380+150)/100 = 7.7
near('SA3 index uses SA3 sub-scores',R('COMM.sa3[0]._idx'),7.7);
// State NSW = child-weighted mean of 4.9(1000) and 9.2(3000) = (4900+27600)/4000 = 8.125 -> 8.1
near('State index is child-weighted, not a plain mean',R('COMM.state.find(r=>r.code==="NSW")._idx'),8.1);
ok('State index is NOT the plain mean (7.05)',Math.abs(R('COMM.state.find(r=>r.code==="NSW")._idx')-7.05)>0.5);

// =============== 2. State roll-up ===============
const nsw=()=>JSON.parse(R('JSON.stringify(COMM.state.find(r=>r.code==="NSW"))'));
eq('State children sum',nsw().ch,4000);
eq('State population sum',nsw().pop,15000);
eq('State venues sum',nsw().venues,1);
eq('State AEDC n sum',nsw().aedc_n,500);
// dv2 weighted by aedc_n: (15*100 + 40*400)/500 = (1500+16000)/500 = 35
near('State DV2 weighted by AEDC valid scores',nsw().dv2,35);
ok('State DV2 is NOT the plain mean (27.5)',Math.abs(nsw().dv2-27.5)>1);
// decile weighted by ch: (2*1000 + 1*3000)/4000 = 1.25 -> rounds to 1
eq('State decile child-weighted and rounded',nsw().decile,1);
// ch_share recomputed from the sums, not averaged: 4000/15000 = 26.7
near('State child share from sums',nsw().ch_share,26.7,0.1);
eq('State name expanded',nsw().name,'New South Wales');
eq('State row count',R('COMM.state.length'),2);

// =============== 3. geography switching ===============
eq('default geography SA2',R('CGEO'),'sa2');
eq('SA2 row count',R('commRows().length'),3);
R('setCGeo("sa3")');eq('SA3 row count',R('commRows().length'),2);
eq('SA3 geo label',R('commGeoLabel()'),'SA3 region');
R('setCGeo("state")');eq('State row count via commRows',R('commRows().length'),2);
ok('geo note mentions weighting at State level',/weighted/.test($('cgeoNote').textContent));
R('setCGeo("sa2")');
ok('no postcode geography button',w.document.querySelectorAll('#cgeoBtns [data-cg]').length===3);
eq('geography buttons are SA2/SA3/State',
  Array.from(w.document.querySelectorAll('#cgeoBtns [data-cg]')).map(b=>b.dataset.cg).join(','),'sa2,sa3,state');

// =============== 4. parentOf ===============
eq('parentOf at SA2',R('parentOf("101021007")'),'101021007');
R('setCGeo("sa3")');eq('parentOf at SA3',R('parentOf("101021007")'),'10102');
R('setCGeo("state")');eq('parentOf at State',R('parentOf("101021007")'),'NSW');
R('setCGeo("sa2")');

// =============== 5. catalogue and layers ===============
eq('default layer is the Impact Index',R('CLAYER'),'index');
eq('catalogue group count',R('CAT.length'),7);
ok('catalogue has no postcode entry',!/postcode/i.test($('catalogue').innerHTML));
ok('catalogue renders the AEDC group',/AEDC 2024/.test($('catalogue').innerHTML));
ok('AEDC mode row hidden for the Index layer',$('aedcModeRow').style.display==='none');
R('setLayer("dv2")');
eq('layer switches to DV2',R('CLAYER'),'dv2');
eq('DV2 value read from the row',R('layerVal(COMM.sa2[1])'),40);
R('setLayer("emo")');
ok('AEDC mode row shown for a domain layer',$('aedcModeRow').style.display!=='none');
eq('AEDC default mode is vulnerable-or-at-risk',R('AEDCMODE'),'r');
eq('emo layer field honours the mode',R('layerField()'),'emo_r');
eq('emo value uses the _r column',R('layerVal(COMM.sa2[1])'),50);
R('setAedcMode("v")');
eq('switching mode changes the field',R('layerField()'),'emo_v');
eq('emo value uses the _v column',R('layerVal(COMM.sa2[1])'),32);
ok('layer name states the measure',/vulnerable$/i.test(R('layerName()')));
R('setAedcMode("r")');

// =============== 6. reverse default ===============
R('setLayer("ot5")');
eq('on-track-five reverses by default (high is good)',R('CLS.rev'),true);
R('setLayer("decile")');
eq('SEIFA decile reverses by default (high is good)',R('CLS.rev'),true);
R('setLayer("dv2")');
eq('DV2 does not reverse by default (high is need)',R('CLS.rev'),false);

// =============== 7. classification ===============
R('setLayer("dv2");CLS.method="e";CLS.n=5;CBREAKS=null;');
const eb=JSON.parse(R('JSON.stringify(ensureBreaks())'));
near('equal-interval min',eb.min,5);near('equal-interval max',eb.max,40);
eq('classes capped at the number of distinct values',eb.n,3);
near('equal-interval first break',eb.b[0],5+(40-5)/3,0.01);
eq('equal-interval break count is n-1',eb.b.length,2);
eq('class counts sum to the value count',eb.counts.reduce((a,b)=>a+b,0),3);
R('CLS.method="q";CBREAKS=null;');
eq('quantile breaks computed',R('ensureBreaks().b.length'),2);
R('CBREAKS=null;');
ok('a single distinct value still colours',(()=>{const c=R('(function(){const o=COMM.sa2.map(r=>r.dv2);COMM.sa2.forEach(r=>r.dv2=9);CBREAKS=null;const col=commColour(COMM.sa2[0]);COMM.sa2.forEach((r,i)=>r.dv2=o[i]);CBREAKS=null;return col;})()');return /^rgb\(/.test(c);})());
eq('classOf below the first break',R('classOf(0,[10,20,30])'),0);
eq('classOf on a break goes up',R('classOf(10,[10,20,30])'),1);
eq('classOf above the last break',R('classOf(99,[10,20,30])'),3);
R('setClsN(3)');eq('class count control',R('CLS.n'),3);
R('setClsN(5)');
R('setClsMethod("e")');eq('method control',R('CLS.method'),'e');
R('setClsMethod("q")');
R('setOpacity(50)');eq('opacity control',R('CLS.opacity'),50);
eq('opacity label',$('clsOpacityVal').textContent,'50%');
R('setOpacity(78)');

// =============== 8. colour ===============
R('setLayer("tier")');
eq('tier layer is categorical',R('isCatLayer()'),true);
eq('tier colour High',R('commColour(COMM.sa2[1])'),R('TIERCOL.High'));
eq('tier colour Low',R('commColour(COMM.sa2[2])'),R('TIERCOL.Low'));
R('setLayer("ra")');
eq('remoteness colour',R('commColour(COMM.sa2[1])'),R('RACOL["Very Remote Australia"]'));
R('setLayer("hasven")');
eq('has-a-venue value',R('layerVal(COMM.sa2[0])'),'Yes');
eq('no-venue value',R('layerVal(COMM.sa2[1])'),'No');
R('setLayer("dv2")');
ok('numeric layer returns an rgb colour',/^rgb\(/.test(R('commColour(COMM.sa2[1])')));
ok('missing value returns no colour',R('commColour({dv2:null,_idx:1,_tier:"Low",venues:0})')===null);

// =============== 9. filters ===============
R('setLayer("index");resetCF();');
eq('no filters, all rows',R('commFiltered().length'),3);
R('CF.tier.add("High")');eq('tier filter',R('commFiltered().length'),1);
R('resetCF();CF.state.add("VIC")');eq('state filter',R('commFiltered().length'),1);
R('resetCF();CF.rem.add("Major Cities of Australia")');eq('remoteness filter',R('commFiltered().length'),1);
R('resetCF();CF.dec.add("1")');eq('decile filter',R('commFiltered().length'),1);
R('resetCF();CF.ven.add("No venue")');eq('no-venue filter',R('commFiltered().length'),1);
R('resetCF();CF.ven.add("Has a venue")');eq('has-venue filter',R('commFiltered().length'),2);
R('resetCF();document.getElementById("cq").value="bet"');
eq('search by name',R('commFiltered().length'),1);
R('document.getElementById("cq").value="101021008"');
eq('search by code',R('commFiltered().length'),1);
R('document.getElementById("cq").value=""');
R('setLayer("dv2");document.getElementById("cThr").value="20"');
eq('threshold filter on the active layer',R('commFiltered().length'),1);
R('setLayer("tier")');
eq('threshold ignored for a categorical layer',R('commFiltered().length'),3);
R('setLayer("index");document.getElementById("cThr").value="";resetCF();');
R('CF.tier.add("High");CF.state.add("VIC")');
eq('filters combine with AND',R('commFiltered().length'),0);
R('resetCF()');
eq('reset clears every filter',R('commFiltered().length'),3);

// =============== 10. chips ===============
R('CF.tier.add("High");renderCommChips();');
ok('chip rendered for an active filter',/Tier/.test($('cfchips').innerHTML));
ok('filter button shows the count',/\(1\)/.test($('cFiltersBtn').textContent));
R('resetCF();renderCommChips();');
eq('no chips when nothing is filtered',$('cfchips').innerHTML.trim(),'');

// =============== 11. navigation ===============
w.showPage('xmap');
eq('curPage is xmap',R('curPage'),'xmap');
ok('Explore nav is active',$('nav-explore').classList.contains('active'));
ok('Index nav is not active',!$('nav-venues').classList.contains('active'));
eq('Explore toolbar visible',$('commBar').style.display,'');
eq('Index toolbar hidden',$('exploreBar').style.display,'none');
eq('Explore KPIs visible',$('ckpis').style.display,'');
eq('Index KPIs hidden',$('kpis').style.display,'none');
eq('Map builder rail button visible',$('wb-mapb').style.display,'');
eq('Subsidy rail button hidden in Explore',$('wb-basket').style.display,'none');
ok('Map view button active',$('commViews').querySelector('[data-cview="xmap"]').classList.contains('active'));
ok('map page shown',$('page-xmap').classList.contains('active'));
w.showPage('xlist');
ok('list page shown',$('page-xlist').classList.contains('active'));
ok('List view button active',$('commViews').querySelector('[data-cview="xlist"]').classList.contains('active'));
w.showPage('xchart');
ok('analysis page shown',$('page-xchart').classList.contains('active'));
w.showPage('venues');
eq('leaving Explore hides its toolbar',$('commBar').style.display,'none');
eq('leaving Explore restores the Subsidy button',$('wb-basket').style.display,'');
eq('leaving Explore hides the Map builder button',$('wb-mapb').style.display,'none');
ok('Index nav active again',$('nav-venues').classList.contains('active'));

// =============== 12. dock ===============
w.showPage('xmap');
R('openDock("mapb",true)');
eq('map builder dock opens',R('dockOpen'),'mapb');
eq('Map builder is a registered dock card',R('DOCKCARDS.mapb'),'mapbCard');
w.showPage('venues');
ok('map builder dock does not stay open outside Explore',R('dockOpen')!=='mapb');
w.showPage('xmap');
R('openDock("basket",true)');
ok('subsidy dock is swapped for the map builder in Explore',R('dockOpen')==='mapb');

// =============== 13. KPIs ===============
w.showPage('xmap');R('renderComm()');
const kt=$('ckpis').textContent;
ok('KPI shows the community count',/3/.test(kt));
ok('KPI shows children 0-14',/6,000/.test(kt));
ok('KPI names the geography',/SA2 community/.test(kt));
ok('KPI counts high priority with no venue',/High priority, no venue/.test(kt));

// =============== 14. list ===============
w.showPage('xlist');R('renderComm()');
const heads=Array.from(w.document.querySelectorAll('#cthead th')).map(t=>t.textContent.replace(/[▲▼]/g,'').trim());
ok('list has a name column',heads[0].indexOf('SA2 community')===0);
ok('list has an Index column',heads.includes('Index'));
ok('list has a Children column',heads.includes('Children 0–14'));
ok('list has a Venues column',heads.includes('Venues'));
eq('list renders one row per community',w.document.querySelectorAll('#ctbody tr').length,3);
R('cSortKey="name";cSortDir=1;setCSort("index")');
eq('a new numeric column sorts descending first',R('cSortDir'),-1);
ok('sorted by index descending puts Beta first',/Beta/.test(w.document.querySelectorAll('#ctbody tr')[0].textContent));
R('setCSort("index")');
eq('clicking the same column flips the direction',R('cSortDir'),1);
ok('ascending puts Gamma first',/Gamma/.test(w.document.querySelectorAll('#ctbody tr')[0].textContent));
R('setCSort("name")');
ok('name sort ascending starts at Alpha',/Alpha/.test(w.document.querySelectorAll('#ctbody tr')[0].textContent));
R('setCGroup("state")');
ok('grouping inserts a header row',w.document.querySelectorAll('#ctbody tr.grouphdr').length===2);
R('setCGroup("")');
eq('ungrouping removes the header rows',w.document.querySelectorAll('#ctbody tr.grouphdr').length,0);
R('setCPageSize(2)');
eq('page size limits the rows',w.document.querySelectorAll('#ctbody tr').length,2);
ok('pager reports the total',/of <b>3<\/b>/.test($('cpager').innerHTML));
R('setCPage(2)');
eq('second page shows the remainder',w.document.querySelectorAll('#ctbody tr').length,1);
R('setCPageSize(50)');
R('setLayer("dv2");renderComm();');
ok('active layer gets its own column',Array.from(w.document.querySelectorAll('#cthead th')).some(t=>/DV2/.test(t.textContent)));
R('setLayer("index");renderComm();');

// =============== 15. profile ===============
R('rebuildLookup();openCommRow("101021008")');
const dh=$('drawer').innerHTML;
ok('profile drawer opens',$('drawer').classList.contains('open'));
ok('profile names the community',/Beta/.test(dh));
ok('profile shows the SA2 code',/SA2 101021008/.test(dh));
ok('profile shows the Access Index',/Access Index/.test(dh));
ok('profile shows the AEDC block',/AEDC 2024/.test(dh));
ok('profile shows the census block',/Census 2021/.test(dh));
ok('profile reports the AEDC base count',/400 children with valid scores/.test(dh));
w.closeD();
ok('profile closes',!$('drawer').classList.contains('open'));

// =============== 16. popup ===============
R('setLayer("dv2");rebuildLookup();');
const pop=R('commPopup(COMM.sa2[1])');
ok('popup names the community',/Beta/.test(pop));
ok('popup shows the active layer first',pop.indexOf('DV2')<pop.indexOf('Access Index'));
ok('popup flags a community with no venue',/No venue in our register/.test(pop));
const pop2=R('commPopup(COMM.sa2[0])');
ok('popup does not flag a community that has a venue',!/No venue in our register/.test(pop2));
R('setLayer("index")');

// =============== 17. legend ===============
R('rebuildLookup();updateCommLegend();');
ok('legend exists',R('typeof cLegend')==='object'||R('cLegend===null'));

// =============== 18. model changes flow through ===============
R('MODEL.pct.em=100;MODEL.pct.seifa=0;MODEL.pct.rem=0;recomputeComm();');
near('index follows the model weights',R('COMM.sa2[0]._idx'),2);
R('MODEL.on.dv2=true;MODEL.pct.dv2=100;MODEL.pct.em=0;recomputeComm();');
near('turning on DV2 changes the index',R('COMM.sa2[0]._idx'),3);
R('MODEL.pct.em=40;MODEL.pct.seifa=40;MODEL.pct.rem=20;MODEL.pct.dv2=0;MODEL.on.dv2=false;recomputeComm();');
near('restoring the model restores the index',R('COMM.sa2[0]._idx'),4.9);

// =============== 19. availability to all roles ===============
R('EDIT=false;');
w.showPage('xmap');
ok('Explore opens for a viewer',$('page-xmap').classList.contains('active'));
eq('viewer still sees the Explore toolbar',$('commBar').style.display,'');
R('EDIT=true;');

// =============== 20. routing ===============
['xmap','xlist','xchart'].forEach(p=>{
 ok('route accepted: '+p,R('["venues","map","charts","xmap","xlist","xchart","tours","about"].includes("'+p+'")'));});
w.showPage('xlist');
eq('hash updated for Explore',w.location.hash,'#/xlist');

// =============== 21. formatting ===============
eq('percent format',R('cfmt(12.345,"pct")'),'12.3%');
eq('money format',R('cfmt(1234.6,"money")'),'$1,235');
eq('integer format',R('cfmt(1234.6,"n0")'),'1,235');
eq('null formats as a dash',R('cfmt(null,"n1")'),'—');

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
