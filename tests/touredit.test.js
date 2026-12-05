const {boot}=require('./harness.js');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,'got '+JSON.stringify(a)+' want '+JSON.stringify(b));
const w=boot();const R=w.__run.bind(w);const $=id=>w.document.getElementById(id);
const tick=()=>new Promise(r=>setImmediate(r));
(async()=>{

R(`window.__updates=[];
sbc={from:t=>({update:vals=>({eq:(k,id)=>{window.__updates.push({t,vals,id});return Promise.resolve({error:null});}})})};`);

R(`V=[];DATA.venues=V;EDIT=true;
COMPANIES=[{id:1,name:'Monkey Baa Theatre Company',address:null},{id:2,name:'Barking Gecko Arts',address:null}];
SHOWS=[{id:10,company_id:1,title:'The Rainbow Fish'},{id:11,company_id:2,title:'Kaboom! (demo)'},{id:12,company_id:2,title:'Ruckus (demo)'}];
TOURS=[{id:7,show_id:10,name:'2028 National Tour',model:null,sources:null,default_fee:12500},
       {id:8,show_id:11,name:'WA + QLD Tour (demo)',model:null,sources:null,default_fee:12500}];
ALLTV=[];curCompany=1;curShow=10;curTour=7;tourVenues=[];
buildInd();recompute();initFilters();`);

R('openTourEdit(8)');
ok('modal opens',$('tourEditModal').classList.contains('open'));
eq('company preselected',$('te_co').value,'2');
eq('work preselected',$('te_sh').value,'11');
eq('tour name prefilled',$('te_name').value,'WA + QLD Tour (demo)');
eq('default fee prefilled',$('te_fee').value,'12500');
const coOpts=Array.from($('te_co').options).map(o=>o.textContent);
ok('all companies listed',coOpts.includes('Monkey Baa Theatre Company')&&coOpts.includes('Barking Gecko Arts'));
const shOpts=Array.from($('te_sh').options).map(o=>o.textContent);
ok('only this company works listed',shOpts.includes('Kaboom! (demo)')&&!shOpts.includes('The Rainbow Fish'));

R('document.getElementById("te_co").value="1";teCoChanged();');
const shOpts2=Array.from($('te_sh').options).map(o=>o.textContent);
ok('works follow the company',shOpts2.includes('The Rainbow Fish')&&!shOpts2.includes('Kaboom! (demo)'));

R('document.getElementById("te_sh").value="10";document.getElementById("te_name").value="Renamed Demo Tour";document.getElementById("te_fee").value="14000";');
R('saveTourEdit()');
await tick();await tick();
const st=JSON.parse(R('JSON.stringify({u:window.__updates,t:TOURS.find(x=>x.id===8)})'));
eq('one update sent to tours',st.u.filter(x=>x.t==='tours').length,1);
eq('update carries the new name',st.u[0].vals.name,'Renamed Demo Tour');
eq('update carries the new show',st.u[0].vals.show_id,10);
eq('update carries the new fee',st.u[0].vals.default_fee,14000);
eq('local tour renamed',st.t.name,'Renamed Demo Tour');
eq('local tour moved',st.t.show_id,10);
ok('modal closed after save',!$('tourEditModal').classList.contains('open'));

R('openTourEdit(7);document.getElementById("te_name").value="";');
R('saveTourEdit()');await tick();
ok('empty name blocked',/Enter a tour name/.test($('te_msg').textContent));
ok('modal stays open on error',$('tourEditModal').classList.contains('open'));
R('closeTourEdit()');
ok('cancel closes',!$('tourEditModal').classList.contains('open'));

R('openTourEdit(8)');
R('teRenameCompany()');
ok('rename prompt opens',$('modelmodal').classList.contains('open'));
R('document.getElementById("mm_input").value="Barking Gecko";submitName();');
await tick();await tick();
const st2=JSON.parse(R('JSON.stringify({u:window.__updates.filter(x=>x.t==="companies"),c:COMPANIES.find(c=>c.id===1)})'));
eq('company update sent',st2.u.length,1);
eq('company renamed locally (tour now sits under company 1)',st2.c.name,'Barking Gecko');

R('teRenameShow()');
R('document.getElementById("mm_input").value="Fixed Title";submitName();');
await tick();await tick();
const st3=JSON.parse(R('JSON.stringify(window.__updates.filter(x=>x.t==="shows"))'));
eq('show update sent',st3.length,1);

R('closeTourEdit();EDIT=false;openTourEdit(8);');
ok('viewer cannot open the editor',!$('tourEditModal').classList.contains('open'));
R('EDIT=true;');

R('curTour=7;editTour();');
ok('editTour opens the full editor',$('tourEditModal').classList.contains('open'));
eq('editTour targets the active tour',$('te_name').value,'2028 National Tour');
R('closeTourEdit()');

R('showPage("tours");renderToursPage();');
ok('rows carry an edit-details button',/openTourEdit\(/.test(w.document.getElementById('toursBody').innerHTML));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
})();
