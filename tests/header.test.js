// Website header and footer (from the Initiative's pack, 24 Nov 2026)
const {boot}=require('./harness.js');
const fs=require('fs');
let pass=0,fail=0;const fails=[];
const ok=(n,c,e)=>{if(c)pass++;else{fail++;fails.push(n+(e!==undefined?'  ['+e+']':''));}};
const eq=(n,a,b)=>ok(n,a===b,JSON.stringify(a)+' vs '+JSON.stringify(b));
const H=fs.readFileSync(require('path').join(__dirname,'..','dist','index.html'),'utf8');
const w=boot();const d=w.document;const $=id=>d.getElementById(id);
const R=c=>w.__run(c);

// ---- structure ----
ok('skip link points at #content',d.querySelector('a.skip')&&d.querySelector('a.skip').getAttribute('href')==='#content');
ok('#content exists',!!$('content'));
ok('sticky site header present',!!d.querySelector('header.site-header'));
ok('page hero header is not the site header',d.querySelectorAll('header').length===2&&d.querySelector('.wrap>header')!==d.querySelector('header.site-header'));
ok('main, mobile and site-map navs are labelled',['Main','Mobile','Site map'].every(l=>d.querySelector('nav[aria-label="'+l+'"]')));
ok('logo is the cream SVG, header and footer',d.querySelectorAll('img[src^="data:image/svg+xml;base64"]').length===2);
ok('header logo link has an accessible name',/National Children's Theatre Initiative/.test(d.querySelector('.brand').getAttribute('aria-label')));
ok('Inter is embedded (no Google Fonts)',/font-family:'Inter'/.test(H)&&!/fonts\.googleapis/.test(H));
ok('old topbar, bottom tabs and old footer are gone',!/class="topbar"|id="mobtabs"|class="sitefoot"/.test(H));

// ---- nav current state ----
eq('Index is current on load',d.querySelector('.main-nav a[aria-current="page"]').dataset.nav,'venues');
w.showPage('tours');
eq('Tours becomes current',d.querySelector('.main-nav a[aria-current="page"]').dataset.nav,'tours');
eq('only one item is current',d.querySelectorAll('.main-nav a[aria-current]').length,1);
ok('the active class is kept for the nav items',$('nav-tours').classList.contains('active')&&!$('nav-venues').classList.contains('active'));
w.showPage('about');
eq('About becomes current in the mobile menu too',d.querySelector('.mobile-menu a[aria-current="page"]').dataset.nav,'about');
w.showPage('venues');

// ---- burger ----
const burger=d.querySelector('[data-burger]'),menu=$('mobile-menu');
eq('menu starts closed',menu.hidden,true);
eq('burger starts collapsed',burger.getAttribute('aria-expanded'),'false');
burger.click();
eq('burger opens the menu',menu.hidden,false);
eq('aria-expanded true',burger.getAttribute('aria-expanded'),'true');
eq('label flips to Close',burger.getAttribute('aria-label'),'Close menu');
d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Escape'}));
eq('Escape closes the menu',menu.hidden,true);
burger.click();
$('m-tours').click();
eq('tapping a link closes the menu',menu.hidden,true);
ok('the link carries its own navigation handler',/showPage\('tours'\)/.test($('m-tours').getAttribute('onclick')));
w.showPage('venues');
burger.click();w.showPage('about');
eq('changing page closes the menu',menu.hidden,true);
w.showPage('venues');

// ---- account menu ----
eq('no account menu when signed out',$('authbox').innerHTML,'');
eq('mobile account group hidden when signed out',$('m-account').hidden,true);
R('SESSION={user:{email:"a@b.c"}};EDIT=false;renderAuth();');
ok('desktop Account button appears',!!$('acctBtn'));
const labels=()=>Array.from($('usermenu').querySelectorAll('button')).map(b=>b.textContent.trim()).join(' | ');
eq('non-admin sees Profile and Log out',labels(),'Profile | Log out');
eq('mobile account group appears',$('m-account').hidden,false);
eq('mobile account list matches',Array.from($('m-sub-account').querySelectorAll('button')).map(b=>b.textContent.trim()).join(' | '),'Profile | Log out');
R('toggleUserMenu()');
ok('Account opens the dropdown',$('usermenu').classList.contains('open'));
eq('aria-expanded follows',$('acctBtn').getAttribute('aria-expanded'),'true');
R('closeUserMenu()');
eq('closing resets aria-expanded',$('acctBtn').getAttribute('aria-expanded'),'false');
R('EDIT=true;renderAuth();');
eq('admin sees the audit tools',labels(),'Profile | Users | Location audit | Change log | Version history | Maintenance | Log out');
ok('Audit group label present',/menugrp">Audit</.test($('usermenu').innerHTML));
// accordion
burger.click();
const tg=d.querySelector('.m-toggle');tg.click();
eq('account accordion opens',$('m-sub-account').hidden,false);
tg.click();
eq('and closes',$('m-sub-account').hidden,true);
burger.click();
R('SESSION=null;renderAuth();');
eq('signing out clears both menus',$('authbox').innerHTML+$('m-sub-account').innerHTML,'');

// ---- footer ----
const ack=d.querySelector('.footer-ack').textContent;
ok('Acknowledgement of Country word for word',ack.includes('We acknowledge the many Traditional Custodians of Country throughout Australia and honour their Elders past and present.')&&ack.includes('We respect their deep enduring connection to their lands, waterways, and surrounding clan groups since time immemorial.')&&ack.includes('We are privileged to gather on this Country and to share knowledge, culture and art, now and with future generations.'));
ok('first paragraph bold',/<p class="footer-ack"><strong>We acknowledge/.test(H));
eq('copyright year is current',d.querySelector('[data-year]').textContent,String(new Date().getFullYear()));
eq('four legal links',d.querySelectorAll('.footer-legal a').length,4);
ok('legal links go to the Initiative site',Array.from(d.querySelectorAll('.footer-legal a')).every(a=>a.href.startsWith('https://childrenstheatre.com.au/')));
ok('social links only where a link exists',d.querySelectorAll('.footer-social a').length===2&&!/aria-label="Vimeo/.test(H));
ok('external links are safe',Array.from(d.querySelectorAll('.footer a[target=_blank],.site-footer a[target=_blank]')).every(a=>/noopener/.test(a.rel)));

// ---- wording rules, header and footer text only ----
const txt=(d.querySelector('.site-header').textContent+' '+d.querySelector('.site-footer').textContent).replace(/\s+/g,' ');
ok('no "NCTI" in header or footer text',!/NCTI/.test(txt));
ok('no em-dashes in header or footer text',!/—/.test(txt));
ok('no "NCTI" in the sign-in text',!/contact the NCTI/.test(H));
ok('menu labels never end in a full stop',Array.from(d.querySelectorAll('.main-nav a,.mobile-menu a')).every(a=>!/\.\s*$/.test(a.textContent)));

// ---- layout hooks ----
ok('the page header rule no longer hits the site header',/\.wrap>header\{display:flex/.test(H)&&!/\nheader\{display:flex/.test(H));
ok('sticky offsets use the header height',/--hdr:86px/.test(H)&&/\.siderail\{[^}]*top:calc\(var\(--hdr\) \+ 10px\)/.test(H));
ok('gate hides the new footer',/querySelector\('\.site-footer'\)/.test(H));
ok('reports can still find the logo',/querySelector\('\.brandlogo'\)/.test(H)&&/class="brandlogo"/.test(H));

console.log('\n'+pass+' passed, '+fail+' failed');
if(fails.length){console.log('\nFAILURES:');fails.forEach(f=>console.log('  ✗ '+f));process.exit(1);}
