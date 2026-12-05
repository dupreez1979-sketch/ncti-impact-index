const {boot}=require('./harness.js');
const fs=require('fs');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const H=fs.readFileSync(require('path').join(__dirname,'..','dist','index.html'),'utf8');

const impRefs=(H.match(/Impact Index/g)||[]).length;
const histRefs=(H.match(/Previously the Impact Index|Children\\u2019s Theatre Impact Index','Four indicators/g)||[]).length;
ok('the only "Impact Index" mentions are the version-history record',impRefs===histRefs&&impRefs>0,impRefs+' vs '+histRefs);
ok('title tag renamed',/<title>Children's Theatre Access Index/.test(H));
ok('hero renamed',/Children's Theatre Access <span class="pink">Index<\/span>/.test(H));
ok('login gate renamed',/Children's Theatre Access <span style="color:var\(--pink\)">Index<\/span>/.test(H));
ok('no stray "high-impact" phrasing',!/high-impact/.test(H));
ok('About carries use/does-not-mean language',/It does not mean<\/b>/.test(H)&&/impact has already been achieved/.test(H));
ok('About carries decision layers',/decision layers/.test(H)&&/implementation help, not a lower priority/.test(H));
ok('report clarifier present',/does not measure delivered impact, guarantee benefit/.test(H));
const clar=(H.match(/does not measure delivered impact, guarantee benefit/g)||[]).length;
ok('clarifier in all three reports',clar===3,clar);

const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);
R(`V=[{_i:0,id:1,name:'Alpha',state:'NSW',status:'Active',sa2code:'1',ll:[-31,150],
 sa2:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
 sa3:{em_pct:50,decile:1,ra:'Very Remote Australia',em_sub:8,seifa_sub:10,rem_sub:10,dv2_sub:7,census:{}},
 childSA2:{a:[1,1,1],t:100},childSA3:{a:[1,1,1],t:100}}];
DATA.venues=V;EDIT=true;COMPANIES=[];SHOWS=[];TOURS=[];ALLTV=[];tourVenues=[];
buildInd();recompute();initFilters();render();`);
ok('app still renders',$('kpis').textContent.length>0);
ok('scoring unchanged by rename',Math.abs(R('V[0].cIndex')-9.2)<0.05,R('V[0].cIndex'));
ok('subsidy unchanged',R('V[0].cSub')===1);
ok('About page section headings intact',/What the Index is/.test(H));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
