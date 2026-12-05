import json, base64, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE / "dist" / "index.html"
font_b64 = base64.b64encode(open(ASSETS / "fonts" / "CharlieKingdom.woff","rb").read()).decode()
logo_svg_b64 = base64.b64encode(open(ASSETS / "logos" / "ncti-cream.svg","rb").read()).decode()
inter_b64 = base64.b64encode(open(ASSETS / "fonts" / "inter-latin.woff2","rb").read()).decode()
poa_json = open(ASSETS / "poa2sa2.json").read()
SB_URL = "https://ezvpiobtzftmrqxdnebh.supabase.co"
SB_KEY = "sb_publishable_8gY1ugFsn9jDQPHKu81PPA_Z_xERC-c"

HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Children's Theatre Access Index — Modelling Dashboard</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"/>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<style>
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;}
#map{height:640px;width:100%;background:#dfeaf0;}
.leaflet-container{font-family:'Inter',sans-serif;}
.maplegend{background:#fff;border:1.5px solid var(--navy);border-radius:5px;box-shadow:3px 3px 0 var(--navy);padding:8px 10px;font-size:12px;line-height:1.5;}
.maplegend i{display:inline-block;width:14px;height:14px;border:1px solid var(--navy);margin-right:6px;vertical-align:-2px;}
@font-face{font-family:'Charlie Kingdom';src:url(data:font/woff;base64,__FONT__) format('woff');font-weight:400;}
@font-face{font-family:'Inter';font-style:normal;font-weight:400 700;font-display:swap;src:url(data:font/woff2;base64,__INTER__) format('woff2');}
:root{--cream:#FFF8E7;--navy:#073B4C;--pink:#EF476F;--slate:#4A5859;--yellow:#FFD166;--teal:#5BC0BE;
--em:#06D6A0;--seifa:#118AB2;--rem:#9B5DE5;--paper:#fff;
--sl-ink:#073b4c;--sl-cream:#fff8e7;--sl-cream-deep:#ffeccb;--sl-paper:#fff;--sl-hot:#ef476f;--sl-hot-deep:#d62f57;--sl-yellow:#ffd166;--sl-teal:#06d6a0;--sl-blue-pencil:#118ab2;--sl-plum:#9b5de5;--sl-spot:#ff6b35;
--sl-display:'Charlie Kingdom','Arial Black',sans-serif;--sl-body:'Inter','Helvetica Neue',system-ui,sans-serif;--sl-r-md:4px;--gutter:clamp(24px,5vw,96px);--hdr:86px;}
@media(max-width:1023px){:root{--hdr:76px;}}
@media(max-width:599px){:root{--gutter:16px;}}
html{scroll-padding-top:96px;}
*{box-sizing:border-box;}
body{margin:0;background:var(--cream);color:var(--navy);font-family:'Inter',-apple-system,Segoe UI,Roboto,sans-serif;font-size:14px;}
h1,h2,h3,.disp{font-family:'Charlie Kingdom','Inter',sans-serif;font-weight:400;letter-spacing:.3px;}
.wrap{max-width:1800px;margin:0 auto;padding:18px var(--gutter) 60px;}
.wrap>header{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:10px;}
.wrap>header h1{font-size:29px;margin:0;} .wrap>header .sub{color:var(--slate);font-size:13px;margin-top:2px;}
.topstats{display:flex;gap:24px;align-items:flex-end;flex-wrap:wrap;padding-bottom:2px;}
.tstat .tsv{font-family:'Charlie Kingdom';font-size:24px;line-height:1;color:var(--navy);white-space:nowrap;}
.tstat .tsl{font-size:10px;color:var(--slate);font-weight:600;text-transform:uppercase;letter-spacing:.3px;margin-top:4px;white-space:nowrap;}
.tstat .tsl b{font-family:'Charlie Kingdom';font-weight:400;}
.viewwrap{margin-left:auto;display:flex;align-items:center;gap:8px;}
.toursfilters{display:flex;gap:16px;flex-wrap:wrap;align-items:center;margin:14px 2px 12px;font-size:12.5px;color:var(--slate);font-weight:700;}
.toursfilters label{display:flex;align-items:center;gap:6px;}
.toursfilters label.chk{font-weight:400;}
.toursfilters select{font-family:inherit;font-size:13px;padding:5px 7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);font-weight:400;}
.tourskpis{display:flex;gap:14px;flex-wrap:wrap;margin:0 2px 16px;}
.tourskpis .tk{border:1.5px solid var(--navy);border-radius:10px;padding:10px 16px;background:#fff;box-shadow:3px 3px 0 var(--navy);min-width:118px;}
.tourskpis .tkv{font-family:'Charlie Kingdom';font-size:24px;color:var(--navy);line-height:1;}
.tourskpis .tkv.pink{color:var(--pink);}
.tourskpis .tkl{font-size:10px;text-transform:uppercase;letter-spacing:.4px;color:#4A5859;margin-top:5px;}
.tourstable{width:100%;border-collapse:collapse;font-size:13px;}
.tourstable th{position:sticky;top:0;z-index:3;background:var(--navy);color:#fff;font-size:10px;text-transform:uppercase;letter-spacing:.3px;padding:8px 10px;text-align:left;white-space:nowrap;}
.tourstable th.center{text-align:center;}.tourstable th.right{text-align:right;}
.tourstable td{padding:7px 10px;border-bottom:1px solid #Eee6cf;}
.tourstable td.center{text-align:center;}.tourstable td.right{text-align:right;font-variant-numeric:tabular-nums;}
.tourstable tbody tr:hover{background:#FFF3D6;}
.viewswitch{display:inline-flex;border:1.5px solid var(--navy);border-radius:7px;overflow:hidden;box-shadow:2px 2px 0 var(--navy);}
.viewswitch button{font-family:'Charlie Kingdom';font-size:14px;background:#fff;color:var(--navy);border:none;border-right:1.5px solid var(--navy);padding:6px 16px;cursor:pointer;transition:background .12s;}
.viewswitch button:last-child{border-right:none;}
.viewswitch button:hover{background:#FFF3D6;}
.viewswitch button.active{background:var(--navy);color:#fff;}
.viewswitch button.active:hover{background:var(--navy);}
.linkbtn{font-family:inherit;font-size:12px;padding:5px 11px;border:1.5px solid var(--teal);border-radius:5px;background:transparent;color:var(--teal);cursor:pointer;}
.linkbtn:hover{background:var(--teal);color:var(--navy);}
#authbox{display:flex;align-items:center;gap:8px;justify-content:flex-end;}
.pencil{border:none;background:none;cursor:pointer;color:var(--pink);font-size:13px;padding:0 3px;line-height:1;}
.editrow td{background:#FFF3D0;padding:12px 14px;}
.editform{display:grid;grid-template-columns:repeat(2,1fr);gap:10px 14px;max-width:660px;}
.editform label{font-size:11px;color:var(--slate);font-weight:700;text-transform:uppercase;letter-spacing:.3px;display:block;margin-bottom:3px;}
.editform input,.editform select,.editform textarea{width:100%;font-family:inherit;font-size:13px;padding:6px 8px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.editform .full{grid-column:1/-1;}
.editform input[type=checkbox]{width:auto;}
.editform .chk{display:flex;align-items:center;gap:8px;text-transform:none;letter-spacing:0;font-size:13px;color:var(--navy);font-weight:600;margin:0;cursor:pointer;}
.authmodal{position:fixed;inset:0;background:rgba(7,59,76,.42);display:none;align-items:center;justify-content:center;z-index:6000;padding:20px;}
/* Area checker: two-column layout */
.amlayout{display:flex;gap:12px;align-items:stretch;}
.ammapcol{flex:1.5;min-width:0;}
.amsidecol{flex:1;min-width:280px;max-width:390px;max-height:430px;overflow-y:auto;padding-right:2px;}
@media(max-width:860px){.amlayout{flex-direction:column;}.amsidecol{max-width:none;max-height:none;}.ammapcol #areamap{height:320px!important;}}
/* catchment member list */
.amrow{display:flex;align-items:center;gap:7px;padding:5px 7px;border-bottom:1px solid #F0E6CC;font-size:11.5px;cursor:pointer;border-radius:5px;}
.amrow:hover{background:#FFF3D6;}
.amrow .amrn{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:var(--navy);font-weight:700;}
.amrow .amrch{color:var(--slate);white-space:nowrap;}
.amrow .amridx{font-weight:800;color:var(--navy);border-radius:10px;padding:0 8px;font-size:10.5px;white-space:nowrap;}
.amrow .amrx{border:none;background:none;color:#B97E00;font-weight:800;cursor:pointer;font-size:13px;padding:0 2px;}
.amrow .amhome{font-size:9px;font-weight:800;letter-spacing:.4px;color:#fff;background:var(--navy);border-radius:8px;padding:1px 6px;}
.amdelta{display:flex;align-items:center;gap:8px;flex-wrap:wrap;background:#fff;border:1.5px solid var(--navy);border-radius:8px;padding:8px 10px;margin-top:8px;}
.amdelta .big{font-family:'Charlie Kingdom';font-size:19px;}
.amrow2{padding:6px 7px;border-bottom:1px solid #F0E6CC;cursor:pointer;border-radius:5px;}
.amrow2:hover{background:#FFF3D6;}
.amrow2 .l1{display:flex;align-items:center;gap:7px;font-size:11.5px;}
.amrow2 .l2{font-size:10px;color:var(--slate);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.amaggs{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:7px;}
.amagg{background:#fff;border:1px solid #E8D9AE;border-radius:6px;padding:5px 6px 4px;text-align:center;}
.amagg .v{font-weight:800;font-size:13px;color:var(--navy);line-height:1.1;}
.amagg .l{font-size:8.5px;color:var(--slate);text-transform:uppercase;letter-spacing:.3px;margin-top:2px;}
.amagg.dist{background:var(--navy);border-color:var(--navy);}
.amagg.dist .v{color:#fff;}
.amagg.dist .l{color:#9DB8C2;}
/* Area checker: community stat tiles */
.amcard{border:1.5px solid var(--navy);border-radius:9px;padding:10px 12px;background:#fff;}
.amhead{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:13.5px;color:var(--navy);}
.ammeta{font-size:10.5px;color:var(--slate);}
.amindex{margin-left:auto;font-weight:800;font-size:11.5px;color:var(--navy);border-radius:12px;padding:2px 10px;white-space:nowrap;}
.amtiles{display:grid;grid-template-columns:1.7fr 1fr 1fr 1fr 1fr;gap:8px;margin-top:9px;}
.amtile{background:var(--cream);border:1px solid #E3DCC4;border-radius:7px;padding:7px 8px 6px;text-align:center;}
.amtile .amv{font-weight:800;font-size:15px;color:var(--navy);line-height:1.15;}
.amtile .aml{font-size:9px;color:var(--slate);text-transform:uppercase;letter-spacing:.4px;margin-top:2px;}
.amtile .ams{font-size:9.5px;margin-top:3px;line-height:1.25;}
.amdist{background:var(--navy);border-color:var(--navy);}
.amdist .amv{color:#fff;font-size:17px;}
.amdist .aml{color:#9DB8C2;}
.amdist .ams{color:#5BC0BE;font-weight:700;}
.amsidecol .amtiles{grid-template-columns:1fr 1fr;}
.amsidecol .amdist{grid-column:span 2;}
@media(max-width:700px){.amtiles{grid-template-columns:1fr 1fr;}.amdist{grid-column:span 2;}}
.telbl{display:block;font-size:10.5px;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:var(--slate);margin:12px 0 4px;}
.terow{display:flex;gap:6px;align-items:center;}
.terow select{flex:1;min-width:0;font-family:inherit;font-size:13.5px;padding:9px 10px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy);}
#tourEditModal input{width:100%;font-family:inherit;font-size:13.5px;padding:9px 10px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy);}
.authmodal.open{display:flex;}
.authcard{background:var(--cream);border:2px solid var(--navy);border-radius:10px;box-shadow:6px 6px 0 var(--navy);padding:26px 26px 20px;max-width:420px;width:100%;position:relative;}
.authcard h2{margin:0 0 6px;font-size:25px;color:var(--navy);}.authcard h2 .pink{color:var(--pink);}
.authcard p{margin:0 0 14px;color:var(--slate);font-size:13px;line-height:1.5;}
.authcard input{width:100%;font-family:inherit;font-size:15px;padding:11px 12px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy);}
.authactions{display:flex;gap:10px;justify-content:flex-end;margin-top:16px;}
.authx{position:absolute;top:10px;right:14px;border:none;background:none;font-size:24px;color:var(--navy);cursor:pointer;line-height:1;}
.authmsg{margin-top:10px;font-size:12.5px;min-height:16px;}
.authmsg.ok{color:#0a8f6e;}.authmsg.err{color:var(--pink);}
.hero{font-size:40px;line-height:1;margin:20px 0 6px;text-transform:uppercase;color:var(--navy);}
.hero .pink{color:var(--pink);}
@media(max-width:760px){.hero{font-size:29px;}}
.btn{background:var(--pink);color:#fff;border:2px solid var(--navy);border-radius:5px;box-shadow:3px 3px 0 var(--navy);padding:9px 14px;font-weight:700;font-size:13px;cursor:pointer;font-family:inherit;}
.btn.sec{background:#fff;color:var(--navy);}
.btn:active{box-shadow:1px 1px 0 var(--navy);transform:translate(2px,2px);}
.muted{color:var(--slate);font-size:12px;}
.card{background:var(--paper);border:1.5px solid var(--navy);border-radius:6px;box-shadow:4px 4px 0 var(--navy);}
/* model controls */
.model{padding:14px 16px;margin:10px 0 14px;}
.model .top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:12px;}
.model h3{margin:0;font-size:17px;}
.geo{display:flex;gap:6px;}
.geo button{font-family:'Charlie Kingdom';font-size:15px;padding:6px 16px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);cursor:pointer;}
.geo button.on{background:var(--navy);color:#fff;}
.presets-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:14px;}
#savedmodels{display:flex;flex-direction:column;gap:8px;align-items:stretch;min-width:0;max-width:100%;}
.modelchip{display:flex;align-items:center;width:100%;max-width:100%;box-sizing:border-box;border:1.5px solid var(--navy);border-radius:6px;box-shadow:3px 3px 0 var(--navy);overflow:hidden;background:#fff;}
.modelchip.on{background:var(--navy);}
.modelapply{flex:1 1 0;min-width:0;font-family:'Charlie Kingdom';font-size:13px;padding:8px 10px;border:none;background:transparent;color:var(--navy);cursor:pointer;text-align:left;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.modelchip.on .modelapply{color:#fff;}
.modelicons2{display:flex;align-items:center;gap:0;flex:none;padding-right:4px;}
.modelicons2 button,.modelicons2 .modelinfo{border:none;background:transparent;cursor:pointer;font-size:14px;padding:6px 6px;color:var(--slate);line-height:1;}
.modelicons2 .modelinfo{cursor:help;}
.modelchip.on .modelicons2 button,.modelchip.on .modelicons2 .modelinfo{color:#cfe0ea;}
.modelicons2 button:hover{color:var(--pink);}
.preset{font-family:'Charlie Kingdom';font-size:13px;padding:7px 14px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy);cursor:pointer;box-shadow:3px 3px 0 var(--navy);}
.preset.on{background:var(--pink);color:#fff;}
.preset:active{box-shadow:1px 1px 0 var(--navy);transform:translate(2px,2px);}
.ind{display:grid;grid-template-columns:150px 1fr 46px;gap:10px 12px;align-items:center;}
.ind .name{display:flex;align-items:center;gap:8px;font-weight:700;}
.ind .indname{min-width:0;}
.ind .indinfo{margin-left:auto;color:var(--slate);font-size:12px;cursor:help;flex:0 0 auto;}
.ind .indinfo:hover{color:var(--pink);}
.ind input[type=range]{width:100%;accent-color:var(--pink);}
.ind .wv{font-family:'Charlie Kingdom';font-size:16px;text-align:right;}
.ind .off{opacity:.4;}
.eff{margin-top:10px;font-size:12.5px;color:var(--slate);}
.mainrow{display:flex;gap:9px;align-items:flex-start;}
.maincol{flex:1;min-width:0;}
.siderail{flex:0 0 340px;width:340px;position:sticky;top:calc(var(--hdr) + 10px);max-height:calc(100vh - var(--hdr) - 24px);overflow:auto;display:flex;flex-direction:column;gap:14px;}
.siderail .model{margin:0;}
.railhead{display:flex;justify-content:space-between;align-items:center;}
.railbtn{font-family:'Charlie Kingdom';font-size:14px;padding:3px 12px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy);cursor:pointer;box-shadow:2px 2px 0 var(--navy);}
.railexpand{display:none;flex:0 0 auto;position:sticky;top:calc(var(--hdr) + 10px);align-self:flex-start;padding:12px 7px;border:1.5px solid var(--navy);border-radius:6px;background:var(--paper);color:var(--navy);cursor:pointer;box-shadow:3px 3px 0 var(--navy);font-family:'Charlie Kingdom';font-size:14px;writing-mode:vertical-rl;text-orientation:mixed;letter-spacing:1px;}
.mainrow.railcollapsed .siderail{display:none;}
.mainrow.railcollapsed .railexpand{display:block;}
.kpihead{font-family:'Charlie Kingdom';font-size:15px;color:var(--navy);margin:2px 0 8px;}
.kpis{display:flex;flex-direction:column;gap:10px;margin:0;}
.kpi{padding:12px 14px;} .kpi .n{font-family:'Charlie Kingdom';font-size:29px;line-height:1;} .kpi .l{font-size:11px;color:var(--slate);font-weight:600;margin-top:5px;text-transform:uppercase;letter-spacing:.4px;}
.statcard{padding:8px 12px;}
.statline{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:5px 0;border-bottom:1px solid #Eee6cf;}
.bklinkbox{background:#FFF3D6;border:1px solid var(--pink);border-radius:6px;padding:7px 9px;margin-bottom:8px;font-size:11px;color:var(--navy);line-height:1.35;}
.statline:last-child{border-bottom:none;}
.statline .sl{font-size:11px;color:var(--slate);font-weight:600;text-transform:uppercase;letter-spacing:.3px;}
.statline .sv{font-family:'Charlie Kingdom';font-size:20px;line-height:1;color:var(--navy);white-space:nowrap;}
.tiermix{padding:8px 0;border-bottom:1px solid #Eee6cf;}
.tmbar{display:flex;height:14px;border:1.5px solid var(--navy);border-radius:4px;overflow:hidden;}
.tmbar span{display:block;height:100%;}
.tmleg{display:flex;justify-content:space-between;gap:4px;margin-top:5px;font-size:10.5px;color:var(--slate);}
.tmleg i{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:3px;vertical-align:middle;}
.nav{display:flex;gap:8px;margin:6px 0 14px;border-bottom:2px solid var(--navy);}
.navbtn{font-family:'Charlie Kingdom';font-size:17px;padding:9px 20px;border:1.5px solid var(--navy);border-bottom:none;border-radius:7px 7px 0 0;background:#fff;color:var(--navy);cursor:pointer;position:relative;top:2px;}
.navbtn.active{background:var(--navy);color:#fff;}
.page{display:none;}.page.active{display:block;}
.filters{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-end;padding:12px 14px;margin:6px 0 14px;}
.fg{display:flex;flex-direction:column;gap:4px;} .fg label{font-size:11px;font-weight:700;color:var(--slate);text-transform:uppercase;letter-spacing:.4px;}
input[type=text],input[type=number]{font-family:inherit;font-size:13px;padding:7px 8px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.ms{position:relative;} .ms>button{font-family:inherit;font-size:13px;padding:7px 10px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);cursor:pointer;min-width:150px;text-align:left;display:flex;justify-content:space-between;gap:8px;}
.ms .panel{display:none;position:absolute;z-index:3000;top:36px;left:0;background:#fff;border:1.5px solid var(--navy);border-radius:5px;box-shadow:4px 4px 0 var(--navy);padding:6px;max-height:250px;overflow:auto;min-width:190px;}
.ms.open .panel{display:block;} .ms label.opt{display:flex;gap:7px;align-items:center;padding:4px 6px;font-size:12.5px;cursor:pointer;white-space:nowrap;} .ms label.opt:hover{background:#FFF3D0;}
.chartsgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px;} .chartsgrid canvas{max-height:300px;}
.chartbox{padding:10px 12px;} .chartbox h3{font-size:14px;margin:2px 0 6px;}
table{width:100%;border-collapse:collapse;font-size:12.5px;}
thead th{position:sticky;top:0;z-index:3;background:var(--navy);color:#fff;font-size:11px;text-transform:uppercase;letter-spacing:.3px;padding:8px;text-align:left;cursor:pointer;white-space:nowrap;}
tbody td{padding:7px 8px;border-bottom:1px solid #Eee6cf;} tbody tr{cursor:pointer;} tbody tr:hover{background:#FFF3D0;}
.tablewrap{overflow:visible;} .right{text-align:right;}.center{text-align:center;}
/* Page tables (Index, Tours, Explore): the card clips its rounded corners. overflow:hidden would make the card
   the sticky container, so a header with top:var(--hdr) would sit --hdr px down inside the card over the rows.
   overflow:clip clips without that, letting the header pin under the site header as the page scrolls. */
.tblcard{overflow:hidden;}
@supports (overflow:clip){.tblcard{overflow:clip;}.tblcard thead th{top:var(--hdr);}}
.pager{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:10px 2px 2px;font-size:13px;color:var(--slate);}
.pager select{font-family:inherit;font-size:13px;padding:5px 7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.pager .pbtns{display:flex;gap:6px;margin-left:auto;align-items:center;}
.pager button{font-family:inherit;font-size:12.5px;padding:5px 11px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);cursor:pointer;font-weight:700;}
.pager button:disabled{opacity:.4;cursor:default;}
tbody tr.grouphdr{cursor:pointer;user-select:none;} tbody tr.grouphdr td{background:var(--navy);color:#fff;font-weight:800;font-size:12px;letter-spacing:.3px;padding:6px 8px;}
tbody tr.grouphdr:hover td{background:var(--navy);}
.bkgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-top:12px;}
.bkgrid .bkn{font-family:'Charlie Kingdom';font-size:24px;line-height:1;color:var(--navy);}
.bkgrid .bkl{font-size:10.5px;color:var(--slate);text-transform:uppercase;letter-spacing:.3px;margin-top:3px;}
@media(max-width:760px){.bkgrid{grid-template-columns:repeat(2,1fr);}}
.splitrow{display:grid;grid-template-columns:1fr auto minmax(64px,auto);gap:8px;align-items:center;margin:5px 0;font-size:12px;} .splitrow b{text-align:right;white-space:nowrap;} .splitrow input{font-family:inherit;font-size:12px;padding:4px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.fundrow{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;margin:9px 0;font-size:12.5px;} .fundrow>b{white-space:nowrap;text-align:right;} .fundlbl{font-weight:600;margin-bottom:3px;} .fundrow.total{border-top:1.5px solid var(--navy);padding-top:7px;margin-top:6px;}
.fundrow select,.fundrow input[type=number]{font-family:inherit;font-size:12px;padding:3px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.fundrow input[type=number]:disabled{opacity:.5;}
.srcrow{display:flex;gap:6px;align-items:center;margin:6px 0;}
.srcname{flex:1;min-width:0;font-family:inherit;font-size:12px;padding:4px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.srcrow select,.srcamt input{font-family:inherit;font-size:12px;padding:4px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.srcamt input{width:82px;} .srcrow>b{white-space:nowrap;font-size:12px;min-width:56px;text-align:right;}
.srcx{border:none;background:transparent;color:var(--slate);cursor:pointer;font-size:12px;padding:2px 4px;} .srcx:hover{color:var(--pink);}
.addsrc{font-family:inherit;font-size:12px;padding:5px 8px;border:1.5px dashed var(--navy);border-radius:5px;background:#fff;color:var(--navy);cursor:pointer;}
.tourrow{display:flex;gap:5px;align-items:center;margin:6px 0;}
.tourrow select{flex:1;min-width:0;font-family:inherit;font-size:12px;padding:5px 7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.iconbtn2{border:1.5px solid var(--navy);background:#fff;color:var(--navy);border-radius:5px;cursor:pointer;font-size:12px;padding:4px 7px;line-height:1;flex:none;}
.iconbtn2:hover{background:var(--navy);color:#fff;}
.tvlist{max-height:300px;overflow:auto;}
.tvitem{display:flex;align-items:center;gap:6px;padding:5px 0;border-bottom:1px solid #Eee6cf;font-size:12px;}
.tvname{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.tvconf{display:flex;align-items:center;gap:4px;font-size:10.5px;color:var(--slate);white-space:nowrap;}
.tvfee input{width:72px;font-family:inherit;font-size:12px;padding:3px 5px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.tvfilters{display:flex;gap:14px;flex-wrap:wrap;margin:2px 0 10px;font-size:11px;color:var(--slate);align-items:center;}
.tvfilters label{display:flex;align-items:center;gap:5px;}
.tvfilters select{font-family:inherit;font-size:11px;padding:3px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
.tvtablewrap{max-height:56vh;overflow:auto;border:1px solid #Eee6cf;border-radius:8px;}
.tvtable{width:100%;border-collapse:collapse;font-size:12px;}
.tvtable th{position:sticky;top:0;z-index:1;background:var(--navy);color:#fff;font-size:9.5px;text-transform:uppercase;letter-spacing:.3px;padding:6px 8px;text-align:left;}
.tvtable td{padding:5px 8px;border-bottom:1px solid #Eee6cf;vertical-align:middle;}
.tvtable td.center{text-align:center;}.tvtable td.right{text-align:right;font-variant-numeric:tabular-nums;}
.tvtable tbody tr:hover{background:#FFF3D6;}
.tvtable tr.tvgrp td{background:#0d4a5c;color:#fff;font-weight:800;font-size:10.5px;text-transform:uppercase;letter-spacing:.4px;position:sticky;left:0;}
.tvtable .tvfee input{width:78px;}
.chip{display:inline-block;padding:2px 9px;border-radius:20px;font-size:11px;font-weight:800;border:1px solid var(--navy);}
.tier-High{background:var(--pink);color:#fff;}.tier-Medium{background:var(--yellow);color:var(--navy);}.tier-Low{background:var(--teal);color:var(--navy);}
.pill-Yes{background:var(--em);color:var(--navy);padding:1px 8px;border-radius:12px;font-weight:800;font-size:11px;}.pill-No{color:#9AA0A6;font-weight:700;font-size:11px;}
.overlay{position:fixed;inset:0;background:rgba(7,59,76,.35);display:none;z-index:4000;} .drawer{position:fixed;top:0;right:0;height:100%;width:520px;max-width:94vw;background:var(--cream);border-left:3px solid var(--navy);box-shadow:-8px 0 24px rgba(7,59,76,.2);transform:translateX(100%);transition:transform .25s;z-index:4001;overflow:auto;}
.drawer.open{transform:none;}.overlay.open{display:block;}
.dhead{background:var(--navy);color:#fff;padding:18px 20px;} .dhead h2{margin:0;font-size:23px;color:#fff;}.dhead .loc{color:#9DB4D8;font-size:13px;margin-top:3px;}
.dbody{padding:18px 20px;}
.compbar{height:24px;border-radius:5px;border:1.5px solid var(--navy);background:#fff;overflow:hidden;} .compbar>span{display:block;height:100%;}
.comprow{margin:9px 0;} .comprow .top{display:flex;justify-content:space-between;font-size:12.5px;font-weight:700;margin-bottom:3px;}
.formula{background:#fff;border:1.5px solid var(--navy);border-radius:6px;padding:12px 14px;margin-top:12px;font-size:12.5px;} .formula .big{font-family:'Charlie Kingdom';font-size:22px;}
.calc{background:#fff;border:1.5px solid var(--navy);border-radius:6px;box-shadow:4px 4px 0 var(--navy);padding:14px 16px;margin-top:16px;} .calc h3{margin:0 0 8px;font-size:16px;}
.calc .row{display:flex;justify-content:space-between;align-items:center;margin:7px 0;font-size:13px;} .calc .presets{display:flex;gap:6px;margin:6px 0 10px;} .calc .presets button{font-family:inherit;font-size:12px;padding:5px 9px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;cursor:pointer;font-weight:700;} .calc .net{font-family:'Charlie Kingdom';font-size:26px;color:var(--pink);}
.x{float:right;cursor:pointer;font-size:22px;color:#fff;font-weight:700;line-height:1;}
.chead{display:flex;align-items:center;justify-content:space-between;cursor:pointer;user-select:none;}
.caret{display:inline-block;transition:transform .2s;color:var(--pink);font-weight:800;}
.card.collapsed .cbody{display:none;}
.card.collapsed .caret{transform:rotate(-90deg);}
.modelicons{display:flex;gap:6px;align-items:center;}
.iconbtn{border:1.5px solid var(--navy);background:var(--navy);color:#fff;border-radius:6px;cursor:pointer;font-size:14px;padding:0;width:32px;height:27px;display:inline-flex;align-items:center;justify-content:center;line-height:1;box-shadow:2px 2px 0 rgba(7,59,76,.45);}
.iconbtn svg{width:13px;height:13px;}
.iconbtn:hover{background:var(--pink);border-color:var(--pink);}
.tierviz{margin:2px 0 14px;}
.tvtrack{position:relative;height:58px;border:1.5px solid var(--navy);border-radius:6px;overflow:hidden;background:#fff;user-select:none;touch-action:none;}
.tvpoint{position:absolute;width:15px;height:15px;margin:-7.5px 0 0 -7.5px;border-radius:50%;background:#fff;border:2px solid var(--navy);box-shadow:0 0 3px rgba(0,0,0,.4);cursor:ns-resize;z-index:5;}
.tvzone{position:absolute;top:0;bottom:0;}
.tvticks{position:absolute;inset:0;pointer-events:none;z-index:1;background:repeating-linear-gradient(to right, transparent 0, transparent calc(10% - 1px), rgba(7,59,76,.28) calc(10% - 1px), rgba(7,59,76,.28) 10%);}
#tvramp{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:2;}
#tvrampfill{fill:rgba(7,59,76,.55);stroke:#073B4C;stroke-width:2;vector-effect:non-scaling-stroke;}
.tvfields{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px;} .tvfields input{width:100%;}
.tvhandle{position:absolute;top:-2px;bottom:-2px;width:12px;margin-left:-6px;background:var(--navy);border:2px solid #fff;border-radius:5px;cursor:ew-resize;z-index:3;box-shadow:0 0 0 1px var(--navy);}
.tvmark{position:absolute;top:-3px;bottom:-3px;width:5px;margin-left:-2.5px;background:#fff;border:1px solid var(--navy);border-radius:2px;box-shadow:0 0 3px rgba(0,0,0,.35);cursor:ew-resize;z-index:4;}
.tvaxis{display:flex;justify-content:space-between;font-size:10px;color:var(--slate);margin-top:4px;}
.tvkey{display:flex;gap:12px;flex-wrap:wrap;font-size:11px;color:var(--slate);margin-top:6px;}
.tvkey i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:middle;}
.subsec{border-top:1px solid #EAE1C4;padding:11px 0 3px;}
.subsec:first-child{border-top:none;padding-top:2px;}
.subhead{display:flex;align-items:center;justify-content:space-between;cursor:pointer;user-select:none;font-family:'Charlie Kingdom';font-size:14px;color:var(--navy);}
.subbody{margin-top:10px;}
.subsec.collapsed .subbody{display:none;}
.subsec.collapsed .caret{transform:rotate(-90deg);}
.model.maximized{position:fixed;top:4vh;left:50%;transform:translateX(-50%);width:min(720px,94vw);max-height:92vh;overflow:auto;z-index:5600;padding:20px 24px 22px;border-radius:10px;box-shadow:8px 8px 0 var(--navy);}
.model.maximized .top{border-bottom:2px solid var(--navy);padding-bottom:12px;}
.model.floating{position:fixed;top:calc(var(--hdr) + 12px);left:380px;width:320px;max-height:92vh;overflow:auto;z-index:3500;box-shadow:6px 6px 0 var(--navy);border-width:2px;resize:both;min-width:280px;min-height:150px;max-width:96vw;}
.model.floating .top{cursor:move;user-select:none;}
#reportView{display:none;position:fixed;inset:0;background:#e9edf0;z-index:7000;overflow:auto;padding:0 0 40px;}
#reportView.open{display:block;}
.rpt-toolbar{position:sticky;top:0;background:var(--navy);padding:12px 20px;display:flex;gap:10px;justify-content:flex-end;z-index:2;}
#reportBody{max-width:820px;margin:20px auto;background:#fff;box-shadow:0 6px 26px rgba(0,0,0,.25);}
.rpt{font-family:'Inter',sans-serif;color:#20303a;font-size:12.5px;line-height:1.5;}
.rpt-headbar{background:var(--navy);color:#fff;padding:22px 30px;}
.rpt-logo{height:38px;display:block;margin-bottom:12px;}
.rpt-title{font-family:'Charlie Kingdom';font-size:24px;}
.rpt-subt{color:#9DB4D8;font-size:12px;margin-top:3px;}
.rpt-body{padding:22px 30px;}
.rpt-hero{display:flex;gap:26px;flex-wrap:wrap;border:1.5px solid var(--navy);border-radius:8px;padding:16px 20px;margin-bottom:16px;}
.rpt-hero .h{font-family:'Charlie Kingdom';font-size:26px;color:var(--navy);line-height:1;}
.rpt-hero .h.pink{color:var(--pink);}
.rpt-hero .cpc{background:#E1F5EE;border:1.5px solid #0F6E56;border-radius:8px;padding:8px 14px;margin:-8px 0;}
.rpt-hero .cpc .h{color:#0F6E56;}
.rpt-hero .cpc .l{color:#0F6E56;font-weight:700;}
.rpt-hero .l{font-size:10px;text-transform:uppercase;letter-spacing:.4px;color:#4A5859;margin-top:4px;}
.rpt-legend{display:flex;gap:20px;justify-content:center;font-size:11px;color:#4A5859;margin:6px 0 2px;}
.rpt-legend i{display:inline-block;width:10px;height:10px;border-radius:50%;border:1px solid #fff;box-shadow:0 0 0 1px #073B4C;margin-right:6px;vertical-align:middle;}
.rpt h3{font-family:'Charlie Kingdom';font-size:16px;color:var(--navy);margin:18px 0 8px;border-bottom:1.5px solid var(--navy);padding-bottom:4px;}
.rpt table{width:100%;border-collapse:collapse;font-size:11.5px;margin:6px 0 12px;}
.rpt th{background:var(--navy);color:#fff;text-align:left;padding:5px 8px;font-size:10px;text-transform:uppercase;letter-spacing:.3px;}
.rpt td{padding:5px 8px;border-bottom:1px solid #e6e6e6;}
.rpt tr.grp td{background:#eef1f3;font-weight:800;color:var(--navy);}
.rpt .right{text-align:right;} .rpt .center{text-align:center;}
.rpt .settings{display:grid;grid-template-columns:1fr 1fr;gap:5px 22px;font-size:11.5px;margin:6px 0 12px;}
.rpt .settings b{color:var(--navy);}
.rpt-foot{color:#6b7a80;font-size:10px;margin-top:16px;border-top:1px solid #ddd;padding-top:10px;}
@media print{
 html,body{background:#fff!important;}
 body>*{display:none!important;}
 #reportView{display:block!important;position:static;background:#fff;padding:0;overflow:visible;}
 .no-print{display:none!important;}
 #reportBody{box-shadow:none;margin:0;max-width:none;}
 .rpt tr,.rpt-hero{page-break-inside:avoid;} .rpt h3{page-break-after:avoid;}
}
#modelbackdrop{position:fixed;inset:0;background:rgba(7,59,76,.42);display:none;z-index:5500;}
body.aboutmode .siderail,body.aboutmode .railexpand,body.aboutmode #kpis,body.aboutmode #filterCard{display:none!important;}
body.toursmode .siderail,body.toursmode .railexpand,body.toursmode #kpis{display:none!important;}
.aboutwrap{max-width:940px;margin:0 auto;padding:4px 2px 40px;}
.kicker{font-size:12px;letter-spacing:3px;text-transform:uppercase;color:var(--pink);font-weight:800;margin-bottom:8px;}
.ahero{font-family:'Charlie Kingdom';font-size:40px;line-height:1.03;color:var(--navy);text-transform:uppercase;margin:0 0 14px;}
.ahero .pink{color:var(--pink);}
.aboutwrap .lead{font-size:15px;color:var(--slate);line-height:1.6;margin:0 0 6px;max-width:760px;}
.objgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px;}
.objcard{border:1.5px solid var(--navy);border-radius:8px;box-shadow:5px 5px 0 var(--navy);padding:16px 18px;color:#fff;}
.objn{font-family:'Charlie Kingdom';font-size:14px;opacity:.85;}
.objt{font-family:'Charlie Kingdom';font-size:19px;margin:4px 0 8px;}
.objd{font-size:12.5px;line-height:1.5;}
.sources{color:var(--slate);font-size:11.5px;margin-top:22px;}
@media(max-width:760px){.objgrid{grid-template-columns:1fr;}.ahero{font-size:30px;}}
.acc{border:1.5px solid var(--navy);border-radius:8px;overflow:hidden;box-shadow:4px 4px 0 var(--navy);}
.accitem{border-top:1.5px solid var(--navy);}
.accitem:first-child{border-top:none;}
.acch{display:flex;justify-content:space-between;align-items:center;gap:10px;cursor:pointer;user-select:none;padding:14px 18px;font-family:'Charlie Kingdom';font-size:17px;color:var(--navy);background:#fff;}
.acch:hover{background:#FFF3D0;}
.accitem.open .acch{background:var(--navy);color:#fff;}
.acch .caret{transition:transform .2s;}
.accitem:not(.open) .acch .caret{transform:rotate(-90deg);}
.accitem.open .acch .caret{color:#fff;}
.accb{display:none;padding:14px 18px 18px;background:var(--paper);font-size:14px;line-height:1.65;color:#26363b;}
.accitem.open .accb{display:block;}
.accb p{margin:0 0 10px;} .accb ul{margin:6px 0 12px;padding-left:20px;} .accb li{margin:5px 0;} .accb b{color:var(--navy);}
.hidden{display:none;}
.about p{margin:0 0 8px;} .about b{color:var(--navy);}
.formula{font-family:'SF Mono','Consolas',monospace;font-size:12.5px;background:#fff;border:1.5px solid var(--navy);border-radius:8px;padding:12px 14px;margin:10px 0;line-height:1.9;color:var(--navy);overflow-x:auto;white-space:nowrap;}
.formula b{color:var(--pink);}
.cgrid{display:grid;grid-template-columns:1fr auto;gap:3px 14px;font-size:12.5px;} .cgrid .cl{color:var(--slate);} .cgrid .cv{font-weight:700;text-align:right;color:var(--navy);}
/* ============ UX REDESIGN LAYER ============ */
/* context chips */
.ctxbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;}
.ctxchip{display:inline-flex;align-items:center;gap:7px;border:1.5px solid var(--navy);background:#fff;border-radius:20px;padding:4px 12px;font-size:11.5px;font-weight:600;color:var(--navy);cursor:pointer;max-width:290px;white-space:nowrap;}
.ctxchip>span:not(.cdot):not(.cx){overflow:hidden;text-overflow:ellipsis;min-width:0;}
.ctxchip .cx{flex:0 0 auto;}
.ctxchip .cdot{width:8px;height:8px;border-radius:50%;background:var(--teal);flex:0 0 auto;}
.ctxchip.tourctx{border-color:var(--pink);color:var(--pink);}
.ctxchip.tourctx .cdot{background:var(--pink);}
.ctxchip .cx{margin-left:4px;font-weight:800;opacity:.85;padding:1px 6px;border-radius:12px;border:1.2px solid currentColor;line-height:1.15;font-size:10px;}
.ctxchip .cx:hover{opacity:1;background:var(--pink);color:#fff;border-color:var(--pink);}
/* workbench rail + dock */
.wbrail{flex:0 0 60px;width:60px;position:sticky;top:calc(var(--hdr) + 10px);display:flex;flex-direction:column;gap:10px;align-items:center;padding-top:4px;}
.wbbtn{width:58px;height:54px;border:1.5px solid var(--navy);border-radius:11px;background:var(--paper);color:var(--navy);cursor:pointer;font-size:19px;display:flex;align-items:center;justify-content:center;box-shadow:2px 2px 0 var(--navy);position:relative;}
.wbbtn.on{background:var(--navy);color:#fff;}
.wbbtn .wbdot{position:absolute;top:5px;right:5px;width:8px;height:8px;border-radius:50%;background:var(--pink);border:1.5px solid #fff;display:none;}
.wbbtn.flag .wbdot{display:block;}
.wblbl{font-size:9.5px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;margin-top:3px;display:block;}
.wbbtn{flex-direction:column;gap:1px;}
.dockwrap{flex:0 0 320px;width:320px;position:sticky;top:calc(var(--hdr) + 10px);max-height:calc(100vh - var(--hdr) - 24px);overflow:auto;display:none;}
.dockwrap.open{display:block;}
.dockwrap .model{margin:0;}
.dockwrap .card{display:none;}
.dockwrap .card.dockon{display:block;height:auto!important;}
.dockhead-note{font-size:10px;color:var(--slate);margin:4px 2px 8px;}
body.aboutmode .wbrail,body.toursmode .wbrail,body.aboutmode .dockwrap,body.toursmode .dockwrap{display:none!important;}
body.aboutmode #selTray,body.toursmode #selTray{display:none!important;}
/* unified toolbar */
.xbar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 12px;}
.xbar .viewswitch button{padding:7px 18px;}
.fchipbar{display:flex;gap:6px;flex-wrap:wrap;align-items:center;}
.fchip2{display:inline-flex;align-items:center;gap:6px;border:1.5px solid var(--teal);background:#fff;color:var(--navy);border-radius:16px;padding:3px 10px;font-size:11px;font-weight:600;cursor:pointer;}
.fchip2 b{font-weight:800;}
.fchip2:hover{border-color:var(--pink);}
.xspacer{margin-left:auto;}
.repmenuwrap{position:relative;}
.repmenu{position:absolute;right:0;top:calc(100% + 6px);background:#fff;border:1.5px solid var(--navy);border-radius:9px;box-shadow:4px 4px 0 var(--navy);min-width:250px;z-index:900;display:none;padding:6px;}
.repmenu.open{display:block;}
.repmenu button{display:block;width:100%;text-align:left;background:none;border:none;font-family:inherit;font-size:14px;color:var(--navy);padding:11px 12px;border-radius:6px;cursor:pointer;}
.repmenu button:hover{background:#FFF3D6;}
.repmenu button:disabled{color:#9aa5a1;cursor:default;background:none;}
.repmenu .menugrp{font-size:9px;font-weight:800;letter-spacing:.9px;text-transform:uppercase;color:var(--slate);padding:8px 12px 2px;border-top:1px solid #Eee6cf;margin-top:4px;}
.repmenu .rm-sub{display:block;font-size:10px;color:var(--slate);font-weight:400;margin-top:2px;}
/* filter drawer */
#filterCard{display:none;}
#filterCard.opendrawer{display:block;margin-bottom:18px;}
body.aboutmode #filterCard,body.toursmode #filterCard{display:none!important;}
/* KPI strip relocated */
.kpirow{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 10px;}
.xbar{margin-bottom:14px;}
.kpirow .tstat{border:1.5px solid var(--navy);border-radius:9px;padding:4px 14px;background:var(--paper);height:62px;display:flex;flex-direction:column;justify-content:center;box-sizing:border-box;}
/* selection tray */
#selTray{position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:1500;background:var(--navy);color:#fff;border-radius:12px;box-shadow:5px 5px 0 rgba(7,59,76,.35);padding:8px 14px;display:none;align-items:center;gap:10px;font-size:12px;max-width:96vw;flex-wrap:nowrap;white-space:nowrap;cursor:grab;touch-action:none;}
#selTray:active{cursor:grabbing;}
#selTray .trayname{font-family:'Charlie Kingdom';font-size:13px;letter-spacing:.3px;overflow:hidden;text-overflow:ellipsis;max-width:280px;flex:0 1 auto;}
#selTray .traymeta{opacity:.95;overflow:hidden;text-overflow:ellipsis;flex:0 1 auto;}
#selTray.on{display:flex;}
#selTray.tourctx{background:var(--pink);box-shadow:5px 5px 0 rgba(160,20,60,.3);}
#selTray b{font-family:'Charlie Kingdom';font-size:14px;letter-spacing:.3px;}
#selTray .traybtn{border:none;border-radius:8px;padding:7px 13px;font-family:inherit;font-size:12px;font-weight:800;cursor:pointer;background:#fff;color:var(--navy);}
#selTray .traybtn.pri{background:var(--gold,#FFD166);}
#selTray .trayclear{background:none;border:none;color:#fff;opacity:.75;font-size:11.5px;cursor:pointer;font-family:inherit;}
#selTray .trayclear:hover{opacity:1;}
/* toasts */
#toasts{position:fixed;left:16px;bottom:16px;z-index:4000;display:flex;flex-direction:column;gap:8px;}
.toast{background:var(--navy);color:#fff;border-radius:10px;padding:11px 16px;font-size:12.5px;box-shadow:4px 4px 0 rgba(7,59,76,.3);display:flex;align-items:center;gap:12px;animation:tin .18s ease-out;max-width:340px;}
.toast.err{background:#a4243b;}
.toast button{background:none;border:none;color:var(--gold,#FFD166);font-family:inherit;font-weight:800;font-size:12px;cursor:pointer;padding:0;}
@keyframes tin{from{transform:translateY(14px);opacity:0;}to{transform:none;opacity:1;}}
/* mobile bottom tabs */
/* ---- breakpoints ---- */
@media(max-width:1279px){ /* laptop: dock overlays */
 .dockwrap.open{position:fixed;left:70px;top:calc(var(--hdr) + 8px);bottom:12px;z-index:1600;max-height:none;box-shadow:8px 8px 0 rgba(7,59,76,.25);background:transparent;}
 .dockwrap.open .card{box-shadow:6px 6px 0 var(--navy);}
}
@media(max-width:1100px){.chartsgrid{grid-template-columns:1fr;}}
@media(max-width:1023px){ /* tablet: horizontal workbench strip */
 .mainrow{flex-direction:column;}
 .mainrow>.maincol{align-self:stretch;width:100%;} /* column layout: fill the screen width, do not grow to fit wide content */
 .tblcard .tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch;} /* wide tables scroll sideways inside their card */
 .tblcard thead th{top:0;} /* the scrolling wrapper is now the sticky container */
 .wbrail{position:static;width:auto;flex:none;flex-direction:row;justify-content:flex-start;padding:0 0 10px;}
 .wbbtn{width:auto;min-width:92px;height:40px;flex-direction:row;gap:7px;padding:0 12px;}
 .dockwrap.open{position:fixed;right:10px;left:auto;top:calc(var(--hdr) + 8px);bottom:10px;width:min(420px,92vw);overflow:auto;}
}
/* card list (mobile venue rows) — base rule BEFORE the media query so mobile can override */
#cardlist{display:none;}
.vcard{border:1.5px solid var(--navy);border-radius:10px;background:#fff;padding:9px 12px;margin-bottom:8px;display:flex;align-items:center;gap:9px;font-size:12.5px;}
.vcard .vc-name{flex:1;min-width:0;font-weight:700;color:var(--navy);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.vcard .vc-meta{font-size:11px;color:var(--slate);white-space:nowrap;}
@media(max-width:599px){ /* mobile */
 html,body{overflow-x:hidden;max-width:100vw;}
 /* iOS: inputs under 16px trigger zoom-on-focus that never resets — force 16px */
 input,select,textarea{font-size:16px!important;}
 .wrap{padding:0 10px;}
 .hero{font-size:21px;line-height:1.1;}
 .wrap>header{margin:8px 0 6px;}
 .ctxbar{width:100%;margin-left:0;order:3;flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none;}
 .ctxbar::-webkit-scrollbar{display:none;}
 .ctxchip{font-size:10.5px;padding:3px 9px;max-width:none;flex:0 0 auto;}
 /* workbench: horizontal strip above content */
 .wbrail{display:flex;flex-direction:row;position:static;width:auto;flex:none;gap:8px;padding:0 0 10px;overflow-x:auto;}
 .wbbtn{flex:1 1 0;min-width:0;height:38px;flex-direction:row;gap:6px;padding:0 8px;font-size:14px;box-shadow:2px 2px 0 var(--navy);}
 .wbbtn .wblbl{margin-top:0;font-size:9.5px;}
 /* panels: proper bottom sheet with sticky header, above everything */
 .dockwrap.open{position:fixed;left:0;right:0;bottom:0;top:auto;width:auto;max-height:82vh;overflow:auto;z-index:3200;background:var(--cream);border-top:2px solid var(--navy);border-radius:16px 16px 0 0;padding:0 12px 20px;box-shadow:0 -8px 24px rgba(7,59,76,.35);}
 .dockwrap .dockclosebar{display:flex!important;position:sticky;top:0;z-index:5;background:var(--cream);padding:10px 0 8px;margin:0 0 6px;justify-content:center;border-bottom:1px solid #Eee6cf;}
 .dockwrap .dockclosebar button{width:100%;max-width:340px;}
 .dockwrap .dockclosebar::before{content:'';position:absolute;top:4px;left:50%;transform:translateX(-50%);width:44px;height:0;}
 .dockwrap.open .card{box-shadow:none;border-radius:10px;border-width:0;}
 /* venue table -> cards; other tables (tours, users) scroll sideways instead of vanishing */
 #venueTableCard{display:none;}
 .tablewrap{overflow-x:auto;overflow-y:visible;-webkit-overflow-scrolling:touch;}
 thead th,.tourstable th,.tblcard thead th{top:0;}
 .siderail,.wbrail,.dockwrap{top:auto;}
 .tourstable{min-width:640px;}
 #cardlist{display:block;}
 .vcard{padding:8px 10px;font-size:12px;gap:7px;}
 .vcard .vc-name{font-size:12.5px;}
 /* KPI strip: one compact swipeable row instead of a wall of tiles */
 .kpirow{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;gap:7px;margin:0 -10px 8px;padding:2px 10px 6px;scrollbar-width:none;}
 .kpirow::-webkit-scrollbar{display:none;}
 .kpirow .tstat{flex:0 0 auto;height:52px;padding:4px 12px;}
 .kpirow .tstat .tsv{font-size:17px;}
 .kpirow .tstat .tsl{font-size:8.5px;white-space:nowrap;}
 .tmbar{width:88px!important;height:10px;}
 /* toolbar: single swipeable row */
 .xbar{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;gap:8px;margin:0 -10px 10px;padding:0 10px 4px;scrollbar-width:none;}
 .xbar::-webkit-scrollbar{display:none;}
 .xbar>*{flex:0 0 auto;}
 .xbar .viewswitch button{padding:6px 11px;font-size:12px;}
 .xbar .xspacer{display:none;}
 .fchipbar{flex-wrap:nowrap;}
 #groupByWrap{font-size:11.5px;}
 #groupByWrap select{font-size:16px!important;padding:3px 5px;}
 #selTray{bottom:12px;width:94vw;padding:8px 10px;gap:7px;font-size:11px;overflow-x:auto;}
 #selTray .traybtn{padding:6px 9px;font-size:11px;flex:0 0 auto;}
 #selTray .trayname{max-width:120px;}
 #filterCard.opendrawer{position:fixed;left:0;right:0;bottom:0;top:auto;z-index:3300;border-radius:16px 16px 0 0;max-height:78vh;overflow:auto;margin:0;box-shadow:0 -8px 24px rgba(7,59,76,.35);}
 .filters{grid-template-columns:1fr!important;}
 .pager{font-size:11.5px;flex-wrap:wrap;}
 .chartsgrid{grid-template-columns:1fr;}
 #map{height:58vh;}
 .aboutwrap{padding:0 4px;}
 .toursfilters{gap:9px;}
 .toursfilters label{width:100%;}
 .repmenu{position:fixed;left:10px;right:10px;top:auto;bottom:16px;min-width:0;}
 #toasts{left:10px;right:10px;bottom:72px;}
 .toast{max-width:none;}
 .authcard{max-width:94vw;padding:18px 16px;}
 .userstable{min-width:560px;}
}
.dockclosebar{display:none;justify-content:flex-end;margin-bottom:8px;}
.dockclosebar button{border:1.5px solid var(--navy);background:#fff;border-radius:8px;font-family:inherit;font-weight:800;font-size:12px;padding:6px 12px;color:var(--navy);}
body.tourmode #venueTableCard{border-color:var(--pink);}
body.tourmode #venueTableCard thead th{background:var(--pink);}
body.tourmode tr.ontourrow td{background:#FFF0F4;}
body.tourmode #mapAllWrap{display:none;}
/* dock/main splitter */
#dockSplit{flex:0 0 7px;width:7px;cursor:col-resize;border-radius:4px;background:transparent;align-self:stretch;display:none;transition:background .15s;}
#dockSplit:hover,#dockSplit.dragging{background:var(--teal);}
@media(min-width:1280px){.dockwrap.open+#dockSplit{display:block;}}
/* ---------- Skip link ---------- */
.skip { position: absolute; left: 16px; top: -80px; z-index: 100; background: var(--sl-yellow); color: var(--sl-ink); border: 2px solid var(--sl-ink); border-radius: 6px; padding: 12px 18px; font-weight: 700; text-decoration: none; }
.skip:focus { top: 16px; }

/* ---------- Header ---------- */
.site-header { position: sticky; top: 0; z-index: 50; background: var(--sl-ink); color: var(--sl-cream); }
.header-row { max-width: 1800px; margin: 0 auto; padding: 14px var(--gutter); display: flex; align-items: center; justify-content: space-between; gap: 16px; }
.brand { display: flex; align-items: center; padding: 6px 0; flex: none; }
.brand img { height: 46px; width: auto; display: block; }

.main-nav { display: flex; flex-wrap: wrap; gap: 4px 22px; font-size: 15px; font-weight: 500; }
/* Each top item can have its own underline colour (--line): it shows on the current section. Text stays cream. */
.main-nav > a, .nav-top { color: var(--sl-cream); text-decoration: none; padding: 12px 0; display: inline-flex; align-items: center; gap: 6px; border-bottom: 3px solid transparent; }
.main-nav > a:hover, .nav-top:hover { color: var(--sl-cream); }
.main-nav > a[aria-current], .nav-top[aria-current] { color: var(--sl-cream); font-weight: 700; border-bottom-color: var(--line, var(--sl-hot)); }

/* Drop-down: a full-width deep cream bar under the header, links centred, on hover or keyboard focus. */
.nav-group { position: static; display: flex; align-items: center; }
.nav-bar { position: absolute; left: 0; right: 0; top: calc(100% - 16px); padding-top: 16px; z-index: 60; visibility: hidden; opacity: 0; transition: opacity .18s ease, visibility 0s linear .4s; }
.nav-group:hover .nav-bar, .nav-group:focus-within .nav-bar, .nav-bar:hover { visibility: visible; opacity: 1; transition-delay: 0s, 0s; }
.nav-bar-inner { background: var(--sl-cream-deep); box-shadow: 0 8px 16px rgba(7, 59, 76, .12); }
.nav-bar-links { max-width: 1800px; margin: 0 auto; padding: 0 var(--gutter); display: flex; flex-wrap: wrap; justify-content: center; gap: 4px 28px; font-size: 15px; font-weight: 600; }
.nav-bar-links a { color: var(--sl-ink); text-decoration: none; padding: 14px 0; border-bottom: 3px solid transparent; }
.nav-bar-links a:hover, .nav-bar-links a:focus-visible, .nav-bar-links a[aria-current] { color: var(--sl-ink); border-bottom-color: var(--sl-ink); }

/* Right-hand actions: a text link (e.g. log in) and one pink button. */
.header-actions { display: flex; gap: 10px; align-items: center; flex: none; }
.login { color: var(--sl-cream); font-size: 14px; font-weight: 600; padding: 12px 8px; }
.login:hover { color: var(--sl-yellow); }
.header-cta { text-decoration: none; background: var(--sl-hot-deep); color: var(--sl-paper); border: 2px solid var(--sl-cream); padding: 11px 18px; border-radius: var(--sl-r-md); font-weight: 700; font-size: 15px; }
.header-cta:hover { color: var(--sl-paper); background: #c2244b; }

/* Burger and mobile menu (under 1024px). */
.burger { display: none; width: 48px; height: 48px; flex: none; align-items: center; justify-content: center; background: transparent; color: var(--sl-cream); border: 2px solid var(--sl-cream); border-radius: var(--sl-r-md); cursor: pointer; padding: 0; }
.burger .icon-close, .burger[aria-expanded="true"] .icon-open { display: none; }
.burger[aria-expanded="true"] .icon-close { display: block; }
.mobile-menu { border-top: 1px solid rgba(255, 248, 231, 0.2); max-height: calc(100vh - 76px); overflow-y: auto; }
.mobile-menu[hidden] { display: none; }
.mobile-inner { max-width: 1800px; margin: 0 auto; padding: 8px var(--gutter) 28px; display: flex; flex-direction: column; }
.m-top, .m-toggle { width: 100%; display: flex; align-items: center; justify-content: space-between; gap: 12px; background: transparent; color: var(--sl-cream); border: 0; border-bottom: 1px solid rgba(255, 248, 231, 0.15); cursor: pointer; padding: 15px 0; font: inherit; font-size: 20px; font-weight: 600; text-align: left; text-decoration: none; }
.m-top[aria-current] { color: var(--sl-hot); }
.m-group { border-bottom: 1px solid rgba(255, 248, 231, 0.15); }
.m-group .m-toggle { border-bottom: 0; }
.m-toggle svg { transition: transform .15s ease; }
.m-toggle[aria-expanded="true"] svg { transform: rotate(180deg); }
.m-sub { list-style: none; margin: 0 0 14px; padding: 0 0 0 16px; border-left: 3px solid var(--line, var(--sl-hot)); }
.m-sub[hidden] { display: none; }
.m-sub a { display: block; color: var(--sl-cream); text-decoration: none; font-size: 17px; font-weight: 500; padding: 11px 0; }
.m-sub a[aria-current] { color: var(--sl-yellow); }
.m-actions { display: flex; flex-direction: column; gap: 12px; margin-top: 24px; }
.m-actions a { text-decoration: none; text-align: center; padding: 15px 18px; border-radius: var(--sl-r-md); font-weight: 700; font-size: 17px; border: 2px solid var(--sl-cream); color: var(--sl-cream); }
.m-actions a.primary { background: var(--sl-hot-deep); color: var(--sl-paper); }
@media (max-width: 1023px) {
  .main-nav, .header-actions { display: none !important; }
  .burger { display: flex; }
  .nav-bar { display: none; }
}
@media (min-width: 1024px) { .mobile-menu { display: none !important; } }
@media (prefers-reduced-motion: reduce) { .nav-bar, .m-toggle svg { transition: none; } }

/* Optional: a section menu strip under the header (deep cream; chips on phones). */
.subnav { background: var(--sl-cream-deep); }
.subnav-inner { max-width: 1800px; margin: 0 auto; padding: 0 var(--gutter); display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 4px 28px; font-size: 15px; font-weight: 600; }
.subnav-inner a { color: var(--sl-ink); text-decoration: none; padding: 14px 0; border-bottom: 3px solid transparent; }
.subnav-inner a[aria-current] { border-bottom-color: var(--sl-ink); }
@media (max-width: 1023px) {
  .subnav-inner { flex-wrap: nowrap; justify-content: flex-start; overflow-x: auto; gap: 8px; padding: 12px var(--gutter); scrollbar-width: none; }
  .subnav-inner a { flex: none; white-space: nowrap; border: 2px solid var(--sl-ink); border-radius: 999px; padding: 8px 14px; font-size: 14px; background: var(--sl-paper); }
  .subnav-inner a[aria-current] { background: var(--sl-ink); color: var(--sl-cream); }
}

/* ---------- Footer ---------- */
.site-footer { background: var(--sl-ink); color: var(--sl-cream); }
.site-footer a { color: var(--sl-cream); }
.site-footer a:hover { color: var(--sl-yellow); }
.footer-inner { max-width: 1800px; margin: 0 auto; padding: 64px var(--gutter) 40px; display: flex; flex-direction: column; gap: 48px; }

/* Top row: logo with social icons under it on the left, the Acknowledgement of Country on the right. */
.footer-brand { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 24px 48px; padding-bottom: 24px; }
.footer-mark { display: flex; flex-direction: column; gap: 24px; }
.footer-brand img { height: 44px; width: auto; display: block; align-self: flex-start; flex: 0 0 auto; }
@media (min-width: 1024px) { .footer-brand img { height: 51px; } }
.footer-ack { flex: 0 1 560px; margin: 0; font-size: 15px; line-height: 1.6; white-space: pre-line; }
.footer-social { margin: 0; padding: 0; list-style: none; display: flex; gap: 12px; }
.footer-social a { display: flex; align-items: center; justify-content: center; width: 44px; height: 44px; border: 2px solid var(--sl-cream); border-radius: 50%; color: var(--sl-cream); }
.footer-social a:hover, .footer-social a:focus-visible { background: var(--sl-cream); color: var(--sl-ink); }

/* Middle row: a short site map in columns, each with a heading in the display font. */
.footer-map { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 180px), 1fr)); gap: 32px 24px; }
.footer-col { display: flex; flex-direction: column; gap: 10px; font-size: 15px; }
.footer-head { font-family: var(--sl-display); font-size: 20px; line-height: 1.1; margin-bottom: 4px; text-decoration: none; }
.footer-col a { text-decoration: none; }
.footer-col a:hover { text-decoration: underline; }

/* Bottom row: copyright on the left, then the small legal links, over a thin line. */
.footer-legal { padding-top: 20px; border-top: 1px solid rgba(255, 248, 231, 0.18); display: flex; flex-wrap: wrap; gap: 8px 24px; font-size: 14px; align-items: center; color: #fff; }
.footer-legal a { display: inline-block; padding: 6px 0; color: #fff; }
.footer-legal > span:first-child { margin-right: auto; }
/* Optional "Established by" with a small white logo, between the copyright and the legal links. */
.footer-est { display: inline-flex; align-items: center; gap: 14px; margin-right: auto; }
.footer-est img { height: 44px; width: auto; display: block; }
@media (max-width: 767px) {
  .footer-legal { gap: 10px 16px; }
  .footer-legal > span:first-child, .footer-est { flex-basis: 100%; margin-right: 0; }
  .footer-legal > a { flex: 0 0 calc(50% - 8px); }
  .footer-est img { height: 36px; }
}


/* ---- app additions ---- */
.skip:focus-visible,.ctxstrip :focus-visible{outline:3px solid var(--sl-hot-deep);outline-offset:3px;}
.site-header :focus-visible,.site-footer :focus-visible{outline:3px solid var(--sl-yellow);outline-offset:3px;}
.nav-bar :focus-visible{outline-color:var(--sl-hot-deep);}
.main-nav{--line:var(--sl-teal);}
.main-nav>a:hover,.main-nav>a.active{color:var(--sl-cream);}
.main-nav>a.active{font-weight:700;border-bottom-color:var(--sl-teal);}
.header-actions .repmenuwrap{display:flex;}
.header-actions .repmenu{top:calc(100% + 10px);}
.header-cta{cursor:pointer;font-family:inherit;display:inline-flex;align-items:center;gap:8px;line-height:1.2;}
.header-cta svg{flex:none;}
.m-top{cursor:pointer;}
.m-top.active{color:var(--sl-hot);}
.m-sub button{display:block;width:100%;text-align:left;background:none;border:0;color:var(--sl-cream);font:inherit;font-size:17px;font-weight:500;padding:11px 0;cursor:pointer;}
.m-sub .m-grp{font-size:11px;font-weight:800;letter-spacing:.9px;text-transform:uppercase;color:var(--sl-yellow);padding:12px 0 2px;}
.m-actions a,.m-actions button{font:inherit;font-weight:700;font-size:17px;}
.m-actions button{cursor:pointer;text-align:center;padding:15px 18px;border-radius:var(--sl-r-md);border:2px solid var(--sl-cream);color:var(--sl-cream);background:transparent;}
/* context strip (model and tour chips) under the header, same deep cream as the website's section strip */
.ctxstrip{background:var(--sl-cream-deep);}
.ctxstrip-inner{max-width:1800px;margin:0 auto;padding:8px var(--gutter);display:flex;align-items:center;gap:10px;}
.ctxstrip-lbl{font-size:11px;font-weight:700;letter-spacing:.6px;text-transform:uppercase;color:var(--slate);flex:none;}
@media(max-width:599px){.ctxstrip-lbl{display:none;}.ctxstrip-inner{padding:8px var(--gutter);}}
body.aboutmode .ctxstrip{display:none;}
.site-footer{margin-top:34px;}
.footer-social a{color:var(--sl-cream);}

/* skeleton loading */
@keyframes skshim{0%{background-position:-420px 0}100%{background-position:420px 0}}
.sk{background:linear-gradient(90deg,#EDE6D2 0px,#F7F1E0 70px,#EDE6D2 140px);background-size:420px 100%;animation:skshim 1.25s linear infinite;border-radius:6px;display:block;}
#skelWrap{padding:0;}
.skkpis{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 10px;}
.skkpi{height:62px;border:1.5px solid #E3DAC2;border-radius:9px;background:var(--paper);padding:10px 14px;min-width:104px;}
.skbar{display:flex;gap:10px;align-items:center;margin:0 0 14px;flex-wrap:wrap;}
.skrow{display:flex;align-items:center;gap:12px;padding:9px 12px;border-bottom:1px solid #Eee6cf;}
#loadbar{position:fixed;top:0;left:0;height:3px;background:var(--pink);width:0;z-index:6000;transition:width .45s ease;box-shadow:0 0 8px rgba(239,71,111,.6);}
.skmapnote{display:flex;align-items:center;gap:9px;font-size:12px;color:var(--slate);padding:10px 12px;border:1.5px dashed #E3DAC2;border-radius:9px;background:var(--paper);margin-bottom:10px;}
.skspin{width:13px;height:13px;border:2px solid #E3DAC2;border-top-color:var(--pink);border-radius:50%;animation:skspinr .8s linear infinite;flex:0 0 auto;}
@keyframes skspinr{to{transform:rotate(360deg)}}
.loaderr{max-width:560px;border:2px solid var(--pink);border-radius:12px;background:#fff;padding:20px 22px;box-shadow:5px 5px 0 var(--navy);}
/* editor action buttons: one row, one size */
.efbtn{padding:0 14px!important;height:32px;font-size:12px!important;white-space:nowrap;display:inline-flex;align-items:center;flex:0 0 auto;}
/* change log */
.clogtable{width:100%;border-collapse:collapse;font-size:11.5px;}
.clogtable th{position:sticky;top:0;z-index:2;background:var(--navy);color:#fff;font-size:9.5px;text-transform:uppercase;letter-spacing:.3px;padding:6px 8px;text-align:left;}
.clogtable td{padding:5px 8px;border-bottom:1px solid #Eee6cf;vertical-align:middle;}
.clogtable tr.clogr{cursor:pointer;}
.clogtable tr.clogr:hover{background:#FFF3D6;}

.clrow{border:1px solid #Eee6cf;border-radius:8px;padding:7px 10px;background:#fff;}
.clhead{display:flex;gap:8px;align-items:center;font-size:12px;flex-wrap:wrap;}
.clwhen{color:var(--slate);font-size:11px;white-space:nowrap;}
.clwho{color:var(--navy);font-size:11px;font-weight:600;}
.clact{font-size:9.5px;font-weight:800;text-transform:uppercase;letter-spacing:.4px;padding:1px 7px;border-radius:10px;border:1px solid;}
.clact.ins{color:#0F6E56;border-color:#0F6E56;background:#E1F5EE;}
.clact.upd{color:#185FA5;border-color:#185FA5;background:#E6F1FB;}
.clact.del{color:var(--pink);border-color:var(--pink);background:#FBEAF0;}
.cllbl{color:var(--navy);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:220px;}
.cldiffs{margin-top:5px;display:flex;flex-direction:column;gap:2px;}
.cldiff{display:flex;gap:8px;font-size:11px;align-items:baseline;flex-wrap:wrap;padding-left:8px;}
.cldiff .clf{font-weight:700;color:var(--navy);min-width:110px;}
.cldiff .clfrom{color:var(--pink);text-decoration:line-through;text-decoration-thickness:1px;}
.cldiff .clto{color:#0F6E56;font-weight:600;}
/* location audit */
.audrow{display:flex;gap:9px;align-items:center;border:1px solid #Eee6cf;border-radius:7px;padding:5px 9px;font-size:12px;background:#fff;}
.aud-name{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600;color:var(--navy);}
.audb{font-size:10px;font-weight:800;padding:1px 8px;border-radius:12px;border:1px solid var(--slate);color:var(--slate);flex:0 0 auto;}
.audb.ok{border-color:#0F6E56;color:#0F6E56;}
.audb.mv{border-color:#BA7517;color:#BA7517;background:#FAEEDA;}
.audb.nf{border-color:var(--pink);color:var(--pink);}
.audb.na{opacity:.55;}
/* area checker */
.ampin-dot{width:20px;height:20px;border-radius:50%;background:#073B4C;border:3px solid #fff;box-shadow:0 0 0 2px #073B4C,2px 3px 6px rgba(7,59,76,.4);cursor:grab;}
.ampin-dot:active{cursor:grabbing;}
#amGeo button{font-family:'Charlie Kingdom';font-size:12px;padding:4px 12px;border:1.5px solid var(--navy);background:#fff;color:var(--navy);cursor:pointer;}
#amGeo button:first-child{border-radius:7px 0 0 7px;}#amGeo button:last-child{border-radius:0 7px 7px 0;margin-left:-1.5px;}
#amGeo button.on{background:var(--navy);color:#fff;}
/* model star */
.modelstar{background:none;border:none;cursor:pointer;font-size:14px;line-height:1;color:#B9B2A0;padding:0 2px 0 0;flex:0 0 auto;}
.modelstar.on{color:#F0A202;}
.modelstar:hover{color:#F0A202;}
.modelchip.on .modelstar{color:rgba(255,255,255,.55);}
.modelchip.on .modelstar.on{color:#FFD166;}
/* archived tours */
.archbadge{display:inline-block;margin-left:6px;padding:1px 8px;border-radius:20px;border:1.2px solid var(--slate);color:var(--slate);background:#F1EDE0;font-size:9.5px;font-weight:800;letter-spacing:.4px;text-transform:uppercase;vertical-align:middle;}
.tourstable tr.archrow td{opacity:.62;}
/* users admin */
.userstable{width:100%;border-collapse:collapse;font-size:12.5px;}
.userstable th{background:var(--navy);color:#fff;font-size:10px;text-transform:uppercase;letter-spacing:.3px;padding:7px 9px;text-align:left;position:sticky;top:0;}
.userstable td{padding:6px 9px;border-bottom:1px solid #Eee6cf;vertical-align:middle;}
.userstable td.center{text-align:center;}
.userstable select{font-family:inherit;font-size:12px;padding:4px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}

.userrow{display:flex;align-items:center;gap:8px;border:1.5px solid var(--navy);border-radius:8px;padding:7px 10px;background:#fff;}
.userrow .ur-main{flex:1;min-width:0;display:flex;flex-direction:column;}
.userrow .ur-main b{font-size:13px;color:var(--navy);}
.userrow select{font-family:inherit;font-size:12px;padding:4px 6px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy);}
#gateView input{background:#fff;color:var(--navy);}
/* panel sections (Model builder / Saved models / Scenario / Income sources) */
.psec{border:1.5px solid var(--navy);border-radius:9px;margin:0 0 10px;overflow:hidden;background:#fff;}
.psechead{display:flex;align-items:center;gap:8px;background:var(--navy);color:#fff;font-family:'Charlie Kingdom';font-size:13px;padding:7px 11px;cursor:pointer;letter-spacing:.3px;user-select:none;}
.psechead .caret{margin-left:auto;transition:transform .2s;font-size:11px;}
.psec.collapsed .psecbody{display:none;}
.psec.collapsed .psechead .caret{transform:rotate(-90deg);}
.psecbody{padding:10px 11px;}
.psecbody .subsec{margin-bottom:6px;}
/* tour steps */
.tsteps{list-style:none;margin:10px 0 4px;padding:0;font-size:12px;}
.tsteps li{display:flex;gap:9px;align-items:center;padding:7px 6px;border-bottom:1px solid #Eee6cf;cursor:pointer;border-radius:6px;}
.tsteps li:hover{background:#FFF3D6;}
.tsteps .stn{width:20px;height:20px;border-radius:50%;border:1.5px solid var(--navy);display:inline-flex;align-items:center;justify-content:center;font-size:10.5px;font-weight:800;color:var(--navy);flex:0 0 auto;background:#fff;}
.tsteps li.done .stn{background:var(--teal);border-color:var(--teal);color:#fff;}
.tsteps li.cur{background:var(--cream);}
.tsteps li.cur .stn{background:var(--pink);border-color:var(--pink);color:#fff;}
.tsteps .stsub{margin-left:auto;font-size:10.5px;color:var(--slate);}
/* ---------- Explore: community map explorer ---------- */
#cmap{height:640px;width:100%;background:#dfeaf0;}
.catwrap{max-height:290px;overflow:auto;border:1.5px solid var(--navy);border-radius:7px;background:#fff;}
.catgrp{border-bottom:1px solid #EAE1C4;}
.catgrp:last-child{border-bottom:none;}
.catgh{display:flex;align-items:center;gap:6px;padding:6px 9px;cursor:pointer;user-select:none;font-family:'Charlie Kingdom';font-size:12.5px;color:var(--navy);background:#FFF8E7;}
.catgh:hover{background:#FFF0CE;}
.catgh .cc{margin-left:auto;font-size:10px;transition:transform .18s;}
.catgrp.collapsed .catgh .cc{transform:rotate(-90deg);}
.catgrp.collapsed .catgb{display:none;}
.catgb{padding:3px 0 5px;}
.catopt{display:block;padding:4px 10px 4px 20px;font-size:12px;color:var(--slate);cursor:pointer;border-left:3px solid transparent;}
.catopt:hover{background:#FFF3D0;}
.catopt.on{background:var(--pink);color:#fff;border-left-color:var(--navy);font-weight:700;}
.catnote{padding:5px 10px 6px 20px;font-size:10.5px;color:var(--slate);}
.segsm{display:inline-flex;border:1.5px solid var(--navy);border-radius:6px;overflow:hidden;}
.segsm button{font-family:inherit;font-size:11.5px;font-weight:700;background:#fff;color:var(--navy);border:none;border-right:1.5px solid var(--navy);padding:4px 9px;cursor:pointer;}
.segsm button:last-child{border-right:none;}
.segsm button.on{background:var(--navy);color:#fff;}
.segsm button:hover:not(.on){background:#FFF3D6;}
.mbrow{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;}
.mbrow>label{font-size:11px;color:var(--slate);font-weight:700;text-transform:uppercase;letter-spacing:.4px;}
.commcard{font-size:12.5px;line-height:1.5;min-width:210px;}
.commcard h4{font-family:'Charlie Kingdom';font-size:15px;margin:0 0 2px;color:var(--navy);}
.commcard .cmeta{font-size:11px;color:var(--slate);margin-bottom:6px;}
.commcard table{border-collapse:collapse;width:100%;margin:4px 0 2px;}
.commcard td{padding:2px 0;font-size:12px;}
.commcard td:last-child{text-align:right;font-weight:700;color:var(--navy);}
.commcard .hilite td:last-child{color:var(--pink);}
.leaflet-popup-content{margin:10px 12px;}
.tbadge{display:inline-block;padding:1px 8px;border-radius:12px;font-weight:800;font-size:11px;color:#073B4C;}
</style></head><body>
<div id="loadbar"></div>
<a href="#content" class="skip">Skip to content</a>
<header class="site-header" id="siteHeader">
 <div class="header-row">
  <a href="#/venues" class="brand" onclick="event.preventDefault();showPage('venues')" aria-label="National Children's Theatre Initiative, Children's Theatre Access Index home"><img class="brandlogo" src="data:image/svg+xml;base64,__LOGOSVG__" alt="" width="166" height="39"></a>
  <nav class="main-nav" aria-label="Main">
   <a href="#/venues" id="nav-venues" data-nav="venues" class="active" aria-current="page" onclick="event.preventDefault();showPage('venues')">Index</a>
   <a href="#/xmap" id="nav-explore" data-nav="explore" onclick="event.preventDefault();showPage('xmap')">Explore</a>
   <a href="#/tours" id="nav-tours" data-nav="tours" onclick="event.preventDefault();showPage('tours')">Tours</a>
   <a href="#/about" id="nav-about" data-nav="about" onclick="event.preventDefault();showPage('about')">About</a>
  </nav>
  <div class="header-actions">
   <a class="login" href="https://portal.childrenstheatre.com.au" target="_blank" rel="noopener">Partner Hub</a>
   <div id="authbox"></div>
  </div>
  <button type="button" class="burger" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu" data-burger>
   <svg class="icon-open" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6 H20 M4 12 H20 M4 18 H20" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" fill="none"/></svg>
   <svg class="icon-close" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5 L19 19 M19 5 L5 19" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" fill="none"/></svg>
  </button>
 </div>
 <nav id="mobile-menu" class="mobile-menu" aria-label="Mobile" hidden>
  <div class="mobile-inner">
   <a href="#/venues" class="m-top active" id="m-venues" data-nav="venues" aria-current="page" onclick="event.preventDefault();showPage('venues')">Index</a>
   <a href="#/xmap" class="m-top" id="m-explore" data-nav="explore" onclick="event.preventDefault();showPage('xmap')">Explore</a>
   <a href="#/tours" class="m-top" id="m-tours" data-nav="tours" onclick="event.preventDefault();showPage('tours')">Tours</a>
   <a href="#/about" class="m-top" id="m-about" data-nav="about" onclick="event.preventDefault();showPage('about')">About</a>
   <div class="m-group" id="m-account" hidden>
    <button type="button" class="m-toggle" aria-expanded="false" aria-controls="m-sub-account"><span>Account</span><svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 7 L10 13 L16 7" stroke="currentColor" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg></button>
    <div id="m-sub-account" class="m-sub" hidden></div>
   </div>
   <div class="m-actions"><a href="https://portal.childrenstheatre.com.au" target="_blank" rel="noopener" class="primary">Partner Hub</a></div>
  </div>
 </nav>
</header>
<div class="ctxstrip"><div class="ctxstrip-inner"><span class="ctxstrip-lbl">Working on</span>
 <div class="ctxbar"><span class="ctxchip" id="ctxModel" onclick="openDock('model',true)" title="The scoring model currently applied — click to open"><span class="cdot"></span><span id="ctxModelTxt">Model</span></span><span class="ctxchip" id="ctxTour" onclick="showPage('tours')" title="The active tour — click to open"><span class="cdot"></span><span id="ctxTourTxt">No active tour</span><span class="cx" id="ctxTourX" style="display:none" title="Exit tour mode — deactivate this tour and restore your previous model" onclick="event.stopPropagation();exitTour()">✕</span></span></div>
</div></div>
<div class="wrap" id="content">
<header><div><h1 class="hero">Children's Theatre Access <span class="pink">Index</span></h1></div></header>

<div class="mainrow" id="mainrow">
<aside class="wbrail" id="siderail">
 <button class="wbbtn" id="wb-model" onclick="openDock('model')" title="Model"><span>⚙</span><span class="wblbl">Model</span><span class="wbdot"></span></button>
 <button class="wbbtn" id="wb-basket" onclick="openDock('basket')" title="Subsidy"><span>⛁</span><span class="wblbl">Subsidy</span><span class="wbdot"></span></button>
 <button class="wbbtn" id="wb-mapb" style="display:none" onclick="openDock('mapb')" title="Map builder"><span>🗺</span><span class="wblbl">Map</span><span class="wbdot"></span></button>
</aside>
<div class="dockwrap" id="dockwrap">
<div class="dockclosebar"><button onclick="closeDock()">✕ Close workbench</button></div>
<div class="card model" id="modelcard">
 <div class="top" onpointerdown="modelDragStart(event)"><h3 style="user-select:none;margin:0">Model</h3>
   <div class="modelicons">
     <button class="iconbtn" id="modelFloatBtn" title="Pop out as a movable window" onclick="event.stopPropagation();toggleModelFloat()">⛶</button>
     <button class="iconbtn" title="Close" onclick="event.stopPropagation();closePanel('model')">✕</button>
   </div>
 </div>
 <div class="cbody">
  <div class="psec collapsed" id="ps-saved">
   <div class="psechead" onclick="togglePsec(this)">Saved models <span class="caret">▾</span></div>
   <div class="psecbody"><div class="presets-bar" id="savedmodels"></div></div>
  </div>
  <div class="psec" id="ps-builder">
   <div class="psechead" onclick="togglePsec(this)">Model builder <span class="caret">▾</span></div>
   <div class="psecbody">
   <div class="subsec collapsed" id="sec-ind"><div class="subhead" onclick="toggleSub(this)">Indicators <span class="caret">▾</span></div>
     <div class="subbody"><div class="ind" id="ind"></div></div></div>
   <div class="subsec collapsed" id="sec-geo"><div class="subhead" onclick="toggleSub(this)">Geography <span class="caret">▾</span></div>
     <div class="subbody"><span class="geo" id="geo"><button data-g="sa2" class="on" onclick="setGeo('sa2')">SA2</button><button data-g="sa3" onclick="setGeo('sa3')">SA3</button><button data-g="catch" onclick="setGeo('catch')" title="Score each venue as the child-weighted average of the communities in its curated catchment (Maintain area). Venues without a catchment fall back to their own SA2.">Catchment</button></span>
       <div class="muted" id="geoNote" style="margin-top:7px;font-size:11px;display:none">Catchment: venues with a locked-in catchment are scored as the child-weighted average of their member communities; all others use their own SA2.</div></div></div>
   <div class="subsec" id="sec-scoring"><div class="subhead" onclick="toggleSub(this)">Scoring method <span class="caret">▾</span></div>
     <div class="subbody">
       <span class="geo" id="scoringBtns"><button data-sc="anchored" class="on" onclick="setScoring('anchored')" title="The current method: each indicator keeps its own conversion rule, with 5 anchored to the national average (EM 25.2% = 5.0, decile flipped, remoteness in fixed steps).">Anchored</button><button data-sc="percentile" onclick="setScoring('percentile')" title="UWA review R2: one common rule for every indicator — the sub-score is the share of communities with less need, so 8.0 means roughly the 80th percentile. Disadvantage uses the raw IRSD score.">Percentile</button></span>
       <div class="muted" id="scoringNote" style="margin-top:7px;font-size:11px"></div>
     </div></div>
   <div class="subsec" id="sec-tier"><div class="subhead" onclick="toggleSub(this)">Tier <span class="caret">▾</span></div>
     <div class="subbody">
       <div class="tierviz">
         <div class="tvtrack" id="tvtrack">
           <div class="tvzone" id="tvz_low" style="background:#5BC0BE"></div>
           <div class="tvzone" id="tvz_med" style="background:#FFD166"></div>
           <div class="tvzone" id="tvz_high" style="background:#EF476F"></div>
           <div class="tvticks"></div>
           <svg id="tvramp" viewBox="0 0 100 100" preserveAspectRatio="none"><polygon id="tvrampfill" points=""></polygon></svg>
           <div class="tvhandle" id="tvh_med" title="Drag: where Medium tier starts" onpointerdown="tvDrag('med',event)"></div>
           <div class="tvhandle" id="tvh_high" title="Drag: where High tier starts" onpointerdown="tvDrag('high',event)"></div>
           <div class="tvmark" id="tvh_full" title="Drag left/right: where 100% subsidy is reached" onpointerdown="tvDrag('full',event)"></div>
           <div class="tvpoint" id="tvp_floor" title="Drag up/down: subsidy floor %" onpointerdown="tvDragY('floor',event)"></div>
           <div class="tvpoint" id="tvp_full" title="Drag up/down: full subsidy %" onpointerdown="tvDragY('ceil',event)"></div>
         </div>
         <div class="tvaxis"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span>6</span><span>7</span><span>8</span><span>9</span><span>10</span></div>
         <div class="tvkey"><span><i style="background:#5BC0BE"></i>Low</span><span><i style="background:#FFD166"></i>Medium</span><span><i style="background:#EF476F"></i>High</span><span><i style="background:rgba(7,59,76,.3)"></i>subsidy ramp</span></div>
         
       </div>
       <div class="tvfields">
         <div class="fg"><label>High</label><input type="number" id="tHigh" value="6.3" step="0.1" min="0" max="10" oninput="setThr()"></div>
         <div class="fg"><label>Medium</label><input type="number" id="tMed" value="3.8" step="0.1" min="0" max="10" oninput="setThr()"></div>
       </div>
     </div></div>
   <div class="subsec" id="sec-sub"><div class="subhead" onclick="toggleSub(this)">Subsidy <span class="caret">▾</span></div>
     <div class="subbody">
       <div class="tvfields">
         <div class="fg"><label>Subsidy floor %</label><input type="number" id="sFloor" value="50" step="5" min="0" max="100" oninput="setSub()"></div>
         <div class="fg"><label>Full subsidy %</label><input type="number" id="sCeil" value="100" step="5" min="0" max="100" oninput="setSub()"></div>
         <div class="fg"><label>Full subsidy at</label><input type="number" id="sFull" value="8.0" step="0.1" min="0" max="10" oninput="setSub()"></div>
       </div>
     </div></div>
   <div style="display:flex;gap:8px;margin-top:6px;align-items:center">
     <button class="iconbtn" style="width:auto;padding:0 14px;height:32px;gap:7px;font-size:13px;font-family:'Charlie Kingdom'" title="Save the current settings as a model" onclick="saveCurrentModel()">💾 Save</button>
     <button class="iconbtn" id="mbDelBtn" style="width:38px;height:32px;font-size:15px" title="Delete the saved model in use" onclick="deleteCurrentModel()">🗑</button>
   </div>
   <div id="tourFreezeBox"></div>
   
   </div>
  </div>
 </div>
</div>
<div class="card model" id="basketCard">
 <div class="top" onpointerdown="basketDragStart(event)"><h3 style="user-select:none;margin:0">Subsidy</h3>
   <div class="modelicons"><button class="iconbtn" id="basketFloatBtn" title="Pop out as a movable window" onclick="event.stopPropagation();toggleBasketFloat()">⛶</button><button class="iconbtn" title="Close" onclick="event.stopPropagation();closePanel('basket')">✕</button></div>
 </div>
 <div class="cbody" style="margin-top:8px">
  <div class="psec" id="ps-scenario">
   <div class="psechead" onclick="togglePsec(this)"><span id="bkSecTitle">Scenario builder</span> <span class="caret">▾</span></div>
   <div class="psecbody">
   <div id="bkFeeRow" style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:12px;margin-bottom:6px">
     <span class="muted">Fee $</span><input type="number" id="bkFee" value="12500" step="500" style="width:78px" oninput="setBasketFee(this.value)">
     <button class="preset" style="font-size:10px;padding:3px 6px" onclick="setBasketFee(12500)">12.5k</button>
     <button class="preset" style="font-size:10px;padding:3px 6px" onclick="setBasketFee(14000)">14k</button>
     <button class="preset" style="font-size:10px;padding:3px 6px" onclick="setBasketFee(16000)">16k</button>
   </div>
   <div id="bkLink"></div>
   <div class="statline"><span class="sl" id="bkNL">Venues selected</span><span class="sv" id="bkN">0</span></div>
   <div class="statline"><span class="sl" id="bkEligL">Subsidy-eligible</span><span class="sv" id="bkElig">0</span></div>
   <div class="statline"><span class="sl">Children 0–14</span><span class="sv" style="color:#118AB2" id="bkChild">0</span></div>
   <div class="statline"><span class="sl">Gross fees</span><span class="sv" id="bkGross">$0</span></div>
   <div class="statline"><span class="sl">Subsidy required</span><span class="sv" style="color:var(--pink)" id="bkSub">$0</span></div>
   <div class="statline"><span class="sl">Venues pay</span><span class="sv" id="bkPay">$0</span></div>
   <button class="btn sec" style="padding:4px 10px;font-size:11px;margin-top:8px" id="bkClearBtn" onclick="clearSel()">Clear selection</button>
   </div>
  </div>
  <div class="psec collapsed" id="ps-sources">
   <div class="psechead" onclick="togglePsec(this)">Income sources <span class="caret">▾</span></div>
   <div class="psecbody"><div id="splitPanel"><div id="sourcesBox"></div></div></div>
  </div>
 </div>
</div>
<div class="card model" id="mapbCard">
 <div class="top" onpointerdown="mapbDragStart(event)"><h3 style="user-select:none;margin:0">Map builder</h3>
   <div class="modelicons"><button class="iconbtn" id="mapbFloatBtn" title="Pop out as a movable window" onclick="event.stopPropagation();toggleMapbFloat()">⛶</button><button class="iconbtn" title="Close" onclick="event.stopPropagation();closePanel('mapb')">✕</button></div>
 </div>
 <div class="cbody" style="margin-top:8px">
  <div class="psec" id="ps-cgeo">
   <div class="psechead" onclick="togglePsec(this)">Geography <span class="caret">▾</span></div>
   <div class="psecbody">
     <span class="geo" id="cgeoBtns"><button data-cg="sa2" class="on" onclick="setCGeo('sa2')">SA2</button><button data-cg="sa3" onclick="setCGeo('sa3')">SA3</button><button data-cg="state" onclick="setCGeo('state')">State</button></span>
     <div class="muted" id="cgeoNote" style="margin-top:7px;font-size:11px"></div>
   </div>
  </div>
  <div class="psec" id="ps-colour">
   <div class="psechead" onclick="togglePsec(this)">Colour by <span class="caret">▾</span></div>
   <div class="psecbody">
     <div class="mbrow" id="aedcModeRow" style="display:none"><label>AEDC measure</label><span class="segsm"><button data-am="v" onclick="setAedcMode('v')">Vulnerable</button><button data-am="r" class="on" onclick="setAedcMode('r')">Vulnerable or at risk</button></span></div>
     <div class="catwrap" id="catalogue"></div>
     <div class="muted" id="layerNote" style="margin-top:7px;font-size:11px"></div>
   </div>
  </div>
  <div class="psec collapsed" id="ps-class">
   <div class="psechead" onclick="togglePsec(this)">Classification <span class="caret">▾</span></div>
   <div class="psecbody">
     <div class="mbrow"><label>Method</label><span class="segsm" id="clsMethod"><button data-cm="q" class="on" onclick="setClsMethod('q')">Quantile</button><button data-cm="e" onclick="setClsMethod('e')">Equal interval</button></span></div>
     <div class="mbrow"><label>Classes</label><span class="segsm" id="clsN"><button data-cn="3" onclick="setClsN(3)">3</button><button data-cn="5" class="on" onclick="setClsN(5)">5</button><button data-cn="7" onclick="setClsN(7)">7</button></span></div>
     <div class="mbrow"><label>Ramp</label><span class="segsm" id="clsRamp"><button data-cr="need" class="on" onclick="setRamp('need')">Need</button><button data-cr="blue" onclick="setRamp('blue')">Blue</button><button data-cr="tier" onclick="setRamp('tier')">Tier colours</button></span></div>
     <div class="mbrow"><label style="text-transform:none;letter-spacing:0;font-weight:400;font-size:12.5px;display:flex;align-items:center;gap:6px;cursor:pointer"><input type="checkbox" id="clsRev" onchange="setRev(this.checked)"> Reverse the ramp</label></div>
     <div class="mbrow"><label>Opacity</label><input type="range" id="clsOpacity" min="20" max="100" value="78" oninput="setOpacity(this.value)" style="flex:1;min-width:110px"><span class="muted" id="clsOpacityVal" style="font-size:11px">78%</span></div>
   </div>
  </div>
  <div class="psec collapsed" id="ps-overlays">
   <div class="psechead" onclick="togglePsec(this)">Overlays <span class="caret">▾</span></div>
   <div class="psecbody">
     <label style="display:flex;align-items:center;gap:7px;font-size:12.5px;padding:3px 0;cursor:pointer"><input type="checkbox" id="ovVenues" checked onchange="paintCommMarkers()"> Venues</label>
     <label style="display:flex;align-items:center;gap:7px;font-size:12.5px;padding:3px 0;cursor:pointer"><input type="checkbox" id="ovNoVenue" onchange="scheduleCommPaint()"> Outline communities with no venue</label>
     <div class="muted" style="margin-top:6px;font-size:11px">Distance to the nearest venue, gap score and concentration arrive in the next build phase.</div>
   </div>
  </div>
 </div>
</div>
</div>
<div id="dockSplit" title="Drag to resize the panel"></div>
<div class="maincol">
<div id="skelWrap">
  <div class="skkpis">
    <div class="skkpi"><span class="sk" style="width:44px;height:22px"></span><span class="sk" style="width:60px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi"><span class="sk" style="width:40px;height:22px"></span><span class="sk" style="width:66px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi" style="min-width:150px"><span class="sk" style="width:108px;height:14px"></span><span class="sk" style="width:130px;height:8px;margin-top:9px"></span></div>
    <div class="skkpi"><span class="sk" style="width:34px;height:22px"></span><span class="sk" style="width:78px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi"><span class="sk" style="width:70px;height:22px"></span><span class="sk" style="width:86px;height:8px;margin-top:8px"></span></div>
  </div>
  <div class="skbar">
    <span class="sk" style="width:104px;height:17px"></span>
    <span class="sk" style="width:200px;height:30px;border-radius:8px;margin-left:auto"></span>
    <span class="sk" style="width:76px;height:30px;border-radius:8px"></span>
    <span class="sk" style="width:86px;height:30px;border-radius:8px"></span>
  </div>
  <div class="card" style="overflow:hidden;padding:0">
    <div style="background:var(--navy);height:34px"></div>
    <div style="padding:0 4px">
      <div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div><div class="skrow"><span class="sk" style="width:13px;height:13px"></span><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:34px;height:10px"></span><span class="sk" style="width:30px;height:10px"></span><span class="sk" style="width:46px;height:16px;border-radius:20px"></span><span class="sk" style="width:34px;height:10px"></span></div>
    </div>
  </div>
</div>
<div class="topstats kpirow" id="kpis"></div>
<div class="xbar" id="exploreBar">
 <label id="groupByWrap" style="font-size:12.5px;color:var(--slate);font-weight:700">Group by <select id="groupBy" onchange="setGroup(this.value)" style="font-family:inherit;font-size:13px;padding:5px 7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy)"><option value="">(none)</option><option value="state">State</option><option value="tier">Tier</option></select></label>
 <span class="xspacer"></span>
 <div class="fchipbar" id="fchips"></div>
 <div class="viewswitch"><button data-view="venues" class="active" onclick="showPage('venues')">List</button><button data-view="map" onclick="showPage('map')">Map</button><button data-view="charts" onclick="showPage('charts')">Analysis</button></div>
 <button class="btn sec" id="filtersBtn" style="padding:6px 12px;font-size:12px" onclick="toggleFilterDrawer()">Filters</button>
 <button class="btn sec" id="addVenueBtn" style="padding:6px 12px;font-size:12px;display:none" onclick="openAddVenue()">＋ New venue</button>
 <div class="repmenuwrap"><button class="btn" style="padding:6px 14px;font-size:12px" onclick="toggleRepMenu(event)">Report ▾</button><div class="repmenu" id="repmenu"></div></div>
</div>
<div class="topstats kpirow" id="ckpis" style="display:none"></div>
<div class="xbar" id="commBar" style="display:none">
 <label style="font-size:12.5px;color:var(--slate);font-weight:700">Group by <select id="cGroupBy" onchange="setCGroup(this.value)" style="font-family:inherit;font-size:13px;padding:5px 7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy)"><option value="">(none)</option><option value="state">State</option><option value="tier">Tier</option><option value="ra">Remoteness</option></select></label>
 <span class="xspacer"></span>
 <div class="fchipbar" id="cfchips"></div>
 <div class="viewswitch" id="commViews"><button data-cview="xmap" class="active" onclick="showPage('xmap')">Map</button><button data-cview="xlist" onclick="showPage('xlist')">List</button><button data-cview="xchart" onclick="showPage('xchart')">Analysis</button></div>
 <button class="btn sec" id="cFiltersBtn" style="padding:6px 12px;font-size:12px" onclick="toggleCommFilters()">Filters</button>
</div>
<div class="card" id="commFilterCard" style="padding:10px 14px 12px;display:none">
 <div class="chead" style="cursor:default"><h3 style="margin:0">Filters</h3><span style="margin-left:auto;display:flex;gap:6px"><button class="iconbtn" title="Reset all filters" onclick="resetCF()">⟳</button><button class="iconbtn" title="Close" onclick="toggleCommFilters()">✕</button></span></div>
 <div class="filters cbody" style="padding:0;margin:10px 0 0">
 <div class="fg"><label>Search community</label><input type="text" id="cq" placeholder="name or code…" oninput="renderComm()"></div>
 <div class="fg"><label>Tier</label><div class="ms" id="cmTier"></div></div>
 <div class="fg"><label>State</label><div class="ms" id="cmState"></div></div>
 <div class="fg"><label>Remoteness</label><div class="ms" id="cmRem"></div></div>
 <div class="fg"><label>Disadvantage decile</label><div class="ms" id="cmDec"></div></div>
 <div class="fg"><label>Venue coverage</label><div class="ms" id="cmVen"></div></div>
 <div class="fg"><label id="cThrLbl">Layer value at least</label><input type="number" id="cThr" placeholder="any" step="0.1" oninput="renderComm()"></div>
 <div class="fg"><label>&nbsp;</label><button class="btn" onclick="toggleCommFilters()">Done</button></div>
 </div>
</div>
<div class="card" id="filterCard" style="padding:10px 14px 12px">
 <div class="chead" style="cursor:default"><h3 style="margin:0">Filters</h3><span style="margin-left:auto;display:flex;gap:6px"><button class="iconbtn" title="Reset all filters" onclick="resetF()">⟳</button><button class="iconbtn" title="Close" onclick="toggleFilterDrawer()">✕</button></span></div>
 <div class="filters cbody" id="filtersBody" style="padding:0;margin:10px 0 0">
 <div class="fg"><label>Search venue</label><input type="text" id="q" placeholder="type a name…" oninput="render()"></div>
 <div class="fg"><label>Tier</label><div class="ms" id="mTier"></div></div>
 <div class="fg"><label>Access Index</label><div class="ms" id="mIdx"></div></div>
 <div class="fg"><label>Subsidy eligible</label><div class="ms" id="mElig"></div></div>
 <div class="fg"><label>Status</label><div class="ms" id="mStatus"></div></div>
 <div class="fg"><label>State</label><div class="ms" id="mState"></div></div>
 <div class="fg"><label>Remoteness</label><div class="ms" id="mRem"></div></div>
 <div class="fg" id="fgTour" style="display:none"><label style="color:var(--pink)">Tour</label><div style="display:flex;flex-direction:column;gap:6px;padding-top:4px"><label style="display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--pink);font-weight:700;text-transform:none;letter-spacing:0"><input type="checkbox" id="fTourOnlyCb" onchange="fTourOnly=this.checked;pageNum=1;render()"> On tour only</label><label style="display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--pink);font-weight:700;text-transform:none;letter-spacing:0"><input type="checkbox" id="fSubOnlyCb" onchange="fSubOnly=this.checked;pageNum=1;render()"> Subsidised only</label></div></div>
 <div class="fg"><label>&nbsp;</label><button class="btn" onclick="toggleFilterDrawer()">Done</button></div>
 </div>
</div>
<div class="page active" id="page-venues">
<span id="tourBar" style="display:none"></span><div id="cardlist"></div><div class="card tblcard" id="venueTableCard"><div class="tablewrap"><table><thead><tr id="thead"></tr></thead><tbody id="tbody"></tbody></table></div></div>
 <div class="pager" id="pager"></div>
 <div class="muted" style="margin-top:8px">Click any venue for its profile, the formula under the current model, and the fee calculator.</div></div>
<div class="page" id="page-charts"><div style="margin:14px 2px 12px;font-size:12.5px;color:var(--slate);font-weight:700">Analysis of filtered venues</div><div class="chartsgrid">
 <div class="card chartbox"><h3>Index distribution</h3><canvas id="cHist"></canvas></div>
 <div class="card chartbox"><h3>Priority tier</h3><canvas id="cTier"></canvas></div>
 <div class="card chartbox"><h3>Remoteness</h3><canvas id="cRem"></canvas></div>
 <div class="card chartbox"><h3>Venues by state</h3><canvas id="cState"></canvas></div>
 <div class="card chartbox"><h3>Children 0–14 by tier (reach)</h3><canvas id="cChildTier"></canvas></div>
</div></div>
<div class="page" id="page-tours">
 <div id="toursSkel">
  <div class="skkpis">
    <div class="skkpi"><span class="sk" style="width:30px;height:22px"></span><span class="sk" style="width:48px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi"><span class="sk" style="width:36px;height:22px"></span><span class="sk" style="width:104px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi"><span class="sk" style="width:30px;height:22px"></span><span class="sk" style="width:92px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi"><span class="sk" style="width:74px;height:22px"></span><span class="sk" style="width:96px;height:8px;margin-top:8px"></span></div>
    <div class="skkpi"><span class="sk" style="width:74px;height:22px"></span><span class="sk" style="width:104px;height:8px;margin-top:8px"></span></div>
  </div>
  <div class="skbar"><span class="sk" style="width:200px;height:30px;border-radius:8px;margin-left:auto"></span><span class="sk" style="width:86px;height:30px;border-radius:8px"></span><span class="sk" style="width:92px;height:30px;border-radius:8px"></span></div>
  <div class="card" style="overflow:hidden;padding:0"><div style="background:var(--navy);height:34px"></div><div style="padding:0 4px"><div class="skrow"><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:80px;height:10px"></span><span class="sk" style="width:110px;height:10px"></span><span class="sk" style="width:40px;height:10px"></span><span class="sk" style="width:60px;height:10px"></span></div><div class="skrow"><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:80px;height:10px"></span><span class="sk" style="width:110px;height:10px"></span><span class="sk" style="width:40px;height:10px"></span><span class="sk" style="width:60px;height:10px"></span></div><div class="skrow"><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:80px;height:10px"></span><span class="sk" style="width:110px;height:10px"></span><span class="sk" style="width:40px;height:10px"></span><span class="sk" style="width:60px;height:10px"></span></div><div class="skrow"><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:80px;height:10px"></span><span class="sk" style="width:110px;height:10px"></span><span class="sk" style="width:40px;height:10px"></span><span class="sk" style="width:60px;height:10px"></span></div><div class="skrow"><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:80px;height:10px"></span><span class="sk" style="width:110px;height:10px"></span><span class="sk" style="width:40px;height:10px"></span><span class="sk" style="width:60px;height:10px"></span></div><div class="skrow"><span class="sk" style="flex:1;height:10px"></span><span class="sk" style="width:80px;height:10px"></span><span class="sk" style="width:110px;height:10px"></span><span class="sk" style="width:40px;height:10px"></span><span class="sk" style="width:60px;height:10px"></span></div></div></div>
</div>
<div id="toursHead"></div>
 <div id="toursBody"></div>
</div>
<div class="page" id="page-map">
 <div style="display:flex;gap:12px;align-items:center;margin:20px 2px 14px;flex-wrap:wrap">
   <span class="muted">Shade areas by:</span>
   <button class="preset" id="mapmode_tier" onclick="setMapMode('tier')">Tier</button>
   <button class="preset" id="mapmode_index" onclick="setMapMode('index')">Access Index (0–10)</button>
   <span style="width:1px;height:22px;background:#ccc;margin:0 2px"></span>
   <label style="font-size:12.5px;margin-left:6px"><input type="checkbox" id="mapVenues" checked onchange="paintMarkers()"> show venues</label>
   <label id="mapAllWrap" style="font-size:12.5px"><input type="checkbox" id="mapVenuesAll" onchange="paintMarkers()"> all venues (ignore filter)</label>
   <label id="mapTourWrap" style="font-size:12.5px;display:none;color:var(--pink);font-weight:700"><input type="checkbox" id="mapTourOnly" checked onchange="paintMarkers()"> <span id="mapTourOnlyLbl">only the active tour</span></label>
   <label style="font-size:12.5px"><input type="checkbox" id="mapGaps" onchange="schedulePaint()"> highlight gaps (High, no venue)</label>
 </div>
 <div id="mapSkelHost"></div><div class="card" style="padding:0;overflow:hidden"><div id="map"></div></div>
 <div class="muted" style="margin-top:8px">The map is driven by the <b>model controls</b> and the <b>filter bar</b> above. Areas recolour and re-tier under the current model; the <b>Tier</b>, <b>Access Index</b> and <b>State</b> filters hide areas outside your selection. Circles are venues matching <b>all</b> filters (tick "all venues" to keep every venue visible regardless). Grey = not scored. "Highlight gaps" outlines High-impact areas with no current venue.</div>
</div>
<div class="page" id="page-xmap">
 <div id="cmapSkelHost"></div><div class="card" style="padding:0;overflow:hidden"><div id="cmap"></div></div>
 <div class="muted" style="margin-top:8px" id="cmapNote"></div>
</div>
<div class="page" id="page-xlist">
 <div class="card tblcard" id="commTableCard"><div class="tablewrap"><table><thead><tr id="cthead"></tr></thead><tbody id="ctbody"></tbody></table></div></div>
 <div class="pager" id="cpager"></div>
 <div class="muted" style="margin-top:8px">Click any community for its full profile. This list is every community in Australia, whether or not a venue sits in it.</div>
</div>
<div class="page" id="page-xchart">
 <div style="margin:14px 2px 12px;font-size:12.5px;color:var(--slate);font-weight:700" id="cchartHead">Analysis of filtered communities</div>
 <div class="chartsgrid">
  <div class="card chartbox"><h3 id="cHistTitle">Distribution</h3><canvas id="cxHist"></canvas></div>
  <div class="card chartbox"><h3>Priority tier</h3><canvas id="cxTier"></canvas></div>
  <div class="card chartbox"><h3>Communities by state</h3><canvas id="cxState"></canvas></div>
  <div class="card chartbox"><h3>Remoteness</h3><canvas id="cxRem"></canvas></div>
  <div class="card chartbox"><h3>Children 0–14 by tier</h3><canvas id="cxChild"></canvas></div>
  <div class="card chartbox"><h3>Venue coverage by tier</h3><canvas id="cxCover"></canvas></div>
 </div>
</div>
<div class="page" id="page-about">
 <div class="aboutwrap">
   <p class="lead">The Index scores every community in Australia for the social value that children's theatre can create there — a single number from 0 to 10, so touring and subsidy can be directed to where they matter most.</p>
   <div class="kicker" style="margin-top:32px">The measures</div>
   <div class="objgrid">
     <div class="objcard" style="background:#06D6A0"><div class="objn">01</div><div class="objt">Emotional Maturity (EM)</div><div class="objd">Where young children are developmentally vulnerable on the AEDC emotional-maturity domain — the clearest place-based signal of developmental need.</div></div>
     <div class="objcard" style="background:#118AB2"><div class="objn">02</div><div class="objt">Disadvantage (D)</div><div class="objd">SEIFA socio-economic disadvantage — the communities with the least access to professional live performance.</div></div>
     <div class="objcard" style="background:#9B5DE5"><div class="objn">03</div><div class="objt">Remoteness (R)</div><div class="objd">Distance from cultural infrastructure, lifting the score for isolated communities. Switched off in some models.</div></div>
     <div class="objcard" style="background:#F79256"><div class="objn">04</div><div class="objt">Developmentally Vulnerable (DV2)</div><div class="objd">Children vulnerable on two or more AEDC domains — broad developmental need. An optional measure, off in the default model.</div></div>
   </div>
   <div class="kicker" style="margin-top:32px">The detail</div>
   <div class="acc">
     <div class="accitem open"><div class="acch" onclick="toggleAcc(this)"><span>1 · What the Index is</span><span class="caret">▾</span></div><div class="accb">
       <p>The Index answers a practical question for the National Children's Theatre Initiative: with limited touring and subsidy budgets, <b>where should children's theatre go first</b> to reach the children who stand to benefit most?</p>
       <p>Every community in the country is scored from <b>0 to 10</b> — higher means a higher relative priority for children’s theatre support. The guiding vision is simple: <b>Theatre for Every Child</b>. The Index turns that ambition into evidence, so touring routes and subsidy can be directed transparently rather than by habit or proximity.</p>
       <p style="margin-top:10px"><b>Use the score to</b> identify priority communities and inform funding decisions, alongside delivery and funding considerations. <b>It does not mean</b> that impact has already been achieved, that children are guaranteed to benefit, or that a specific subsidy is automatic. The Index guides priority; evaluation checks what difference a programme makes.</p>
       <p>The score is also kept <b>separate from the decision layers that follow it</b>: first the priority score (where is the need greatest), then readiness and delivery (what is needed to deliver well there), then the funding decision (what support can be provided, within the available budget). Two communities with the same score can need very different support — low readiness should prompt implementation help, not a lower priority.</p>
     </div></div>
     <div class="accitem open"><div class="acch" onclick="toggleAcc(this)"><span>2 · How the score is calculated</span><span class="caret">▾</span></div><div class="accb">
       <p>The Index blends up to <b>four measures</b>, each converted to its own 0–10 sub-score, then averaged using weights you control:</p>
       <ul>
         <li><b>Emotional Maturity (EM)</b> — the local rate of children developmentally vulnerable or at-risk on the AEDC emotional-maturity domain, scaled against the national average (~25%). An average area scores 5; much higher rates approach 10.</li>
         <li><b>Disadvantage (D)</b> — the area's SEIFA decile, flipped so the most disadvantaged 10% of areas score 10 and the least disadvantaged score 1.</li>
         <li><b>Remoteness (R)</b> — 0 for major cities, rising through 2.5 (inner regional), 5 (outer regional) and 7.5 (remote) to 10 (very remote).</li>
         <li><b>Developmentally Vulnerable (DV2)</b> — the share of children vulnerable on <i>two or more</i> AEDC domains, scaled against the national average (~12.5%). Off in the default model; available for models targeting compounded need.</li>
         <li><b>Distance Barrier (DB)</b> — <i>experimental.</i> Straight-line distance from the community's centre to the nearest eligible venue in our register, as a percentile: a sub-score of 8 means poorer physical access than about 80% of communities. Because the register is a pilot (~161 venues), missing venues overstate the barrier nearby; the register snapshot behind every computation is recorded under Audit → Maintenance. Off in the default model.</li>
       </ul>
       <p>The default weighting is <b>EM 40%, D 40%, R 20%</b> with DV2 off. Every weight is adjustable, and any indicator can be switched on or off — the remaining weights rebalance to 100%. Where a measure has no data for an area, it is skipped and the rest rebalance.</p>
       <p style="margin-top:12px">Precisely:</p>
       <div class="formula">
        EM<sub>sub</sub>&nbsp; = min(10, EM% ÷ 25.17 × 5)<br>
        D<sub>sub</sub>&nbsp;&nbsp; = 11 − IRSD decile<br>
        R<sub>sub</sub>&nbsp;&nbsp; = {Major Cities 0 · Inner Reg. 2.5 · Outer Reg. 5 · Remote 7.5 · Very Remote 10}<br>
        DV2<sub>sub</sub> = min(10, DV2% ÷ 12.46 × 5)<br><br>
        <b>Index</b>&nbsp;&nbsp; = Σ(w<sub>i</sub> × sub<sub>i</sub>) ÷ Σ(w<sub>i</sub>)&nbsp;&nbsp;&nbsp;for active indicators with data, to 1 decimal<br><br>
        <b>Subsidy</b> = floor + (ceiling − floor) × (Index − High) ÷ (Full − High)<br>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; High tier only · clamped 0–1 · rounded to 5% steps
       </div>
       <p style="font-size:12.5px;color:#4A5859">25.17% and 12.46% are the 2024 national rates for the two AEDC measures, so a score of 5 always means "at the national average". EM and DV2 are ratio scales, SEIFA is rank-based (deciles) and remoteness is an ordered classification with imposed equal steps — a deliberate compromise for a single combined score.</p>
     </div></div>
     <div class="accitem open"><div class="acch" onclick="toggleAcc(this)"><span>3 · The three indicators — and why</span><span class="caret">▾</span></div><div class="accb">
       <p><b>Emotional maturity (child wellbeing).</b> Children's theatre's clearest social contribution is to emotional and social development. The AEDC emotional-maturity domain is the best national, place-based measure of where young children are struggling, so it sits at the heart of the Index.</p>
       <p><b>Disadvantage (access).</b> Families in disadvantaged areas have the least access to professional live performance — cost, distance and fewer local venues. SEIFA points the Index toward communities the market underserves.</p>
       <p><b>Remoteness (isolation).</b> Remote communities have the thinnest cultural infrastructure of all; remoteness lifts their score to reflect the extra value of reaching them.</p>
       <p><b>Developmentally Vulnerable (breadth).</b> Where emotional maturity measures one dimension of need, DV2 identifies children struggling across two or more developmental domains at once — compounded vulnerability. It is kept out of the default model to avoid double-counting AEDC data, and switched on when a model deliberately targets breadth of need.</p>
       <p><b>Why we sometimes remove remoteness.</b> Remoteness and disadvantage often move together, so counting both can double-weight the same places. Turning remoteness off — a 50/50 emotional-maturity and disadvantage model — isolates developmental need and disadvantage on their own terms. The sandbox lets you compare both views.</p>
     </div></div>
     <div class="accitem"><div class="acch" onclick="toggleAcc(this)"><span>4 · Geography: SA2 and SA3</span><span class="caret">▾</span></div><div class="accb">
       <p>Every figure sits on the ABS Australian Statistical Geography Standard, at two levels:</p>
       <ul>
         <li><b>SA2</b> — roughly a suburb or town (~10,000 people): the local community around a venue.</li>
         <li><b>SA3</b> — a cluster of SA2s, closer to the touring <b>catchment</b> a venue realistically draws from.</li>
       </ul>
       <p>The geography toggle switches the whole model between the two, so you can score the precise local area or the broader catchment.</p>
     </div></div>
     <div class="accitem"><div class="acch" onclick="toggleAcc(this)"><span>5 · Tiers and the subsidy model</span><span class="caret">▾</span></div><div class="accb">
       <p>Scores band into three priority tiers — <b>High, Medium, Low</b> — at thresholds you set (default High ≥ 6.3, Medium ≥ 3.8).</p>
       <p>Subsidy applies to <b>High-tier</b> areas only, and ramps up within the band: from a floor (default 50%) at the High threshold to <b>full subsidy (100%)</b> near the top of the scale (default index 8.0+), in 5% steps — so the highest-priority places attract the deepest support.</p>
       <p>When a tour or scenario is costed, its subsidy is funded through <b>income sources</b> you assemble from scratch: the <b>Children's Theatre Investment Fund</b>, state touring grants (calculated automatically from each state's venues, and editable), Playing Australia, philanthropy and other contributions. The panel shows the balance still needed until the subsidy is fully funded, and the split flows through to every report.</p>
     </div></div>
     <div class="accitem"><div class="acch" onclick="toggleAcc(this)"><span>6 · The modelling sandbox and saved models</span><span class="caret">▾</span></div><div class="accb">
       <p>There is no single "correct" weighting — different funders and purposes justify different emphases. The dashboard is a <b>sandbox</b>: change the weights, geography, thresholds and subsidy shape, and every area and venue re-scores instantly.</p>
       <p>This keeps the model transparent and lets you stress-test how sensitive the priorities are to each choice. Useful configurations can be <b>saved as named models</b> so agreed scenarios can be compared side by side — and when a tour is built, the model in force is <b>frozen to that tour</b>, so negotiated subsidy figures stay stable even as the live model evolves.</p>
     </div></div>
     <div class="accitem"><div class="acch" onclick="toggleAcc(this)"><span>7 · Where the data comes from</span><span class="caret">▾</span></div><div class="accb">
       <p>Everything is drawn from official, public sources at the SA2/SA3 level:</p>
       <ul>
         <li><b>Emotional Maturity</b> — Australian Early Development Census (AEDC) 2024, emotional-maturity domain.</li>
         <li><b>Developmentally Vulnerable (DV2)</b> — AEDC 2024 summary measure: vulnerable on two or more domains.</li>
         <li><b>Disadvantage</b> — ABS SEIFA 2021, Index of Relative Socio-economic Disadvantage (IRSD).</li>
         <li><b>Remoteness</b> — ABS Remoteness Areas (ASGS 2021).</li>
         <li><b>Children in the area</b> — ABS Estimated Resident Population by age (0–4, 5–9, 10–14).</li>
         <li><b>Community profile</b> (in "About the area") — ABS Census 2021: income, rent, employment, family type, education, First Nations population, language and housing.</li>
       </ul>
       <p>Child population is used as <b>context</b> — the reach, or number of children a venue could serve — not as part of the score. The Index measures the <i>intensity</i> of opportunity; population tells you how many children it touches.</p>
     </div></div>
     <div class="accitem"><div class="acch" onclick="toggleAcc(this)"><span>8 · How it is used and deployed</span><span class="caret">▾</span></div><div class="accb">
       <p>The Index supports three decisions: <b>where to tour, where to subsidise, and how to make the case</b> to funders.</p>
       <p>Venues are mapped against the national picture so <b>gaps</b> — high-priority communities with no current venue — are visible. From there, <b>tours</b> are built directly in the venue list: tick venues onto a tour, set per-venue fees, confirm subsidy, and save. The <b>Tours</b> page tracks the whole portfolio — every company, work and tour, with committed subsidy and children reached.</p>
       <p>Four print-ready <b>reports</b> carry the case outward: a funder subsidy report, a per-tour proposal, a venue-facing offer letter, and a technical specification of any model.</p>
       <p>The tool is a <b>live web application</b> with sign-in for invited users — viewers see everything, administrators edit — and every change to the data is recorded in an audit log. Figures refresh as new ABS and AEDC releases arrive.</p>
     </div></div>
     <div class="accitem"><div class="acch" onclick="toggleAcc(this)"><span>9 · Limitations — what the Index does not claim</span><span class="caret">▾</span></div><div class="accb">
       <p>The Index is a targeting instrument, and honesty about its edges matters as much as its strengths:</p>
       <ul>
         <li><b>Opportunity, not outcome.</b> A high score says the conditions for impact are strong — it does not measure what a performance actually achieves. Evaluating delivered impact is a separate exercise.</li>
         <li><b>Places, not people.</b> Every measure is area-level. A high-scoring community contains advantaged families and a low-scoring one contains struggling ones; the Index says nothing about any individual child.</li>
         <li><b>Geography changes the answer.</b> SA2 and SA3 give different scores, tiers and reach for the same venue. Neither is more correct — they answer slightly different questions — which is why the toggle is explicit and every figure carries its geography.</li>
         <li><b>Reach is residence, not attendance.</b> "Children 0–14 reached" counts children living in the areas served, each area once. It is not a ticket-sales forecast.</li>
         <li><b>The data has a date.</b> AEDC is 2024; SEIFA and Census are 2021. Fast-changing communities may have moved since. AEDC also suppresses very small areas, so a handful of communities (mostly remote) carry fewer measures.</li>
         <li><b>Thresholds are choices, not discoveries.</b> "High ≥ 6.3" and "50% → 100%" are calibrated policy settings, recorded with every saved model — the precision of the numbers should not be mistaken for empirical derivation.</li>
       </ul>
       <p>A full technical specification of any model — formulas, parameters and outcomes — is available via <b>Report → Model report</b>.</p>
     </div></div>
   </div>
   <p class="sources">Sources: AEDC 2024 · ABS SEIFA 2021 (IRSD) · ABS Remoteness Areas (ASGS 2021) · ABS Estimated Resident Population · ABS Census 2021. Built for the National Children's Theatre Initiative.</p>
 </div>
</div>
</div></div>
</div>
<div class="authmodal" id="tourEditModal" style="z-index:5900" onclick="if(event.target===this)closeTourEdit()">
 <div class="authcard" style="max-width:470px">
   <button class="authx" onclick="closeTourEdit()" title="Close">×</button>
   <h2>Edit tour details</h2>
   <p style="font-size:12px;color:var(--slate);margin:4px 0 12px">Rename things or move the tour. Renaming a company or work changes it everywhere it appears; picking a different one moves this tour only.</p>
   <label class="telbl">Company</label>
   <div class="terow"><select id="te_co" onchange="teCoChanged()"></select><button class="iconbtn" title="Rename this company" onclick="teRenameCompany()">✎</button></div>
   <label class="telbl">Work / show</label>
   <div class="terow"><select id="te_sh"></select><button class="iconbtn" title="Rename this work" onclick="teRenameShow()">✎</button></div>
   <label class="telbl">Tour name</label>
   <input type="text" id="te_name" onkeydown="if(event.key==='Enter')saveTourEdit()">
   <label class="telbl">Default fee — used when a venue is added to the tour</label>
   <input type="number" id="te_fee" step="500" min="0">
   <div id="te_msg" class="authmsg"></div>
   <div class="authactions"><button class="btn sec" onclick="closeTourEdit()">Cancel</button><button class="btn" onclick="saveTourEdit()">Save</button></div>
 </div>
</div>
<div class="authmodal" id="modelmodal" onclick="if(event.target===this)closeName()">
 <div class="authcard">
   <button class="authx" onclick="closeName()" title="Close">×</button>
   <h2 id="mm_title">Save model</h2>
   <p id="mm_sub"></p>
   <input type="text" id="mm_input" placeholder="Short name — shown on the button" onkeydown="if(event.key==='Enter')submitName()">
   <textarea id="mm_desc" rows="3" placeholder="Description (optional) — shown in the ⓘ tooltip" style="width:100%;font-family:inherit;font-size:14px;padding:10px 12px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy);margin-top:8px;resize:vertical"></textarea>
   <div id="mm_msg" class="authmsg"></div>
   <div class="authactions"><button class="btn sec" onclick="closeName()">Cancel</button><button class="btn" id="mm_ok" onclick="submitName()">Save</button></div>
 </div>
</div>
<div class="authmodal" id="maintmodal" onclick="if(event.target===this)closeMaint()">
 <div class="authcard" style="max-width:700px;width:96vw;max-height:88vh;overflow:auto">
   <button class="authx" onclick="closeMaint()" title="Close">×</button>
   <h2>Maintenance</h2>
   <p style="font-size:12px;color:var(--slate);margin:4px 0 10px">Computed indicators depend on the venue register. When the register changes, recompute here so scores, the register snapshot and the run log stay in step.</p>
   <div id="maintBody"></div>
 </div>
</div>
<div class="authmodal" id="versmodal" onclick="if(event.target===this)closeVersions()">
 <div class="authcard" style="max-width:640px;width:94vw;max-height:86vh;overflow:auto">
   <button class="authx" onclick="closeVersions()" title="Close">×</button>
   <h2>Version <span class="pink">history</span></h2>
   <p style="font-size:12px;color:var(--slate);margin:4px 0 10px">What changed in the Index methodology and system, version by version. Field-level edits to data are in the Change log.</p>
   <div id="versList"></div>
 </div>
</div>
<div class="authmodal" id="clogmodal" onclick="if(event.target===this)closeChangeLog()">
 <div class="authcard" style="max-width:760px;width:96vw">
   <button class="authx" onclick="closeChangeLog()" title="Close">×</button>
   <h2>Change <span class="pink">log</span></h2>
   <p style="font-size:12px;color:var(--slate)">Every change to venues, tours, models, companies and works — who made it, when, and each field's before and after. Recorded by the database itself, so nothing is missed and history cannot be edited.</p>
   <div style="display:flex;gap:8px;margin:4px 0 10px;flex-wrap:wrap;align-items:center">
     <input id="clogSearch" placeholder="Search venue, user, value…" style="flex:1;min-width:160px" oninput="clogQ=this.value;renderChangeLog()">
     <select id="clogTableSel" style="font-family:inherit;font-size:12.5px;padding:7px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy)" onchange="clogTable=this.value;renderChangeLog()">
       <option value="">All records</option><option value="venues">Venues</option><option value="tours">Tours</option><option value="tour_venues">Tour venues</option><option value="models">Models</option><option value="companies">Companies</option><option value="shows">Works</option>
     </select>
     <button class="btn sec efbtn" onclick="exportChangeLogCSV()">Export CSV</button>
   </div>
   <div id="clogList" style="max-height:50vh;overflow:auto"></div>
   <div class="pager" id="clogPager" style="margin-top:8px"></div>
   <div style="text-align:center;margin-top:8px"><button class="btn sec efbtn" id="clogMore" style="display:none" onclick="loadChangeLog(true)">Load older</button></div>
 </div>
</div>
<div class="authmodal" id="auditmodal" onclick="if(event.target===this)closeAudit()">
 <div class="authcard" style="max-width:680px">
   <button class="authx" onclick="closeAudit()" title="Close">×</button>
   <h2>Location <span class="pink">audit</span></h2>
   <p style="font-size:12px;color:var(--slate)">Each venue's stored address is looked up and the detected SA2 compared with its current assignment. Venues that land in a different SA2 can be re-located and re-scored with one click. Lookups are paced for OpenStreetMap fair-use, back off automatically if rate-limited, and a re-run retries anything not found.</p>
   <div style="display:flex;gap:10px;align-items:center;margin:6px 0 10px"><button class="btn" id="auditRunBtn" onclick="auditRunning?(auditRunning=false):runAudit()">Run audit</button><button class="btn sec efbtn" onclick="copyAuditResults()">Copy results</button><button class="btn sec efbtn" onclick="exportAuditCSV()">Export CSV</button><span id="auditProg" class="muted" style="font-size:12px"></span></div>
   <div id="auditList" style="max-height:46vh;overflow:auto;display:flex;flex-direction:column;gap:4px"></div>
 </div>
</div>
<div class="authmodal" id="areamodal" style="z-index:6500" onclick="if(event.target===this)closeAreaChecker()">
 <div class="authcard" style="max-width:1060px;width:97vw">
   <button class="authx" onclick="closeAreaChecker()" title="Close">×</button>
   <h2>Maintain <span class="pink">area</span> — <span id="amName" style="font-size:16px"></span></h2>
   <div style="display:flex;gap:10px;align-items:center;margin:2px 0 8px;flex-wrap:wrap">
     <span class="muted" style="font-size:11.5px">Drag the pin, click an area, or pick a postcode match. View:</span>
     <span class="geo" id="amGeo"><button data-g="sa2" class="on" onclick="amSetGeo('sa2')">SA2</button><button data-g="sa3" onclick="amSetGeo('sa3')">SA3</button></span>
   </div>
   <div style="display:flex;gap:8px;margin:0 0 8px"><input id="amAddr" placeholder="Search an address to move the pin…" style="flex:1" onkeydown="if(event.key==='Enter'){event.preventDefault();amGeocode();}"><button class="btn sec efbtn" style="height:38px" onclick="amGeocode()">Find</button></div>
   <div class="amlayout">
     <div class="ammapcol"><div id="areamap" style="height:430px;border:1.5px solid var(--navy);border-radius:9px"></div></div>
     <div id="amInfo" class="amsidecol"></div>
   </div>
   <div class="authactions"><button class="btn sec" id="amCatEdit" style="display:none;border-color:#B97E00;color:#7A5200" onclick="toggleCatEdit()">Edit catchment</button><button class="btn sec" id="amCatClear" style="display:none" onclick="clearCatchment()">Clear catchment</button><button class="btn" id="amCatLock" style="display:none;background:#B97E00;border-color:#B97E00" onclick="lockCatchment()">Lock in catchment</button><span style="flex:1"></span><button class="btn sec" onclick="closeAreaChecker()">Cancel</button><button class="btn" id="amUseBtn" onclick="applyAreaChecker()">Use this area</button></div>
 </div>
</div>
<div class="authmodal" id="addvenuemodal" onclick="if(event.target===this)closeAddVenue()">
 <div class="authcard" style="max-width:620px">
   <button class="authx" onclick="closeAddVenue()" title="Close">×</button>
   <h2>New <span class="pink">venue</span></h2>
   <p style="font-size:12px;color:var(--slate)">Type the coordinates and the SA2 area is detected automatically; its scores come from the Index.</p>
   <div id="avBody"></div>
   <div class="authactions"><button class="btn sec" onclick="closeAddVenue()">Cancel</button><button class="btn" id="avBtn" onclick="createVenue()">Add venue</button></div>
 </div>
</div>
<div class="authmodal" id="newtourmodal" onclick="if(event.target===this)closeNewTour()">
 <div class="authcard">
   <button class="authx" onclick="closeNewTour()" title="Close">×</button>
   <h2>New <span class="pink">tour</span></h2>
   <div style="display:flex;flex-direction:column;gap:8px;margin-top:6px">
     <select id="ntCompany" onchange="ntSyncWorks()" style="font-family:inherit;font-size:13px;padding:10px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy)"></select>
     <input type="text" id="ntCompanyNew" placeholder="New company name" style="display:none">
     <select id="ntWork" onchange="ntSyncWorkNew()" style="font-family:inherit;font-size:13px;padding:10px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy)"></select>
     <input type="text" id="ntWorkNew" placeholder="New work / show title" style="display:none">
     <input type="text" id="ntName" placeholder="Tour name, e.g. “2027 National Tour”" onkeydown="if(event.key==='Enter')createNewTour()">
   </div>
   <div id="ntMsg" class="authmsg err"></div>
   <div class="authactions"><button class="btn sec" onclick="closeNewTour()">Cancel</button><button class="btn" id="ntBtn" onclick="createNewTour()">Create tour</button></div>
 </div>
</div>
<div class="authmodal" id="pickmodal" onclick="if(event.target===this)closePickModel()">
 <div class="authcard">
   <button class="authx" onclick="closePickModel()" title="Close">×</button>
   <h2>Choose a <span class="pink">model</span> for this tour</h2>
   <p>Applying a model re-scores every venue and freezes it to the tour, so the tour's numbers stay stable even if the live model changes later.</p>
   <input type="text" id="pickSearch" placeholder="Search models…" style="display:none;margin:2px 0 8px" oninput="renderPickList(this.value)">
   <div id="pickbody" style="display:flex;flex-direction:column;gap:8px;max-height:46vh;overflow:auto;margin-top:6px"></div>
   <div class="muted" style="font-size:10.5px;margin-top:10px">Want something custom? Build it in the Model panel, then press “Re-save current model to tour”.</div>
 </div>
</div>
<div class="authmodal" id="dirtymodal">
 <div class="authcard">
   <h2>Unsaved <span class="pink">tour changes</span></h2>
   <p style="font-size:13px;color:var(--slate)">You've made changes to this tour that haven't been saved yet.</p>
   <div class="authactions"><button class="btn sec" id="dmCancel">Keep editing</button><button class="btn sec" id="dmDiscard">Discard changes</button><button class="btn" id="dmSave">Save changes</button></div>
 </div>
</div>
<div class="authmodal" id="profilemodal" onclick="if(event.target===this)closeProfile()">
 <div class="authcard">
   <button class="authx" onclick="closeProfile()" title="Close">×</button>
   <h2>Your <span class="pink">profile</span></h2>
   <p style="font-size:12px;color:var(--slate)">Signed in as <b id="pfEmail"></b> · <b id="pfRole" style="color:var(--pink)"></b></p>
   <input type="text" id="pfName" placeholder="Your name" style="margin-bottom:8px">
   <input type="password" id="pfPw1" placeholder="New password (leave blank to keep current)" autocomplete="new-password" style="margin-bottom:8px">
   <input type="password" id="pfPw2" placeholder="Repeat new password" autocomplete="new-password">
   <div id="pfMsg" class="authmsg err"></div>
   <div class="authactions"><button class="btn sec" onclick="closeProfile()">Cancel</button><button class="btn" onclick="saveProfile()">Save</button></div>
 </div>
</div>
<div class="authmodal" id="usersmodal" onclick="if(event.target===this)closeUsers()">
 <div class="authcard" style="max-width:560px">
   <button class="authx" onclick="closeUsers()" title="Close">×</button>
   <h2>User <span class="pink">management</span></h2>
   <div style="margin-bottom:12px">
     <div style="font-family:'Charlie Kingdom';font-size:14px;color:var(--navy);margin-bottom:8px">Add a user</div>
     <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">
       <input type="text" id="nuName" placeholder="Name" style="grid-column:1/-1">
       <input type="email" id="nuEmail" placeholder="Email">
       <input type="text" id="nuPw" placeholder="Temporary password (min 8)">
       <select id="nuRole" style="font-family:inherit;font-size:13px;padding:9px;border:1.5px solid var(--navy);border-radius:6px;background:#fff;color:var(--navy)"><option value="viewer">Viewer — read only</option><option value="admin">Admin — full editing</option></select>
       <label style="display:flex;align-items:center;gap:7px;font-size:12px;color:var(--navy)"><input type="checkbox" id="nuMust" checked> Must change password on first login</label>
     </div>
     <div id="nuMsg" class="authmsg err"></div>
     <div class="authactions"><button class="btn" id="nuBtn" onclick="addUser()">Add user</button></div>
   </div>
   <div style="border-top:1.5px dashed var(--slate);padding-top:10px">
     <div id="usersList" style="max-height:40vh;overflow:auto"></div>
   </div>
 </div>
</div>
<div id="gateView" style="display:none;position:fixed;inset:0;background:var(--cream);z-index:5200;align-items:center;justify-content:center;padding:24px;text-align:left"></div>
<footer class="site-footer">
 <div class="footer-inner">
  <div class="footer-brand">
   <div class="footer-mark">
    <img src="data:image/svg+xml;base64,__LOGOSVG__" alt="National Children's Theatre Initiative" width="159" height="37">
    <ul class="footer-social" aria-label="Follow the Initiative">
     <li><a href="https://www.linkedin.com/company/national-childrens-theatre-initiative" rel="noopener" target="_blank" aria-label="LinkedIn (opens in a new tab)"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.36V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg></a></li>
     <li><a href="https://www.facebook.com/childrenstheatreinitiative" rel="noopener" target="_blank" aria-label="Facebook (opens in a new tab)"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path fill="currentColor" d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07c0 6.02 4.39 11.02 10.13 11.93v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.69.24 2.69.24v2.97h-1.51c-1.49 0-1.96.93-1.96 1.89v2.25h3.33l-.53 3.49h-2.8V24C19.61 23.09 24 18.09 24 12.07z"/></svg></a></li>
    </ul>
   </div>
   <p class="footer-ack"><strong>We acknowledge the many Traditional Custodians of Country throughout Australia and honour their Elders past and present.</strong>

We respect their deep enduring connection to their lands, waterways, and surrounding clan groups since time immemorial. We cherish the richness of First Nations peoples’ artistic and cultural expressions. We are privileged to gather on this Country and to share knowledge, culture and art, now and with future generations.</p>
  </div>
  <nav class="footer-map" aria-label="Site map">
   <div class="footer-col">
    <a class="footer-head" href="#/venues" onclick="event.preventDefault();showPage('venues')">Children's Theatre Access Index</a>
    <a href="#/venues" onclick="event.preventDefault();showPage('venues')">Index</a>
    <a href="#/xmap" id="ft-explore" onclick="event.preventDefault();showPage('xmap')">Explore</a>
    <a href="#/tours" onclick="event.preventDefault();showPage('tours')">Tours</a>
    <a href="#/about" onclick="event.preventDefault();showPage('about')">About</a>
   </div>
   <div class="footer-col">
    <a class="footer-head" href="https://childrenstheatre.com.au" target="_blank" rel="noopener">National Children's Theatre Initiative</a>
    <a href="https://childrenstheatre.com.au/about" target="_blank" rel="noopener">About the Initiative</a>
    <a href="https://childrenstheatre.com.au/contact" target="_blank" rel="noopener">Contact us</a>
    <a href="https://portal.childrenstheatre.com.au" target="_blank" rel="noopener">Partner Hub</a>
   </div>
  </nav>
  <div class="footer-legal">
   <span>© <span data-year>2026</span> National Children's Theatre Initiative</span>
   <a href="https://childrenstheatre.com.au/privacy" target="_blank" rel="noopener">Privacy</a>
   <a href="https://childrenstheatre.com.au/accessibility" target="_blank" rel="noopener">Accessibility</a>
   <a href="https://childrenstheatre.com.au/child-safety" target="_blank" rel="noopener">Child safety</a>
   <a href="https://childrenstheatre.com.au/terms-of-use" target="_blank" rel="noopener">Terms of use</a>
  </div>
 </div>
</footer>
<div id="selTray"></div>
<div id="toasts"></div>
<div id="reportView"><div class="rpt-toolbar no-print"><button class="btn" onclick="window.print()">Print / Save as PDF</button><button class="btn sec" onclick="closeReport()">Close</button></div><div id="reportBody"></div></div>
<div class="overlay" id="ov" onclick="closeD()"></div><div class="drawer" id="drawer"></div>
<script>
const SB_URL="__SBURL__", SB_KEY="__SBKEY__";
let DATA={venues:[],params:{}}, V=[], P={};
let SA2GEO={type:'FeatureCollection',features:[]}, SA2LOOK={}, AUS={w:200,h:185,states:[],lonmin:112.5,latmax:-9.5,coslat:0.9,scale:5};
const INDKEYS=['em','seifa','rem','dv2','db'];
const IND=[['em','Emotional Maturity (EM)','#06D6A0','EM'],['seifa','Disadvantage (D)','#118AB2','D'],['rem','Remoteness (R)','#9B5DE5','R'],['dv2','Developmentally Vulnerable (DV2)','#F79256','DV2'],['db','Distance Barrier (DB)','#0F7B57','DB']];
const TIERCOL={High:'#EF476F',Medium:'#FFD166',Low:'#5BC0BE'};
const fmt$=n=>'$'+Math.round(n).toLocaleString();
function costPerChild(sub,child){if(!child||child<=0||!sub||sub<=0)return null;
 const v=sub/child;
 return v<1?('$'+v.toFixed(2)):('$'+v.toFixed(v<10?2:0));}
let MODEL={geo:'sa2',scoring:'anchored',on:{em:true,seifa:true,rem:true,dv2:false,db:false},pct:{em:40,seifa:40,rem:20,dv2:0,db:0},
 thr:{high:6.3,med:3.8}, sub:{floor:0.5,ceil:1.0,full:8.0}};
function activeKeys(){return INDKEYS.filter(k=>MODEL.on[k]);}
function geoLabel(g){return {sa2:'SA2',sa3:'SA3',catch:'Catchment'}[g||MODEL.geo]||'SA2';}
let CATCH={};
function venueCatchCodes(v){const c=CATCH[v.id];return (c&&c.length)?c:(v.sa2code?[String(v.sa2code)]:[]);}
function hasCatchment(v){const c=CATCH[v.id];return !!(c&&c.length>1);}
function areaCode(v){return MODEL.geo==='sa3'?v.sa3code:v.sa2code;}
function uniqueChild(list){const seen=new Set();let s=0;
 if(MODEL.geo==='catch'){for(const v of list){for(const code of venueCatchCodes(v)){if(seen.has(code))continue;seen.add(code);const L=SA2LOOK[code];s+=(L&&L.ch)||0;}}return s;}
 for(const v of list){const k=areaCode(v);if(k==null||seen.has(k))continue;seen.add(k);s+=v.cChild||0;}return s;}
function round5(x){return Math.round(x/5)*5;}
function round5pct(x){return Math.round(x*20)/20;}
function fixSum(changed){let ak=activeKeys();if(!ak.length)return;let s=ak.reduce((a,k)=>a+MODEL.pct[k],0);let diff=100-s;if(diff===0)return;let cand=ak.filter(k=>k!==changed).sort((a,b)=>MODEL.pct[b]-MODEL.pct[a]);let t=cand[0]||ak[0];MODEL.pct[t]=Math.max(0,MODEL.pct[t]+diff);}
let sortKey='index',sortDir=-1,curPage='venues',fTourOnly=false,fSubOnly=false;
let pageSize=20,pageNum=1,groupBy='';
let sel=new Set(),basketFee=12500;
let sources=[],_srcSeq=0;
const SRC_PRESETS={fund:"Children's Theatre Investment Fund",pa:'Playing Australia',phil:'Philanthropy',gov:'Other government funding',other:'Other source'};
function togglePsec(el){el.closest('.psec').classList.toggle('collapsed');}
function addSource(kind){_srcSeq++;if(kind==='state')sources.push({id:_srcSeq,kind:'state',state:'NSW',name:'State touring grant',amount:0,overridden:false});else sources.push({id:_srcSeq,kind:'manual',name:SRC_PRESETS[kind]||'Other source',amount:0});renderBasket();persistSourcesIfTour();}
function removeSource(id){sources=sources.filter(s=>s.id!==id);renderBasket();persistSourcesIfTour();}
function setSourceName(id,v){const s=sources.find(x=>x.id===id);if(s)s.name=v;persistSourcesIfTour();}
function setSourceAmount(id,v){const s=sources.find(x=>x.id===id);if(s){s.amount=Math.max(0,+v||0);if(s.kind==='state')s.overridden=true;}renderBasket();persistSourcesIfTour();}
function setSourceState(id,v){const s=sources.find(x=>x.id===id);if(s){s.state=v;s.overridden=false;}renderBasket();persistSourcesIfTour();}
function stateOpts(cur){return ['NSW','VIC','QLD','SA','WA','TAS','NT','ACT'].map(x=>`<option ${x===cur?'selected':''}>${x}</option>`).join('');}
function srcAmt(s,stateSub){return s.kind==='state'?(s.overridden?(s.amount||0):(stateSub[s.state]||0)):(s.amount||0);}
// Income is built from scratch: every source (including the Children's Theatre
// Investment Fund) is an explicit line. `remaining` is what is still unfunded.
function resolveSources(sub,stateSub,list){list=list||sources;let total=0;const rows=list.map(s=>{const amt=srcAmt(s,stateSub);total+=amt;return {name:s.name,amount:amt};});const remaining=Math.max(0,sub-total);return {rows,total,remaining,over:total>sub+0.5};}
let collapsedGroups=new Set();
function setGroup(v){groupBy=v;collapsedGroups.clear();pageNum=1;render();}
function toggleGroup(k){if(collapsedGroups.has(k))collapsedGroups.delete(k);else collapsedGroups.add(k);render();}
function toggleSel(i){if(sel.has(i))sel.delete(i);else sel.add(i);renderBasket();updateSelAll();renderTourBar();renderTray();}
function selectAllFiltered(check){filtered().forEach(v=>{if(check)sel.add(v._i);else sel.delete(v._i);});render();}
function clearSel(){sel.clear();render();}
function setBasketFee(v){basketFee=Math.max(0,+v||0);const e=document.getElementById('bkFee');if(e)e.value=basketFee;renderBasket();}
function updateSelAll(){const el=document.getElementById('selAll');if(!el)return;const a=filtered();let c=0;a.forEach(v=>{if(sel.has(v._i))c++;});el.checked=a.length>0&&c===a.length;el.indeterminate=c>0&&c<a.length;}
function persistSourcesIfTour(){if(!EDIT)return;const t=activeTourObj();if(t){stagedSources=JSON.parse(JSON.stringify(sources));renderTray();}}
function renderBasket(){if(!document.getElementById('bkN'))return;const tour=activeTourObj();
 let n=0,elig=0,sub=0,child=0,gross=0;const seen=new Set();const stateSub={};
 if(tour){tourVenues.forEach(tv=>{const v=tv.v;if(!v)return;n++;const fee=tv.fee||0;gross+=fee;const k=areaCode(v);if(k!=null&&!seen.has(k)){seen.add(k);child+=v.cChild||0;}
     if(tv.confirmed&&v.cSub>0){const s=fee*v.cSub;elig++;sub+=s;const st=v.state||'—';stateSub[st]=(stateSub[st]||0)+s;}});}
 else{sel.forEach(i=>{const v=V[i];if(!v)return;n++;gross+=basketFee;const k=areaCode(v);if(k!=null&&!seen.has(k)){seen.add(k);child+=v.cChild||0;}
     const s=v.cSub>0?basketFee*v.cSub:0;if(s>0)elig++;sub+=s;const st=v.state||'—';stateSub[st]=(stateSub[st]||0)+s;});}
 const pay=gross-sub;
 const setT=(id,t)=>{const e=document.getElementById(id);if(e)e.textContent=t;};
 setT('bkNL',tour?'Tour venues':'Venues selected');setT('bkEligL',tour?'Subsidised':'Subsidy-eligible');
 setT('bkSecTitle',tour?'Tour subsidy':'Scenario builder');
 const feeRow=document.getElementById('bkFeeRow');if(feeRow)feeRow.style.display=tour?'none':'';
 const cb=document.getElementById('bkClearBtn');if(cb)cb.style.display=tour?'none':'';
 const link=document.getElementById('bkLink');if(link)link.innerHTML='';
 document.getElementById('bkN').textContent=n;
 document.getElementById('bkElig').textContent=elig;
 document.getElementById('bkChild').textContent=child.toLocaleString();
 document.getElementById('bkGross').textContent=fmt$(gross);
 document.getElementById('bkSub').textContent=fmt$(sub);
 document.getElementById('bkPay').textContent=fmt$(pay);
 const box=document.getElementById('sourcesBox');
 if(box){const R=resolveSources(sub,stateSub);
   let h='';
   h+=`<div class="fundrow"><div><div class="fundlbl">Subsidy required</div></div><b style="color:var(--pink)">${fmt$(sub)}</b></div>`;
   if(!sources.length)h+=`<div class="muted" style="font-size:11px;margin:4px 0 6px">Build the funding from scratch — add income sources below.</div>`;
   sources.forEach(s=>{const amt=srcAmt(s,stateSub);
     if(s.kind==='state')h+=`<div class="srcrow"><input class="srcname" value="${esc(s.name)}" onchange="setSourceName(${s.id},this.value)"><select onchange="setSourceState(${s.id},this.value)">${stateOpts(s.state)}</select><span class="srcamt">$<input type="number" value="${Math.round(amt)}" step="500" min="0" onchange="setSourceAmount(${s.id},this.value)" title="Auto from ${s.state}; edit to override"></span><button class="srcx" title="Remove" onclick="removeSource(${s.id})">✕</button></div>`;
     else h+=`<div class="srcrow"><input class="srcname" value="${esc(s.name)}" onchange="setSourceName(${s.id},this.value)"><span class="srcamt">$<input type="number" value="${s.amount||0}" step="500" min="0" onchange="setSourceAmount(${s.id},this.value)"></span><button class="srcx" title="Remove" onclick="removeSource(${s.id})">✕</button></div>`;});
   h+='<div style="margin:8px 0 2px"><select class="addsrc" onchange="if(this.value){addSource(this.value);this.value=\'\';}"><option value="">+ Add a source…</option><option value="fund">Children\'s Theatre Investment Fund</option><option value="state">State touring grant</option><option value="pa">Playing Australia</option><option value="phil">Philanthropy</option><option value="gov">Other government funding</option><option value="other">Other source</option></select></div>';
   h+=`<div class="fundrow total"><b>Total sources</b><b>${fmt$(R.total)}</b></div>`;
   if(R.over)h+=`<div class="fundrow"><div><div class="fundlbl" style="color:#EF476F">Over-funded</div></div><b style="color:#EF476F">${fmt$(R.total-sub)}</b></div>`;
   else if(R.remaining>0.5)h+=`<div class="fundrow"><div><div class="fundlbl" style="color:var(--pink)">Balance still needed</div></div><b style="color:var(--pink)">${fmt$(R.remaining)}</b></div>`;
   else if(sub>0)h+=`<div class="fundrow"><div><div class="fundlbl" style="color:#0F7B57">Fully funded</div></div><b style="color:#0F7B57">✓</b></div>`;
   box.innerHTML=h;}}
function setPageSize(v){pageSize=(v==='all')?Infinity:+v;pageNum=1;render();}
function gotoPage(n){pageNum=n;render();}
function renderPager(total,start,end,pages){const el=document.getElementById('pager');if(!el)return;
 const opts=[20,50,100].map(n=>`<option value="${n}" ${pageSize===n?'selected':''}>${n}</option>`).join('')+`<option value="all" ${pageSize===Infinity?'selected':''}>All</option>`;
 const showing=total?`Showing <b>${start+1}–${end}</b> of <b>${total}</b>`:'No venues match';
 let pg='';
 if(pages>1){pg=`<div class="pbtns"><button onclick="gotoPage(1)" ${pageNum===1?'disabled':''}>« First</button><button onclick="gotoPage(${pageNum-1})" ${pageNum===1?'disabled':''}>‹ Prev</button><span style="padding:0 6px">Page <b>${pageNum}</b> of <b>${pages}</b></span><button onclick="gotoPage(${pageNum+1})" ${pageNum===pages?'disabled':''}>Next ›</button><button onclick="gotoPage(${pages})" ${pageNum===pages?'disabled':''}>Last »</button></div>`;}
 el.innerHTML=`<label>Show <select onchange="setPageSize(this.value)">${opts}</select> per page</label> <span>${showing}</span>${pg}`;}
function toggleCard(el){el.closest('.card').classList.toggle('collapsed');}
function toggleRail(){document.getElementById('mainrow').classList.toggle('railcollapsed');if(map)setTimeout(()=>map.invalidateSize(),80);}
function toggleSub(el){el.closest('.subsec').classList.toggle('collapsed');}
function toggleAcc(el){el.closest('.accitem').classList.toggle('open');}
function floatCard(cardId,btnId,left,top,w){const c=document.getElementById(cardId),b=document.getElementById(btnId);
 if(!c.classList.contains('floating')){c._home={parent:c.parentNode,next:c.nextSibling};document.body.appendChild(c);c.classList.add('floating');c.classList.remove('collapsed');c.style.right='';c.style.left=left+'px';c.style.top=top+'px';c.style.width=(w||320)+'px';c.style.height='';if(b){b.innerHTML='<svg viewBox="0 0 24 24" style="display:block" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3.5h6l-1.2 6.2 3.4 3.3H6.8l3.4-3.3z" fill="currentColor" stroke="currentColor" stroke-width="1.4"/><line x1="12" y1="13.5" x2="12" y2="21"/></svg>';b.title='Pin back into the panel';}}
 else dockCard(cardId,btnId);}
function closePanel(name){const c=document.getElementById(DOCKCARDS[name]);
 if(c&&c.classList.contains('floating')){const btn=document.getElementById({model:'modelFloatBtn',basket:'basketFloatBtn',mapb:'mapbFloatBtn'}[name]);dockCard(DOCKCARDS[name],btn?btn.id:null);}
 closeDock();}
function toggleTourVenuesFloat(){openTourFullEditor();}
(function(){const tr=document.getElementById('selTray');if(!tr)return;
 tr.title='Drag to move · double-click to reset position';
 tr.addEventListener('pointerdown',e=>{if(e.target.closest('button,input,a'))return;e.preventDefault();
  const r=tr.getBoundingClientRect();const dx=e.clientX-r.left,dy=e.clientY-r.top;
  const move=ev=>{tr.style.transform='none';tr.style.bottom='auto';
   tr.style.left=Math.max(4,Math.min(window.innerWidth-r.width-4,ev.clientX-dx))+'px';
   tr.style.top=Math.max(4,Math.min(window.innerHeight-r.height-4,ev.clientY-dy))+'px';};
  const up=()=>{document.removeEventListener('pointermove',move);document.removeEventListener('pointerup',up);};
  document.addEventListener('pointermove',move);document.addEventListener('pointerup',up);});
 tr.addEventListener('dblclick',e=>{if(e.target.closest('button,input,a'))return;tr.style.left='';tr.style.top='';tr.style.bottom='';tr.style.transform='';});})();

function applyDockW(){try{const wpx=+localStorage.getItem('ctii.dockw')||0;const dw=document.getElementById('dockwrap');if(wpx&&dw){dw.style.width=wpx+'px';dw.style.flex='0 0 '+wpx+'px';}}catch(e){}}
(function(){const sp=document.getElementById('dockSplit');if(!sp)return;
 sp.addEventListener('pointerdown',e=>{e.preventDefault();const dw=document.getElementById('dockwrap');const startX=e.clientX,startW=dw.getBoundingClientRect().width;sp.classList.add('dragging');
  const move=ev=>{const w=Math.max(270,Math.min(640,startW+(ev.clientX-startX)));dw.style.width=w+'px';dw.style.flex='0 0 '+w+'px';};
  const up=ev=>{sp.classList.remove('dragging');document.removeEventListener('pointermove',move);document.removeEventListener('pointerup',up);
   try{localStorage.setItem('ctii.dockw',Math.round(dw.getBoundingClientRect().width));}catch(err){}
   if(typeof renderTierViz==='function')setTimeout(renderTierViz,30);if(map)setTimeout(()=>map.invalidateSize(),60);};
  document.addEventListener('pointermove',move);document.addEventListener('pointerup',up);});})();

function dockCard(cardId,btnId){const c=document.getElementById(cardId),b=document.getElementById(btnId);c.classList.remove('floating');c.style.left=c.style.top=c.style.right=c.style.width=c.style.height='';if(c._home){c._home.parent.insertBefore(c,c._home.next);c._home=null;}if(b){b.textContent='⛶';b.title='Pop out as a movable window';}
 const name=Object.keys(DOCKCARDS).find(n=>DOCKCARDS[n]===cardId);if(name)openDock(name,true);}
function cardDragStart(cardId,e){const c=document.getElementById(cardId);if(!c.classList.contains('floating'))return;if(e.target.closest('button'))return;const r=c.getBoundingClientRect();const dx=e.clientX-r.left,dy=e.clientY-r.top;
 const move=ev=>{c.style.right='';c.style.left=Math.max(4,Math.min(window.innerWidth-80,ev.clientX-dx))+'px';c.style.top=Math.max(4,Math.min(window.innerHeight-44,ev.clientY-dy))+'px';};
 const up=()=>{document.removeEventListener('pointermove',move);document.removeEventListener('pointerup',up);};
 document.addEventListener('pointermove',move);document.addEventListener('pointerup',up);}
// ---------- workbench dock ----------
const DOCKCARDS={model:'modelcard',basket:'basketCard',mapb:'mapbCard'};
let dockOpen=null;
function openDock(name,force){if(!DOCKCARDS[name])return;
 // Subsidy belongs to the Index section, Map builder to Explore. Swap rather than
 // open a panel that has nothing to act on.
 if(name==='basket'&&isCommPage(curPage))name='mapb';
 if(name==='mapb'&&!isCommPage(curPage))name='basket';
 const card=document.getElementById(DOCKCARDS[name]);
 if(card.classList.contains('floating')){card.style.zIndex=(window._topZ=(window._topZ||3500)+1);card.style.boxShadow='0 0 0 3px var(--pink)';setTimeout(()=>card.style.boxShadow='',600);return;}
 const _isOpen=dockOpen===name&&document.getElementById('dockwrap').classList.contains('open');if(_isOpen){if(!force){closeDock();return;}card.style.boxShadow='0 0 0 3px var(--pink)';setTimeout(()=>card.style.boxShadow='',600);return;}
 dockOpen=name;
 document.getElementById('dockwrap').classList.add('open');applyDockW();
 Object.entries(DOCKCARDS).forEach(([n,id])=>{const c=document.getElementById(id);if(c&&!c.classList.contains('floating'))c.classList.toggle('dockon',n===name);
   const b=document.getElementById('wb-'+n);if(b)b.classList.toggle('on',n===name);});
 try{localStorage.setItem('ctii.dock',name);}catch(e){}
 if(name==='basket')renderBasket();
 if(map)setTimeout(()=>map.invalidateSize(),80);}
function closeDock(){dockOpen=null;document.getElementById('dockwrap').classList.remove('open');
 Object.keys(DOCKCARDS).forEach(n=>{const b=document.getElementById('wb-'+n);if(b)b.classList.remove('on');});
 try{localStorage.setItem('ctii.dock','');}catch(e){}
 if(map)setTimeout(()=>map.invalidateSize(),80);}
function openTourFullEditor(){showPage('venues');}
function toggleRail(){}
function applyModelObj(c){if(!c)return;
 MODEL.geo=c.geo||'sa2';MODEL.on={em:!!c.on.em,seifa:!!c.on.seifa,rem:!!c.on.rem,dv2:!!c.on.dv2,db:!!c.on.db};MODEL.pct={em:+c.pct.em||0,seifa:+c.pct.seifa||0,rem:+c.pct.rem||0,dv2:+c.pct.dv2||0,db:+c.pct.db||0};MODEL.thr={high:+c.thr.high,med:+c.thr.med};MODEL.sub={floor:+c.sub.floor,ceil:+c.sub.ceil,full:+c.sub.full};MODEL.scoring=c.scoring||'anchored';setScoringButtons();
 document.querySelectorAll('#geo button').forEach(b=>b.classList.toggle('on',b.dataset.g===MODEL.geo));
 const gv=(i,val)=>{const e=document.getElementById(i);if(e&&val!=null&&!isNaN(val))e.value=val;};
 gv('tHigh',MODEL.thr.high);gv('tMed',MODEL.thr.med);gv('sFloor',Math.round(MODEL.sub.floor*100));gv('sCeil',Math.round(MODEL.sub.ceil*100));gv('sFull',MODEL.sub.full);
 buildInd();updateSubnote();recompute();}
function exitTour(){const t=activeTourObj();if(!t)return;
 if(tourDirty()){guardDirty(_exitTourNow);return;}
 openConfirm('Exit tour mode?','Deactivate “'+t.name+'” and return to free modelling. Your previous model will be restored. The tour itself is untouched.','Exit tour',_exitTourNow);}
function _exitTourNow(){const t=activeTourObj();if(!t)return;
 const name=t.name;const restore=modelBeforeTour?JSON.parse(JSON.stringify(modelBeforeTour)):null;
 curTour=null;curShow=null;curCompany=null;tourVenues=[];sources=[];
 try{localStorage.setItem('ctii.tour','');}catch(e){}
 if(restore){applyModelObj(restore);modelBeforeTour=null;}
 resetTourViewDefaults();
 renderTourPanel();renderTourVenues();renderBasket();render();
 toast('Left “'+esc(name)+'”'+(restore?' — your previous model is back.':'.'));}
function deactivateTour(){exitTour();}
function cfgEq(a,b){if(!a||!b)return false;try{return (a.geo||'sa2')===(b.geo||'sa2')&&(a.scoring||'anchored')===(b.scoring||'anchored')&&INDKEYS.every(k=>!!a.on[k]===!!b.on[k]&&(+a.pct[k]||0)===(+b.pct[k]||0))&&+a.thr.high===+b.thr.high&&+a.thr.med===+b.thr.med&&+a.sub.floor===+b.sub.floor&&+a.sub.ceil===+b.sub.ceil&&+a.sub.full===+b.sub.full;}catch(e){return false;}}
function renderContext(){const t=activeTourObj();
 const mEl=document.getElementById('ctxModelTxt'),tEl=document.getElementById('ctxTourTxt');
 if(!mEl)return;
 let mtxt='Custom model',frozen=false;
 const tm=t?(stagedModel||t.model):null;
 if(t&&tm&&cfgEq(MODEL,tm)){mtxt='Model: ★ frozen — '+t.name+(stagedModel?' (unsaved)':'');frozen=true;}
 else{const m=(typeof MODELS!=='undefined'?MODELS:[]).find(x=>cfgEq(MODEL,x.config));mtxt=m?('Model: '+m.name):'Model: Custom';}
 mtxt+=' · '+geoLabel().toUpperCase();
 mEl.textContent=mtxt;
 document.getElementById('ctxModel').classList.toggle('tourctx',frozen);
 if(t){const sh=SHOWS.find(s=>s.id===t.show_id);const co=sh?COMPANIES.find(c=>c.id===sh.company_id):null;
   tEl.textContent='Tour: '+((co?co.name+' · ':'')+t.name);
   document.getElementById('ctxTour').classList.add('tourctx');
   document.getElementById('ctxTourX').style.display='';}
 else{tEl.textContent='No active tour';document.getElementById('ctxTour').classList.remove('tourctx');document.getElementById('ctxTourX').style.display='none';}
 const st=document.getElementById('selTray');if(st)st.classList.toggle('tourctx',!!t);}
// ---------- toasts ----------
function toast(msg,undoCb,isErr){const box=document.getElementById('toasts');if(!box){if(isErr)alert(msg);return;}
 const el=document.createElement('div');el.className='toast'+(isErr?' err':'');
 el.innerHTML='<span>'+msg+'</span>'+(undoCb?'<button>Undo</button>':'');
 if(undoCb)el.querySelector('button').onclick=()=>{el.remove();undoCb();};
 box.appendChild(el);setTimeout(()=>{el.style.opacity='0';el.style.transition='opacity .4s';setTimeout(()=>el.remove(),420);},undoCb?7000:3800);}
// ---------- selection tray ----------
function renderTray(){const el=document.getElementById('selTray');if(!el)return;
 const explorer=(curPage==='venues'||curPage==='map'||curPage==='charts');
 const t0=activeTourObj();
 if(t0&&explorer){const T=tourTotals();const co=COMPANIES.find(c=>c.id===curCompany);
  const dirty=tourDirty();
  el.innerHTML=`<span class="trayname" title="${esc((co?co.name+' · ':'')+t0.name)}">${esc((co?co.name+' · ':'')+t0.name)}</span>
   <span style="margin-left:auto"></span>
   ${EDIT?`<button class="traybtn ${dirty?'pri':''}" id="traySave" ${dirty?'':'disabled'} style="${dirty?'':'opacity:.45;cursor:default'}" title="${dirty?'Save changes to this tour':'No unsaved changes'}" onclick="saveTour()">Save${dirty?' •':''}</button>`:''}
   ${EDIT?`<button class="traybtn" onclick="openPickModel()" title="Choose a saved model for this tour">⚙ Model</button><button class="traybtn" onclick="editTour()" title="Rename this tour">✎</button><button class="traybtn" onclick="deleteTour()" title="Delete this tour">🗑</button>`:''}
   <button class="trayclear" onclick="exitTour()" title="Deactivate this tour and restore your previous model">✕ Exit</button>`;
  el.classList.add('on');return;}
 if(!sel.size||!explorer){el.classList.remove('on');return;}
 let n=0,sub=0,child=0;const seen=new Set();
 sel.forEach(i=>{const v=V[i];if(!v)return;n++;const k=areaCode(v);if(k!=null&&!seen.has(k)){seen.add(k);child+=v.cChild||0;}if(v.cSub>0)sub+=basketFee*v.cSub;});
 const t=activeTourObj();
 const addAct=(t&&EDIT)?"addSelectedToTour()":"showPage('tours')";
 el.innerHTML=`<b>${n}</b> venue${n!=1?'s':''} selected · subsidy ${fmt$(sub)} · ${child.toLocaleString()} children
  <span style="margin-left:auto"></span>
  <button class="traybtn" onclick="openDock('basket',true)">Scenario ▸</button>
  <button class="traybtn pri" onclick="${addAct}">${t?('Add to '+esc(t.name)+' ▸'):'Add to tour ▸'}</button>
  <button class="trayclear" onclick="clearSel()">Clear</button>`;
 el.classList.add('on');}
// ---------- persistence & routing ----------
function saveFilters(){try{const o={q:document.getElementById('q')?document.getElementById('q').value:''};Object.keys(F).forEach(k=>o[k]=[...F[k]]);localStorage.setItem('ctii.filters',JSON.stringify(o));}catch(e){}}
function restoreFilters(){try{const o=JSON.parse(localStorage.getItem('ctii.filters')||'null');if(!o)return;
 if(o.q&&document.getElementById('q'))document.getElementById('q').value=o.q;
 Object.keys(F).forEach(k=>{F[k]=new Set(o[k]||[]);const box=document.getElementById(FMSID[k]);if(box){box.querySelectorAll('input').forEach(c=>c.checked=F[k].has(c.value));const l=document.getElementById(FMSID[k]+'_lbl');if(l)l.textContent=F[k].size?F[k].size+' selected':'All';}});}catch(e){}}
function routeOK(pg){return ['venues','map','charts','tours','about'].includes(pg)||(EXPLORE_ON&&isCommPage(pg));}
function restoreState(){let pg='venues';
 try{pg=(location.hash.match(/^#\/([a-z]+)/)||[])[1]||localStorage.getItem('ctii.page')||'venues';}catch(e){}
 try{const tid=+localStorage.getItem('ctii.tour')||0;
  if(tid){const t=TOURS.find(x=>x.id===tid);if(t){const sh=SHOWS.find(s=>s.id===t.show_id);curShow=t.show_id;curCompany=sh?sh.company_id:null;curTour=tid;applyTourViewDefaults();loadTourVenues(tid).then(()=>{if(t.model)applyTourModel();});}}
 }catch(e){}
 try{const dk=localStorage.getItem('ctii.dock');
  if(window.innerWidth>=600){if(dk&&DOCKCARDS[dk])openDock(dk);else if(dk===null&&window.innerWidth>=1280)openDock('model');}
 }catch(e){}
 showPage(routeOK(pg)?pg:'venues');}
window.addEventListener('hashchange',()=>{const pg=(location.hash.match(/^#\/([a-z]+)/)||[])[1];if(pg&&pg!==curPage&&routeOK(pg))showPage(pg);});
let _rsz;window.addEventListener('resize',()=>{clearTimeout(_rsz);_rsz=setTimeout(()=>{render();if(map)map.invalidateSize();},220);});
// ---------- tours (companies → shows → tours) ----------
let COMPANIES=[],SHOWS=[],TOURS=[],curCompany=null,curShow=null,curTour=null,modelBeforeTour=null;
function activeTourObj(){return TOURS.find(t=>t.id===curTour)||null;}
async function loadTours(){try{
  const [c,s,t]=await Promise.all([sbAll('companies','id,name,address'),sbAll('shows','id,company_id,title'),sbAll('tours','id,show_id,name,model,sources,default_fee,archived')]);
  COMPANIES=c;SHOWS=s;TOURS=t;COMPANIES.sort((a,b)=>(''+a.name).localeCompare(b.name));renderTourPanel();
 }catch(e){console.warn('tours not loaded (run tours.sql):',e);}}
function selectCompany(id){curCompany=id?+id:null;curShow=null;curTour=null;renderTourPanel();}
function selectShow(id){curShow=id?+id:null;curTour=null;renderTourPanel();}
function selectTour(id){guardDirty(()=>_selectTourNow(id));}
function _selectTourNow(id){curTour=id?+id:null;try{localStorage.setItem('ctii.tour',curTour||'');}catch(e){}loadTourVenues(curTour);const t=activeTourObj();if(t)applyTourViewDefaults();if(t&&t.model){applyTourModel();toast('“'+esc(t.name)+'” is now the active tour — its frozen model has been applied.');}else{renderTourPanel();if(t)toast('“'+esc(t.name)+'” is now the active tour.');}}
function renderTourPanel(){const el=document.getElementById('tourBody');if(!el)return;
 const RO=!EDIT;
 const compOpts='<option value="">— select company —</option>'+COMPANIES.map(c=>`<option value="${c.id}" ${c.id===curCompany?'selected':''}>${esc(c.name)}</option>`).join('');
 const shows=SHOWS.filter(s=>s.company_id===curCompany).sort((a,b)=>(''+a.title).localeCompare(b.title));
 const showOpts='<option value="">— select work —</option>'+shows.map(s=>`<option value="${s.id}" ${s.id===curShow?'selected':''}>${esc(s.title)}</option>`).join('');
 const tours=TOURS.filter(t=>t.show_id===curShow).sort((a,b)=>(''+a.name).localeCompare(b.name));
 const tourOpts='<option value="">— select tour —</option>'+tours.map(t=>`<option value="${t.id}" ${t.id===curTour?'selected':''}>${esc(t.name)}</option>`).join('');
 let h=`<div class="tourrow"><select onchange="selectCompany(this.value)">${compOpts}</select>${RO?'':`<button class="iconbtn2" title="New company" onclick="addCompany()">＋</button>`}${(!RO&&curCompany)?`<button class="iconbtn2" title="Edit company" onclick="editCompany()">✎</button><button class="iconbtn2" title="Delete company" onclick="deleteCompany()">✕</button>`:''}</div>`;
 h+=`<div class="tourrow"><select onchange="selectShow(this.value)" ${curCompany?'':'disabled'}>${showOpts}</select>${(!RO&&curCompany)?`<button class="iconbtn2" title="New work" onclick="addShow()">＋</button>`:''}${(!RO&&curShow)?`<button class="iconbtn2" title="Edit work" onclick="editShow()">✎</button><button class="iconbtn2" title="Delete work" onclick="deleteShow()">✕</button>`:''}</div>`;
 h+=`<div class="tourrow"><select onchange="selectTour(this.value)" ${curShow?'':'disabled'}>${tourOpts}</select>${(!RO&&curShow)?`<button class="iconbtn2" title="New tour" onclick="addTour()">＋</button>`:''}${(!RO&&curTour)?`<button class="iconbtn2" title="Edit tour" onclick="editTour()">✎</button><button class="iconbtn2" title="Delete tour" onclick="deleteTour()">✕</button>`:''}</div>`;
 const t=activeTourObj();
 if(t){const co=COMPANIES.find(c=>c.id===curCompany),sh=SHOWS.find(s=>s.id===curShow);
   const nV=tourVenues.length,nC=tourVenues.filter(x=>x.confirmed).length;
   const s2=!!(stagedModel||t.model),s3=nV>0,s4=s3&&nC>0;
   const cur=!s2?2:!s3?3:!s4?4:0;
   h+=`<div style="margin-top:10px;border-top:1px dashed var(--slate);padding-top:8px">
     <div style="font-family:'Charlie Kingdom';font-size:15px;color:var(--pink);line-height:1.2">${esc((co?co.name:'')+' · '+(sh?sh.title:'')+' · '+t.name)}</div>
     <ul class="tsteps">
       <li class="done" onclick="editTour()"><span class="stn">✓</span>Details<span class="stsub">edit ✎</span></li>
       <li class="${s2?'done':''} ${cur===2?'cur':''}" onclick="openPickModel()"><span class="stn">${s2?'✓':'2'}</span>Model${s2?' — frozen':''}<span class="stsub">${s2?'choose a different one…':'choose a saved model…'}</span></li>
     </ul>
     <div style="display:flex;gap:6px;margin-top:6px;flex-wrap:wrap">
       ${RO?'':`<button class="btn sec" style="padding:5px 9px;font-size:11.5px" onclick="saveModelToTour()">${s2?'Re-save current model to tour':'Save current model to tour'}</button>`}
       <button class="btn sec" style="padding:5px 9px;font-size:11.5px;border-color:var(--pink);color:var(--pink)" onclick="exitTour()" title="Deactivate this tour and return to free modelling">✕ Exit tour mode</button>
     </div>
   </div>`;}
 else {h+=`<div class="muted" style="font-size:10.5px;margin-top:8px">No tour is active — you're in free modelling mode. Pick a company, work and tour above to start building.</div>`;}
 el.innerHTML=h;}
function addCompany(){openModel('New company','','','Create',async(name,addr)=>{const {data,error}=await sbc.from('companies').insert({name,address:addr||null}).select('id,name,address').single();if(error){toast(error.message,null,true);return;}COMPANIES.push(data);COMPANIES.sort((a,b)=>(''+a.name).localeCompare(b.name));curCompany=data.id;curShow=curTour=null;renderTourPanel();},{sub:'Company name and (optionally) address.',namePlaceholder:'Company name',descPlaceholder:'Address (optional)'});}
function editCompany(){const c=COMPANIES.find(x=>x.id===curCompany);if(!c)return;openModel('Edit company',c.name,c.address||'','Save',async(name,addr)=>{const {error}=await sbc.from('companies').update({name,address:addr||null}).eq('id',c.id);if(error){toast(error.message,null,true);return;}c.name=name;c.address=addr;COMPANIES.sort((a,b)=>(''+a.name).localeCompare(b.name));renderTourPanel();},{sub:'Company name and address.',namePlaceholder:'Company name',descPlaceholder:'Address (optional)'});}
function deleteCompany(){const c=COMPANIES.find(x=>x.id===curCompany);if(!c)return;openConfirm('Delete company?','Deleting “'+c.name+'” also removes its works, tours and their venue lists. This cannot be undone.','Delete',async()=>{const {error}=await sbc.from('companies').delete().eq('id',c.id);if(error){toast(error.message,null,true);return;}const showIds=SHOWS.filter(s=>s.company_id===c.id).map(s=>s.id);COMPANIES=COMPANIES.filter(x=>x.id!==c.id);SHOWS=SHOWS.filter(s=>s.company_id!==c.id);TOURS=TOURS.filter(t=>!showIds.includes(t.show_id));curCompany=curShow=curTour=null;renderTourPanel();});}
function addShow(){if(!curCompany)return;openModel('New work / show','','','Create',async name=>{const {data,error}=await sbc.from('shows').insert({company_id:curCompany,title:name}).select('id,company_id,title').single();if(error){toast(error.message,null,true);return;}SHOWS.push(data);curShow=data.id;curTour=null;renderTourPanel();},{sub:'The title of the work.',showDesc:false,namePlaceholder:'Show title'});}
function editShow(){const s=SHOWS.find(x=>x.id===curShow);if(!s)return;openModel('Edit work',s.title,'','Save',async name=>{const {error}=await sbc.from('shows').update({title:name}).eq('id',s.id);if(error){toast(error.message,null,true);return;}s.title=name;renderTourPanel();},{showDesc:false,namePlaceholder:'Show title'});}
function deleteShow(){const s=SHOWS.find(x=>x.id===curShow);if(!s)return;openConfirm('Delete work?','Deleting “'+s.title+'” also removes its tours. This cannot be undone.','Delete',async()=>{const {error}=await sbc.from('shows').delete().eq('id',s.id);if(error){toast(error.message,null,true);return;}SHOWS=SHOWS.filter(x=>x.id!==s.id);TOURS=TOURS.filter(t=>t.show_id!==s.id);curShow=curTour=null;renderTourPanel();});}
function addTour(){if(!curShow)return;openModel('New tour','','','Create',async name=>{const {data,error}=await sbc.from('tours').insert({show_id:curShow,name,default_fee:12500}).select('id,show_id,name,model,sources,default_fee').single();if(error){toast(error.message,null,true);return;}TOURS.push(data);curTour=data.id;renderTourPanel();},{sub:'Name this tour, e.g. “2027 National Tour”.',showDesc:false,namePlaceholder:'Tour name'});}
function editTour(){const t=activeTourObj();if(t)openTourEdit(t.id);}
// ---- Edit tour details: company, work, tour name, default fee ----
let teTourId=null;
function openTourEdit(tourId){if(!EDIT){toast('Only admins can edit tours.',null,true);return;}
 const t=TOURS.find(x=>x.id===tourId);if(!t)return;teTourId=tourId;
 const sh=SHOWS.find(s=>s.id===t.show_id);
 teFill(sh?sh.company_id:(COMPANIES[0]&&COMPANIES[0].id),t.show_id);
 document.getElementById('te_name').value=t.name||'';
 document.getElementById('te_fee').value=t.default_fee??12500;
 document.getElementById('te_msg').textContent='';
 document.getElementById('tourEditModal').classList.add('open');}
function teFill(coId,shId){const co=document.getElementById('te_co'),shSel=document.getElementById('te_sh');
 co.innerHTML=COMPANIES.map(c=>`<option value="${c.id}" ${c.id===coId?'selected':''}>${esc(c.name)}</option>`).join('');
 const shows=SHOWS.filter(s=>s.company_id===+co.value).slice().sort((a,b)=>(''+a.title).localeCompare(b.title));
 shSel.innerHTML=shows.length?shows.map(s=>`<option value="${s.id}" ${s.id===shId?'selected':''}>${esc(s.title)}</option>`).join(''):'<option value="">This company has no works yet</option>';}
function teCoChanged(){teFill(+document.getElementById('te_co').value,null);}
function teRenameCompany(){const id=+document.getElementById('te_co').value;const c=COMPANIES.find(x=>x.id===id);if(!c)return;
 openModel('Rename company',c.name,c.address||'','Save',async(name,addr)=>{
  const {error}=await sbc.from('companies').update({name,address:addr||null}).eq('id',id);
  if(error){toast(error.message,null,true);return;}
  c.name=name;c.address=addr;COMPANIES.sort((a,b)=>(''+a.name).localeCompare(b.name));
  teFill(id,+document.getElementById('te_sh').value||null);renderToursPage();renderContext();
 },{sub:'Renaming changes this company everywhere it appears.',namePlaceholder:'Company name',descPlaceholder:'Address (optional)'});}
function teRenameShow(){const id=+document.getElementById('te_sh').value;const s=SHOWS.find(x=>x.id===id);if(!s)return;
 openModel('Rename work',s.title,'','Save',async name=>{
  const {error}=await sbc.from('shows').update({title:name}).eq('id',id);
  if(error){toast(error.message,null,true);return;}
  s.title=name;teFill(s.company_id,id);renderToursPage();
 },{showDesc:false,sub:'Renaming changes this work everywhere it appears.',namePlaceholder:'Show title'});}
async function saveTourEdit(){const t=TOURS.find(x=>x.id===teTourId);if(!t)return;
 const name=document.getElementById('te_name').value.trim();
 const shId=+document.getElementById('te_sh').value||null;
 const fee=Math.max(0,+document.getElementById('te_fee').value||0);
 const msg=document.getElementById('te_msg');msg.textContent='';
 if(!name){msg.textContent='Enter a tour name.';return;}
 if(!shId){msg.textContent='This company has no works yet — rename an existing work into place, or create one first.';return;}
 const {error}=await sbc.from('tours').update({name,show_id:shId,default_fee:fee}).eq('id',t.id);
 if(error){msg.textContent=error.message;return;}
 t.name=name;t.show_id=shId;t.default_fee=fee;
 if(curTour===t.id){const sh=SHOWS.find(s=>s.id===shId);curShow=shId;curCompany=sh?sh.company_id:null;}
 closeTourEdit();toast('Tour details saved.');
 renderToursPage();render();}
function closeTourEdit(){document.getElementById('tourEditModal').classList.remove('open');teTourId=null;}
function deleteTour(){const t=activeTourObj();if(!t)return;openConfirm('Delete tour?','Deleting “'+t.name+'” removes its venue list. This cannot be undone.','Delete',async()=>{const {error}=await sbc.from('tours').delete().eq('id',t.id);if(error){toast(error.message,null,true);return;}TOURS=TOURS.filter(x=>x.id!==t.id);curTour=null;renderTourPanel();});}
function applyTourModel(){const t=activeTourObj();if(!t||!t.model)return;const c=t.model;
 if(!modelBeforeTour)modelBeforeTour=JSON.parse(JSON.stringify(MODEL));
 MODEL.geo=c.geo||'sa2';MODEL.on={em:!!c.on.em,seifa:!!c.on.seifa,rem:!!c.on.rem,dv2:!!c.on.dv2,db:!!c.on.db};MODEL.pct={em:+c.pct.em||0,seifa:+c.pct.seifa||0,rem:+c.pct.rem||0,dv2:+c.pct.dv2||0,db:+c.pct.db||0};MODEL.thr={high:+c.thr.high,med:+c.thr.med};MODEL.sub={floor:+c.sub.floor,ceil:+c.sub.ceil,full:+c.sub.full};MODEL.scoring=c.scoring||'anchored';if(typeof setScoringButtons==='function')setScoringButtons();
 document.querySelectorAll('#geo button').forEach(b=>b.classList.toggle('on',b.dataset.g===MODEL.geo));
 const gv=(i,val)=>{const e=document.getElementById(i);if(e&&val!=null&&!isNaN(val))e.value=val;};
 gv('tHigh',MODEL.thr.high);gv('tMed',MODEL.thr.med);gv('sFloor',Math.round(MODEL.sub.floor*100));gv('sCeil',Math.round(MODEL.sub.ceil*100));gv('sFull',MODEL.sub.full);
 if(t.sources)sources=JSON.parse(JSON.stringify(t.sources));
 buildInd();updateSubnote();recompute();render();}
function renderPickList(q){const t=activeTourObj();if(!t)return;const body=document.getElementById('pickbody');
 q=(q||'').toLowerCase().trim();
 const cur=stagedModel||t.model;
 let list=MODELS.slice();
 if(q)list=list.filter(m=>(m.name||'').toLowerCase().includes(q)||(m.description||'').toLowerCase().includes(q));
 list.sort((a,b)=>{const ac=cur&&cfgEq(a.config,cur)?0:1,bc=cur&&cfgEq(b.config,cur)?0:1;if(ac!==bc)return ac-bc;return (''+a.name).localeCompare(b.name);});
 body.innerHTML=(list.length?list.map(m=>{const on=cur&&cfgEq(m.config,cur);
   return `<button class="btn ${on?'':'sec'}" style="text-align:left;padding:9px 12px;font-size:13px;display:block;width:100%" onclick="pickModelApply(${m.id})"><b>${esc(m.name)}</b>${on?' — current':''}${m.description?`<span style="display:block;font-weight:400;font-size:11px;margin-top:2px;opacity:.8">${esc(m.description)}</span>`:''}</button>`;}).join(''):(MODELS.length?'<div class="muted">No models match “'+esc(q)+'”.</div>':'<div class="muted">No saved models yet — build one in the Model panel and press “Save this model…”.</div>'));}
function openPickModel(){const t=activeTourObj();if(!t){toast('Select a tour first.',null,true);return;}
 const srch=document.getElementById('pickSearch');
 srch.value='';srch.style.display=MODELS.length>5?'':'none';
 renderPickList('');
 document.getElementById('pickmodal').classList.add('open');
 if(MODELS.length>5)setTimeout(()=>srch.focus(),40);}
function closePickModel(){document.getElementById('pickmodal').classList.remove('open');}
async function pickModelApply(id){const t=activeTourObj();const m=MODELS.find(x=>x.id===id);if(!t||!m)return;
 const curM=stagedModel||t.model;
 const doIt=async()=>{applyModel(id);await saveModelToTour(true);closePickModel();};
 if(curM&&!cfgEq(m.config,curM)){closePickModel();openConfirm('Change this tour’s model?','“'+t.name+'” currently uses a different frozen model. Applying “'+m.name+'” re-scores every venue and changes the subsidy amounts. You still need to press Save to commit.','Change model',doIt);return;}
 doIt();}
async function saveModelToTour(skipConfirm){if(!EDIT){toast('Only admins can change tours.',null,true);return;}const t=activeTourObj();if(!t){toast('Select a tour first.',null,true);return;}
 const curM=stagedModel||t.model;
 const doIt=()=>{stagedModel=JSON.parse(JSON.stringify(MODEL));stagedSources=JSON.parse(JSON.stringify(sources));
  renderTourPanel();renderContext();renderTray();toast('Model staged for “'+esc(t.name)+'” — press Save to commit.');};
 if(!skipConfirm&&curM&&!cfgEq(MODEL,curM)){openConfirm('Change this tour’s model?','“'+t.name+'” already has a frozen model. Replacing it re-scores every venue on the tour and changes the subsidy amounts. You still need to press Save to commit.','Change model',doIt);return;}
 doIt();}
// ---------- tour venues ----------
let tourVenues=[];
let tourBaseline=null,stagedModel=null,stagedSources=null;
function snapshotTour(){tourBaseline={venues:tourVenues.map(x=>({id:x.id,venue_id:x.venue_id,fee:x.fee||0,confirmed:!!x.confirmed}))};stagedModel=null;stagedSources=null;}
function tourDirty(){const t=activeTourObj();if(!t||!EDIT)return false;if(stagedModel||stagedSources)return true;if(!tourBaseline)return false;
 const cur=tourVenues;if(cur.length!==tourBaseline.venues.length)return true;
 const by={};tourBaseline.venues.forEach(b=>by[b.venue_id]=b);
 return cur.some(c=>{const b=by[c.venue_id];return !b||b.fee!==(c.fee||0)||b.confirmed!==!!c.confirmed;});}
async function saveTour(){const t=activeTourObj();if(!t||!EDIT)return false;
 try{
  const base=tourBaseline?tourBaseline.venues:[];
  const byB={};base.forEach(b=>byB[b.venue_id]=b);
  const byC={};tourVenues.forEach(c=>byC[c.venue_id]=c);
  const removed=base.filter(b=>!byC[b.venue_id]).map(b=>b.id).filter(Boolean);
  const added=tourVenues.filter(c=>!byB[c.venue_id]);
  const changed=tourVenues.filter(c=>{const b=byB[c.venue_id];return b&&(((c.fee||0)!==b.fee)||(!!c.confirmed!==b.confirmed));});
  if(removed.length){const {error}=await sbc.from('tour_venues').delete().in('id',removed);if(error)throw error;}
  if(added.length){const {error}=await sbc.from('tour_venues').insert(added.map(c=>({tour_id:t.id,venue_id:c.venue_id,fee:c.fee||0,subsidy_confirmed:!!c.confirmed})));if(error)throw error;}
  for(const c of changed){const rid=c.id!=null?c.id:(byB[c.venue_id]&&byB[c.venue_id].id);
   if(rid==null){const {error}=await sbc.from('tour_venues').insert({tour_id:t.id,venue_id:c.venue_id,fee:c.fee||0,subsidy_confirmed:!!c.confirmed});if(error)throw error;continue;}
   const {error}=await sbc.from('tour_venues').update({fee:c.fee||0,subsidy_confirmed:!!c.confirmed}).eq('id',rid);if(error)throw error;}
  if(stagedModel||stagedSources){const upd={};if(stagedModel)upd.model=stagedModel;if(stagedSources)upd.sources=stagedSources;
   const {error}=await sbc.from('tours').update(upd).eq('id',t.id);if(error)throw error;
   if(stagedModel)t.model=stagedModel;if(stagedSources)t.sources=stagedSources;stagedModel=null;stagedSources=null;}
  await loadTourVenues(t.id);render();toast('Tour saved.');return true;
 }catch(e){toast('Save failed: '+e.message,null,true);return false;}}
async function discardTourChanges(){const t=activeTourObj();stagedModel=null;stagedSources=null;if(t)await loadTourVenues(t.id);render();}
function guardDirty(cb){if(!tourDirty()){cb();return;}
 const m=document.getElementById('dirtymodal');m.classList.add('open');
 document.getElementById('dmSave').onclick=async()=>{m.classList.remove('open');if(await saveTour())cb();};
 document.getElementById('dmDiscard').onclick=async()=>{m.classList.remove('open');await discardTourChanges();cb();};
 document.getElementById('dmCancel').onclick=()=>m.classList.remove('open');}
async function loadTourVenues(tourId){tourVenues=[];if(tourId&&sbc){const {data,error}=await sbc.from('tour_venues').select('id,venue_id,fee,subsidy_confirmed').eq('tour_id',tourId);
 if(error)console.warn(error);else tourVenues=(data||[]).map(r=>{const v=V.find(x=>x.id===r.venue_id);return v?{id:r.id,venue_id:r.venue_id,fee:r.fee,confirmed:r.subsidy_confirmed,v}:null;}).filter(Boolean);}
 snapshotTour();
 renderTourVenues();renderTourBar();renderTourPanel();renderBasket();if(curPage==='map'&&map)paintMarkers();}
function addSelectedToTour(){if(!EDIT){toast('Only admins can build tours.',null,true);return;}const t=activeTourObj();if(!t){toast('Activate a tour from the Tours page first.',null,true);showPage('tours');return;}if(!sel.size){toast('Tick some venues in the list first.',null,true);return;}
 const have=new Set(tourVenues.map(x=>x.venue_id));let n=0;
 [...sel].map(i=>V[i]).filter(v=>v&&v.id&&!have.has(v.id)).forEach(v=>{tourVenues.push({id:null,venue_id:v.id,fee:t.default_fee||basketFee,confirmed:v.cTier==='High',v});n++;});
 if(!n){toast('Those venues are already on this tour.',null,true);return;}
 render();toast(n+' venue'+(n>1?'s':'')+' staged — press Save on the bar below to commit.');}
function setTourVenueFee(vid,val){const tv=tourVenues.find(x=>x.venue_id===vid);if(tv)tv.fee=Math.max(0,+val||0);render();}
// What the venue actually pays: fee minus the tour subsidy (subsidy counts once confirmed).
function tourNetFee(tv,v){const fee=tv.fee||0;const sub=(tv.confirmed&&v.cSub>0)?fee*v.cSub:0;return fee-sub;}
function toggleTourVenueConfirmed(vid,ch){const tv=tourVenues.find(x=>x.venue_id===vid);if(tv)tv.confirmed=ch;render();}
function removeTourVenue(vid){tourVenues=tourVenues.filter(x=>x.venue_id!==vid);render();}
function tourTotals(){let sub=0,child=0,conf=0;const seen=new Set();
 tourVenues.forEach(tv=>{const v=tv.v;const fee=tv.fee||0;if(tv.confirmed&&v.cSub>0){sub+=fee*v.cSub;conf++;}const k=areaCode(v);if(k!=null&&!seen.has(k)){seen.add(k);child+=v.cChild||0;}});
 return {sub,child,conf};}
let tvSort='index',tvSortDir=-1,tvfTier='',tvfState='',tvfConf='',tvGroup='';
function setTvSort(k){if(tvSort===k)tvSortDir*=-1;else{tvSort=k;tvSortDir=(k==='name'||k==='state'||k==='tier')?1:-1;}renderTourVenues();}
function setTvFilter(which,v){if(which==='tier')tvfTier=v;else if(which==='state')tvfState=v;else if(which==='conf')tvfConf=v;else tvGroup=v;renderTourVenues();}
function tvRow(x){const v=x.v;const amt=(x.confirmed&&v.cSub>0)?(x.fee||0)*v.cSub:0;
 return `<tr><td>${esc(v.name)}</td><td>${esc(v.state||'')}</td><td><span class="chip tier-${v.cTier}" style="font-size:9px;padding:1px 6px">${v.cTier}</span></td><td class="center">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</td><td><span class="tvfee">$<input type="number" value="${x.fee||0}" step="500" min="0" onchange="setTourVenueFee(${x.id},this.value)"></span></td><td class="center"><input type="checkbox" ${x.confirmed?'checked':''} onchange="toggleTourVenueConfirmed(${x.id},this.checked)"></td><td class="right">${amt?fmt$(amt):'–'}</td><td><button class="srcx" onclick="removeTourVenue(${x.id})" title="Remove from tour">✕</button></td></tr>`;}
function renderTourVenues(){const el=document.getElementById('tourVenuesBody');if(!el)return;el.innerHTML='';el.style.display='none';}
function renderTourBar(){const el=document.getElementById('tourBar');if(el)el.innerHTML='';}
function createTourReport(){const t=activeTourObj();if(!t){toast('Select a tour first.',null,true);return;}
 if(!tourVenues.length){toast('This tour has no venues yet.',null,true);return;}
 const co=COMPANIES.find(c=>c.id===curCompany),sh=SHOWS.find(s=>s.id===curShow);
 let n=tourVenues.length,confN=0,sub=0,child=0,gross=0;const seen=new Set();const byState={};const mapItems=[];const stateSub={};
 tourVenues.forEach(tv=>{const v=tv.v;const fee=tv.fee||0;gross+=fee;const isSub=(tv.confirmed&&v.cSub>0);if(v.ll)mapItems.push({ll:v.ll,sub:isSub});
   const s=isSub?fee*v.cSub:0;if(s>0)confN++;sub+=s;
   const st=v.state||'Unassigned';(byState[st]=byState[st]||[]).push({tv,s});stateSub[st]=(stateSub[st]||0)+s;
   const k=areaCode(v);if(k!=null&&!seen.has(k)){seen.add(k);child+=v.cChild||0;}});
 const pay=gross-sub;
 const states=Object.keys(byState).sort();const multi=true;const R=resolveSources(sub,stateSub);
 const den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0)||1;
 const wtxt=IND.filter(([k])=>MODEL.on[k]).map(([k,l,c,code])=>`${code} ${Math.round(MODEL.pct[k]/den*100)}%`).join(' · ')||'—';
 const dt=new Date().toLocaleDateString('en-AU',{day:'numeric',month:'long',year:'numeric'});
 const logo=(document.querySelector('.brandlogo')||{}).src||'';
 let vrows='';
 states.forEach(st=>{const arr=byState[st].slice().sort((a,b)=>(b.tv.v.cIndex||0)-(a.tv.v.cIndex||0));const stSub=arr.reduce((a,x)=>a+x.s,0);
   if(multi)vrows+=`<tr class="grp"><td colspan="5">${esc(st)} — ${arr.length} venue${arr.length!=1?'s':''} · subsidy ${fmt$(stSub)}</td></tr>`;
   arr.forEach(x=>{const v=x.tv.v;vrows+=`<tr><td>${esc(v.name)}</td>${multi?'':`<td>${esc(v.state||'')}</td>`}<td class="center">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</td><td class="center">${v.cTier}</td><td class="right">${fmt$(x.tv.fee||0)}</td><td class="right">${x.s?fmt$(x.s):'–'}</td></tr>`;});});
 const vhead=`<tr><th>Venue</th>${multi?'':'<th>State</th>'}<th class="center">Index</th><th>Tier</th><th class="right">Fee</th><th class="right">Subsidy</th></tr>`;
 const fundRows=R.rows.map(r=>`<tr><td>${esc(r.name)}</td><td class="right">${fmt$(r.amount)}</td></tr>`).join('')+(R.remaining>0.5?`<tr><td>Balance to be funded <span style="color:#6b7a80">(unallocated)</span></td><td class="right">${fmt$(R.remaining)}</td></tr>`:'');
 const html=`<div class="rpt">
   <div class="rpt-headbar">${logo?`<img class="rpt-logo" src="${logo}">`:''}<div class="rpt-title">${esc((co?co.name:'')+(sh?' · '+sh.title:''))}</div><div class="rpt-subt">${esc(t.name)} — tour subsidy proposal · ${dt}</div></div>
   <div class="rpt-body">
     <p>This proposal sets out the subsidy sought for <b>${esc(t.name)}</b>${sh?` (${esc(sh.title)})`:''}${co?` by ${esc(co.name)}`:''} — the venues on the tour, the children it reaches, and how the subsidy is funded.</p>
     <div class="rpt-hero">
       <div><div class="h pink">${fmt$(sub)}</div><div class="l">Subsidy sought</div></div>
       <div><div class="h">${fmt$(pay)}</div><div class="l">Presenter contribution</div></div>
       <div><div class="h">${fmt$(gross)}</div><div class="l">Total tour value</div></div>
       <div><div class="h">${n} <span style="font-size:15px">venues</span></div><div class="l">${confN} subsidised</div></div>
       <div><div class="h">${child.toLocaleString()}</div><div class="l">Children 0–14 reached</div></div>
       ${costPerChild(sub,child)?`<div class="cpc"><div class="h">${costPerChild(sub,child)}</div><div class="l">Subsidy per child</div></div>`:''}
     </div>
     ${costPerChild(sub,child)?`<p style="font-size:12.5px;color:#0F6E56"><b>${costPerChild(sub,child)} per child.</b> The subsidy of ${fmt$(sub)} reaches ${child.toLocaleString()} children aged 0–14 living in the communities on this tour.</p>`:''}
     <h3>Who pays</h3>
     ${rptStackBar([{label:'Subsidy',value:sub,color:'#EF476F'},{label:'Presenters',value:pay,color:'#118AB2'}])}
     <h3>Funding sources</h3>
     ${rptDonut(R.rows.map((r,i)=>({label:r.name,value:r.amount,color:['#EF476F','#118AB2','#5BC0BE','#FFD166','#9B5DE5','#F79256','#06D6A0'][i%7]})).concat(R.remaining>0.5?[{label:'Balance to be funded',value:R.remaining,color:'#C9D2D6'}]:[]))}
     <table><tbody>${fundRows}<tr class="grp"><td><b>Total subsidy sought</b></td><td class="right"><b>${fmt$(sub)}</b></td></tr></tbody></table>
     <p style="color:#6b7a80;font-size:11px">Gross presenter fees across the tour: ${fmt$(gross)}. Subsidy applies to confirmed High-tier venues only.</p>
     <h3>The model used</h3>
     <div class="settings">
       <div>Geography: <b>${geoLabel().toUpperCase()}</b></div>
       <div>Indicator weights: <b>${wtxt}</b></div>
       <div>Priority tiers: <b>High ≥ ${(+MODEL.thr.high).toFixed(1)}</b>, Medium ≥ ${(+MODEL.thr.med).toFixed(1)}</div>
       <div style="grid-column:1/-1">Subsidy: <b>${Math.round(MODEL.sub.floor*100)}% → ${Math.round(MODEL.sub.ceil*100)}%</b> across the High band, full at index ${(+MODEL.sub.full).toFixed(1)}+.</div>
     </div>
     ${tierReportSVG()}
     <h3>Where the tour goes</h3>
     <div style="margin:6px 0 4px">${ausTourMap(mapItems,400)}</div>
     <div class="rpt-legend"><span><i style="background:#EF476F"></i>Subsidised venue</span><span><i style="background:#118AB2"></i>On tour (no subsidy)</span></div>
     <h3>Subsidy by state</h3>
     ${rptHBars(states.filter(st=>stateSub[st]>0).map(st=>({label:st,value:stateSub[st],color:'#EF476F'})))}
     <h3>Venues by state</h3>
     <table><thead>${vhead}</thead><tbody>${vrows}</tbody></table>
     <div class="rpt-foot">Index scoring from AEDC 2024, ABS SEIFA 2021 (IRSD), ABS Remoteness Areas, ABS Census 2021 and Estimated Resident Population. Prepared with the National Children's Theatre Initiative.</div>
   </div>
 </div>`;
 document.getElementById('reportBody').innerHTML=html;document.getElementById('reportView').classList.add('open');document.getElementById('reportView').scrollTop=0;}
// ---------- Tours database / impact report page ----------
let ALLTV=[];
let toursView='list',tuPage=1,tuSize=20,tuCompany='',tuShow='',tuTour='',tuConfOnly=false,tuArchived=false;
async function loadAllTourVenues(){try{const data=await sbAll('tour_venues','id,tour_id,venue_id,fee,subsidy_confirmed');ALLTV=(data||[]).map(r=>{const v=V.find(x=>x.id===r.venue_id);return v?{id:r.id,tour_id:r.tour_id,fee:r.fee,confirmed:r.subsidy_confirmed,v}:null;}).filter(Boolean);}catch(e){console.warn('all tour_venues not loaded:',e);ALLTV=[];}}
function tourModelOf(t){return (t&&t.model)?t.model:MODEL;}
function tourAgg(t,confOnly){const m=tourModelOf(t);const geo=m.geo||'sa2';const tvs=ALLTV.filter(x=>x.tour_id===t.id);
 let venues=0,confirmed=0,subsidy=0,gross=0,child=0;const seen=new Set();const pts=[];
 tvs.forEach(x=>{const v=x.v;if(!v)return;const c=computeWith(v,m);const isSub=x.confirmed&&c.subsidy>0;const incl=confOnly?isSub:true;
   if(v.ll)pts.push({ll:v.ll,sub:isSub,name:v.name});
   if(!incl)return;venues++;const fee=x.fee||0;gross+=fee;if(isSub){confirmed++;subsidy+=fee*c.subsidy;}
   const code=geo==='sa3'?v.sa3code:v.sa2code;const ch=v[geo==='sa3'?'childSA3':'childSA2'];
   if(code!=null&&!seen.has(code)){seen.add(code);child+=ch?ch.t:0;}});
 return {venues,confirmed,subsidy,gross,child,pts,tvs};}
function filteredTours(){let list=TOURS.slice();
 if(!tuArchived)list=list.filter(t=>!t.archived);
 if(tuCompany){const showIds=new Set(SHOWS.filter(s=>s.company_id===+tuCompany).map(s=>s.id));list=list.filter(t=>showIds.has(t.show_id));}
 if(tuShow)list=list.filter(t=>t.show_id===+tuShow);
 if(tuTour)list=list.filter(t=>t.id===+tuTour);
 return list;}
let tuFiltOpen=false,tuSortK='subsidy',tuSortD=-1;
function toggleTourFilters(){tuFiltOpen=!tuFiltOpen;renderToursPage();}
function resetTuFilters(){tuCompany='';tuShow='';tuTour='';tuConfOnly=false;tuArchived=false;tuPage=1;renderToursPage();}
function tuFiltCount(){return (tuCompany?1:0)+(tuShow?1:0)+(tuTour?1:0)+(tuConfOnly?1:0)+(tuArchived?1:0);}
function tuChips(){let h='';
 if(tuCompany){const c=COMPANIES.find(x=>''+x.id===''+tuCompany);h+=`<span class="fchip2" onclick="setTuFilter('company','')">Company: <b>${esc(c?c.name:'?')}</b> ✕</span>`;}
 if(tuShow){const sh=SHOWS.find(x=>''+x.id===''+tuShow);h+=`<span class="fchip2" onclick="setTuFilter('show','')">Work: <b>${esc(sh?sh.title:'?')}</b> ✕</span>`;}
 if(tuTour){const t=TOURS.find(x=>''+x.id===''+tuTour);h+=`<span class="fchip2" onclick="setTuFilter('tour','')">Tour: <b>${esc(t?t.name:'?')}</b> ✕</span>`;}
 if(tuConfOnly)h+=`<span class="fchip2" onclick="setTuFilter('conf',false)">Confirmed only ✕</span>`;
 if(tuArchived)h+=`<span class="fchip2" onclick="setTuFilter('arch',false)">Including archived ✕</span>`;
 return h;}
function setTuSort(k){if(tuSortK===k)tuSortD*=-1;else{tuSortK=k;tuSortD=(['company','work','tour'].includes(k))?1:-1;}renderToursPage();}
function openNewTour(){if(!EDIT)return;
 const cs=document.getElementById('ntCompany');
 cs.innerHTML='<option value="">— select company —</option>'+COMPANIES.map(c=>`<option value="${c.id}">${esc(c.name)}</option>`).join('')+'<option value="__new">＋ New company…</option>';
 ntSyncWorks();document.getElementById('ntName').value='';document.getElementById('ntMsg').textContent='';
 document.getElementById('ntCompanyNew').style.display='none';document.getElementById('ntWorkNew').style.display='none';
 document.getElementById('newtourmodal').classList.add('open');}
function closeNewTour(){document.getElementById('newtourmodal').classList.remove('open');}
function ntSyncWorks(){const cid=document.getElementById('ntCompany').value;
 document.getElementById('ntCompanyNew').style.display=cid==='__new'?'':'none';
 const ws=document.getElementById('ntWork');
 const shows=(cid&&cid!=='__new')?SHOWS.filter(x=>x.company_id===+cid):[];
 ws.innerHTML='<option value="">— select work —</option>'+shows.map(x=>`<option value="${x.id}">${esc(x.title)}</option>`).join('')+'<option value="__new">＋ New work…</option>';
 document.getElementById('ntWorkNew').style.display='none';}
function ntSyncWorkNew(){document.getElementById('ntWorkNew').style.display=document.getElementById('ntWork').value==='__new'?'':'none';}
async function createNewTour(){const msg=document.getElementById('ntMsg');msg.textContent='';
 let cid=document.getElementById('ntCompany').value,wid=document.getElementById('ntWork').value;
 const cNew=(document.getElementById('ntCompanyNew').value||'').trim(),wNew=(document.getElementById('ntWorkNew').value||'').trim(),name=(document.getElementById('ntName').value||'').trim();
 if(!cid){msg.textContent='Pick a company (or create one).';return;}
 if(cid==='__new'&&!cNew){msg.textContent='Type the new company name.';return;}
 if(!wid){msg.textContent='Pick a work (or create one).';return;}
 if(wid==='__new'&&!wNew){msg.textContent='Type the new work title.';return;}
 if(!name){msg.textContent='Give the tour a name, e.g. “2027 National Tour”.';return;}
 const b=document.getElementById('ntBtn');b.disabled=true;b.textContent='Creating…';
 try{
  if(cid==='__new'){const {data,error}=await sbc.from('companies').insert({name:cNew}).select('id,name,address').single();if(error)throw error;COMPANIES.push(data);COMPANIES.sort((a,b2)=>(''+a.name).localeCompare(b2.name));cid=data.id;}
  if(wid==='__new'){const {data,error}=await sbc.from('shows').insert({company_id:+cid,title:wNew}).select('id,company_id,title').single();if(error)throw error;SHOWS.push(data);wid=data.id;}
  const {data,error}=await sbc.from('tours').insert({show_id:+wid,name,default_fee:12500,archived:false}).select('id,show_id,name,model,sources,default_fee,archived').single();if(error)throw error;
  TOURS.push(data);closeNewTour();renderToursPage();
  toast('“'+esc(name)+'” created — click it in the list to start building.');
 }catch(e){msg.textContent=e.message;}
 b.disabled=false;b.textContent='Create tour';}
function toggleArchiveTour(id){if(!EDIT)return;const t=TOURS.find(x=>x.id===id);if(!t)return;
 const go=async()=>{const {error}=await sbc.from('tours').update({archived:!t.archived}).eq('id',id);
  if(error){toast(error.message,null,true);return;}
  t.archived=!t.archived;
  if(t.archived&&curTour===id){curTour=null;tourVenues=[];stagedModel=null;stagedSources=null;try{localStorage.setItem('ctii.tour','');}catch(e){}render();}
  renderToursPage();toast(t.archived?'“'+esc(t.name)+'” archived — hidden unless you show archived tours.':'“'+esc(t.name)+'” restored.');};
 if(t.archived){go();return;}
 openConfirm('Archive this tour?','“'+t.name+'” will be hidden from the Tours list and left out of the headline totals. Nothing is deleted — tick “Show archived tours” in Filters to see it again.','Archive',go);}
function deleteTourById(id){if(!EDIT)return;const t=TOURS.find(x=>x.id===id);if(!t)return;
 const sh=SHOWS.find(x=>x.id===t.show_id);const co=sh?COMPANIES.find(c=>c.id===sh.company_id):null;
 openConfirm('Delete tour?','Deleting “'+((co?co.name+' · ':'')+t.name)+'” removes its venue list, fees and frozen model. This cannot be undone.','Delete',async()=>{
  const {error}=await sbc.from('tours').delete().eq('id',id);if(error){toast(error.message,null,true);return;}
  TOURS=TOURS.filter(x=>x.id!==id);ALLTV=ALLTV.filter(x=>x.tour_id!==id);
  if(curTour===id){curTour=null;tourVenues=[];stagedModel=null;stagedSources=null;try{localStorage.setItem('ctii.tour','');}catch(e){}}
  renderToursPage();render();toast('Tour deleted.');});}
async function toursPageReport(){const id=tuTour?+tuTour:(curTour||0);
 if(!id){toast('Pick a tour first — use the Tour filter, or activate one from the list.',null,true);if(!tuFiltOpen)toggleTourFilters();return;}
 await openTourFromList(id);}
function setToursView(v){toursView=v;renderToursPage();}
function setTuFilter(which,val){if(which==='company'){tuCompany=val;tuShow='';tuTour='';}else if(which==='show'){tuShow=val;tuTour='';}else if(which==='tour')tuTour=val;else if(which==='conf')tuConfOnly=val;else if(which==='arch')tuArchived=val;tuPage=1;renderToursPage();}
function setTuSize(v){tuSize=(v==='all')?Infinity:+v;tuPage=1;renderToursPage();}
function tuGoto(n){tuPage=n;renderToursPage();}
function renderToursPage(){const head=document.getElementById('toursHead');if(!head)return;
 const list=filteredTours();
 const rows=list.map(t=>{const a=tourAgg(t,tuConfOnly);const sh=SHOWS.find(s=>s.id===t.show_id);const co=sh?COMPANIES.find(c=>c.id===sh.company_id):null;return {t,a,co,sh};});
 const TT={tours:list.length,venues:0,confirmed:0,subsidy:0,gross:0,child:0};
 rows.forEach(r=>{TT.venues+=r.a.venues;TT.confirmed+=r.a.confirmed;TT.subsidy+=r.a.subsidy;TT.gross+=r.a.gross;});
 const childSeen=new Set();
 list.forEach(t=>{const m=tourModelOf(t);const geo=m.geo||'sa2';ALLTV.filter(x=>x.tour_id===t.id).forEach(x=>{const v=x.v;if(!v)return;const c=computeWith(v,m);if(tuConfOnly&&!(x.confirmed&&c.subsidy>0))return;const code=geo==='sa3'?v.sa3code:v.sa2code;if(code==null)return;const key=geo+':'+code;if(!childSeen.has(key)){childSeen.add(key);const ch=v[geo==='sa3'?'childSA3':'childSA2'];TT.child+=ch?ch.t:0;}});});
 const compOpts=`<option value="">All companies</option>`+COMPANIES.map(c=>`<option value="${c.id}" ${''+c.id===tuCompany?'selected':''}>${esc(c.name)}</option>`).join('');
 const shows=(tuCompany?SHOWS.filter(s=>s.company_id===+tuCompany):SHOWS).slice().sort((a,b)=>(''+a.title).localeCompare(b.title));
 const showOpts=`<option value="">All works</option>`+shows.map(s=>`<option value="${s.id}" ${''+s.id===tuShow?'selected':''}>${esc(s.title)}</option>`).join('');
 const toursForSel=list.slice().sort((a,b)=>(''+a.name).localeCompare(b.name));
 const tourOpts=`<option value="">All tours</option>`+toursForSel.map(t=>`<option value="${t.id}" ${''+t.id===tuTour?'selected':''}>${esc(t.name)}</option>`).join('');
 head.innerHTML=`
  <div class="topstats kpirow">
    <div class="tstat"><div class="tsv">${TT.tours}</div><div class="tsl">Tours</div></div>
    <div class="tstat"><div class="tsv">${TT.venues}</div><div class="tsl">Venue engagements</div></div>
    <div class="tstat"><div class="tsv">${TT.confirmed}</div><div class="tsl">Subsidised venues</div></div>
    <div class="tstat"><div class="tsv" style="color:var(--pink)">${fmt$(TT.subsidy)}</div><div class="tsl">Subsidy (confirmed)</div></div>
    <div class="tstat"><div class="tsv">${fmt$(TT.gross-TT.subsidy)}</div><div class="tsl">Presenter contribution</div></div>
    <div class="tstat"><div class="tsv" style="color:#118AB2">${TT.child.toLocaleString()}</div><div class="tsl">Children 0–14 reached</div></div>
  </div>
  <div class="xbar">
    <span class="xspacer"></span>
    <div class="fchipbar">${tuChips()}</div>
    <div class="viewswitch">
      <button data-tv="list" class="${toursView==='list'?'active':''}" onclick="setToursView('list')">List</button>
      <button data-tv="map" class="${toursView==='map'?'active':''}" onclick="setToursView('map')">Map</button>
      <button data-tv="analysis" class="${toursView==='analysis'?'active':''}" onclick="setToursView('analysis')">Analysis</button>
    </div>
    <button class="btn sec" style="padding:6px 12px;font-size:12px" onclick="toggleTourFilters()">Filters${tuFiltCount()?' ('+tuFiltCount()+')':''}</button>
    ${EDIT?`<button class="btn sec" style="padding:6px 12px;font-size:12px" onclick="openNewTour()">＋ New tour</button>`:''}
  </div>
  <div class="card" id="tourFilterCard" style="padding:10px 14px 12px;margin-bottom:18px;display:${tuFiltOpen?'block':'none'}">
    <div class="chead" style="cursor:default"><h3 style="margin:0">Filters</h3><span style="margin-left:auto;display:flex;gap:6px"><button class="iconbtn" title="Reset all filters" onclick="resetTuFilters()">⟳</button><button class="iconbtn" title="Close" onclick="toggleTourFilters()">✕</button></span></div>
    <div class="filters" style="padding:0;margin:10px 0 0">
      <div class="fg"><label>Company</label><select onchange="setTuFilter('company',this.value)" style="font-family:inherit;font-size:13px;padding:7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy)">${compOpts}</select></div>
      <div class="fg"><label>Work</label><select onchange="setTuFilter('show',this.value)" style="font-family:inherit;font-size:13px;padding:7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy)">${showOpts}</select></div>
      <div class="fg"><label>Tour</label><select onchange="setTuFilter('tour',this.value)" style="font-family:inherit;font-size:13px;padding:7px;border:1.5px solid var(--navy);border-radius:5px;background:#fff;color:var(--navy)">${tourOpts}</select></div>
      <div class="fg"><label>Subsidy</label><label style="display:flex;align-items:center;gap:6px;font-size:13px;text-transform:none;letter-spacing:0;color:var(--navy)"><input type="checkbox" ${tuConfOnly?'checked':''} onchange="setTuFilter('conf',this.checked)"> Confirmed only</label></div>
      <div class="fg"><label>Archived</label><label style="display:flex;align-items:center;gap:6px;font-size:13px;text-transform:none;letter-spacing:0;color:var(--navy)"><input type="checkbox" ${tuArchived?'checked':''} onchange="setTuFilter('arch',this.checked)"> Show archived tours</label></div>
      <div class="fg"><label>&nbsp;</label><button class="btn" onclick="toggleTourFilters()">Done</button></div>
    </div>
  </div>`;

 if(toursView==='map')renderToursMap(rows);
 else if(toursView==='analysis')renderToursAnalysis(rows,TT);
 else renderToursList(rows);}
function renderToursList(rows){const body=document.getElementById('toursBody');if(!body)return;
 const kf={company:r=>r.co?r.co.name:'',work:r=>r.sh?r.sh.title:'',tour:r=>r.t.name||'',venues:r=>r.a.venues,confirmed:r=>r.a.confirmed,subsidy:r=>r.a.subsidy,presenter:r=>r.a.gross-r.a.subsidy,children:r=>r.a.child}[tuSortK]||(r=>r.a.subsidy);
 rows=rows.slice().sort((x,y)=>{const A=kf(x),B=kf(y);if(typeof A==='string')return tuSortD*(''+A).localeCompare(''+B);return tuSortD*(A-B);});
 const total=rows.length;const size=(tuSize===Infinity)?(total||1):tuSize;const pages=Math.max(1,Math.ceil(total/size));if(tuPage>pages)tuPage=pages;
 const start=(tuSize===Infinity)?0:(tuPage-1)*tuSize;const end=(tuSize===Infinity)?total:Math.min(total,start+tuSize);const pageRows=rows.slice(start,end);
 let h=`<div class="card tblcard"><div class="tablewrap"><table class="tourstable"><thead><tr>${[['company','Company',''],['work','Work',''],['tour','Tour',''],['venues','Venues','center'],['confirmed','Subsidised','center'],['subsidy','Subsidy','right'],['presenter','Presenter','right'],['children','Children','center']].map(c=>`<th class="${c[2]}" style="cursor:pointer" onclick="setTuSort('${c[0]}')">${c[1]}${tuSortK===c[0]?(tuSortD<0?' ▾':' ▴'):''}</th>`).join('')}<th></th></tr></thead><tbody>`;
 if(!pageRows.length)h+='<tr><td colspan="9" style="padding:16px;color:var(--slate)">No tours match these filters.</td></tr>';
 pageRows.forEach(r=>{h+=`<tr class="${r.t.archived?'archrow':''}" onclick="activateTourFromList(${r.t.id})" style="cursor:pointer" title="Open as the active tour on the Venues tab"><td>${esc(r.co?r.co.name:'—')}</td><td>${esc(r.sh?r.sh.title:'—')}</td><td><b>${esc(r.t.name)}</b>${r.t.archived?'<span class="archbadge">Archived</span>':''}</td><td class="center">${r.a.venues}</td><td class="center">${r.a.confirmed}</td><td class="right" style="color:var(--pink);font-weight:700">${fmt$(r.a.subsidy)}</td><td class="right">${fmt$(r.a.gross-r.a.subsidy)}</td><td class="center" style="color:#118AB2">${r.a.child.toLocaleString()}</td><td class="center" style="white-space:nowrap"><button class="btn sec" style="padding:3px 8px;font-size:11px" onclick="event.stopPropagation();openTourFromList(${r.t.id})">Report</button>${EDIT?`<button class="iconbtn" style="margin-left:6px" title="Edit details — company, work, tour name, default fee" onclick="event.stopPropagation();openTourEdit(${r.t.id})"><svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block"><path d="M17 3a2.828 2.828 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5z"/></svg></button><button class="iconbtn" style="margin-left:6px" title="${r.t.archived?'Restore “'+esc(r.t.name)+'” — show it in the list and include it in the totals again':'Archive “'+esc(r.t.name)+'” — hide it from the list and leave it out of the totals. Nothing is deleted.'}" onclick="event.stopPropagation();toggleArchiveTour(${r.t.id})"><svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block">${r.t.archived?'<path d="M3 10h13a5 5 0 0 1 0 10h-6"/><polyline points="7 6 3 10 7 14"/>':'<rect x="3" y="4" width="18" height="4" rx="1"/><path d="M5 8v11a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8"/><line x1="10" y1="13" x2="14" y2="13"/>'}</svg></button><button class="iconbtn" style="margin-left:6px" title="Delete “${esc(r.t.name)}” permanently — this cannot be undone" onclick="event.stopPropagation();deleteTourById(${r.t.id})"><svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6M14 11v6"/><path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/></svg></button>`:''}</td></tr>`;});
 h+='</tbody></table></div></div>';
 const opts=[20,50,100].map(n=>`<option value="${n}" ${tuSize===n?'selected':''}>${n}</option>`).join('')+`<option value="all" ${tuSize===Infinity?'selected':''}>All</option>`;
 let pg='';if(pages>1){pg=`<div class="pbtns"><button onclick="tuGoto(1)" ${tuPage===1?'disabled':''}>« First</button><button onclick="tuGoto(${tuPage-1})" ${tuPage===1?'disabled':''}>‹ Prev</button><span style="padding:0 6px">Page <b>${tuPage}</b> of <b>${pages}</b></span><button onclick="tuGoto(${tuPage+1})" ${tuPage===pages?'disabled':''}>Next ›</button><button onclick="tuGoto(${pages})" ${tuPage===pages?'disabled':''}>Last »</button></div>`;}
 h+=`<div class="pager"><label>Show <select onchange="setTuSize(this.value)">${opts}</select> per page</label> <span>${total?`Showing <b>${start+1}–${end}</b> of <b>${total}</b> tours`:'No tours'}</span>${pg}</div>`;
 h+='<div class="muted" style="margin-top:8px">Click on tour to open.</div>';
 body.innerHTML=h;}
let toursMapObj=null;
function renderToursMap(rows){const body=document.getElementById('toursBody');if(!body)return;
 const pts=[];rows.forEach(r=>r.a.pts.forEach(p=>pts.push({ll:p.ll,sub:p.sub,name:p.name||'',tour:r.t.name})));
 let h='<div class="card" style="padding:0;overflow:hidden"><div id="tourmap" style="height:calc(100vh - 320px);min-height:420px"></div></div>';
 h+=`<div class="muted" style="margin-top:8px">${pts.length} venue engagement${pts.length!=1?'s':''} across ${rows.length} tour${rows.length!=1?'s':''}. Each dot is a venue on a tour — <b style="color:#EF476F">pink</b> draws a confirmed subsidy, <b style="color:#118AB2">blue</b> is on tour without subsidy. Overlapping dots mean multiple tours reach the same place.</div>`;
 body.innerHTML=h;
 if(toursMapObj){try{toursMapObj.remove();}catch(e){}toursMapObj=null;}
 setTimeout(()=>{try{
  toursMapObj=L.map('tourmap',{preferCanvas:true}).setView([-27,134],4);
  addBasemap(toursMapObj,12);
  const lg=L.layerGroup().addTo(toursMapObj);
  const draw=sub=>pts.filter(p=>!!p.sub===sub&&p.ll).forEach(p=>{L.circleMarker(p.ll,{radius:6,weight:1.5,color:'#073B4C',fillColor:sub?'#EF476F':'#118AB2',fillOpacity:1}).bindTooltip(`${p.name?p.name+' — ':''}${p.tour}${sub?' · subsidised':''}`).addTo(lg);});
  draw(false);draw(true);
  const lc=L.control({position:'bottomright'});lc.onAdd=()=>L.DomUtil.create('div');lc.addTo(toursMapObj);
  lc.getContainer().innerHTML='<div class="maplegend"><b>Tour venues</b><br><i style="background:#EF476F"></i>Subsidised<br><i style="background:#118AB2"></i>On tour (no subsidy)</div>';
  setTimeout(()=>toursMapObj.invalidateSize(),60);
 }catch(e){console.warn('tours map',e);}},30);}
function renderToursAnalysis(rows,TT){const body=document.getElementById('toursBody');if(!body)return;
 body.innerHTML=`<div class="chartsgrid">
   <div class="card chartbox"><h3>Subsidy by company</h3><canvas id="tcCompany"></canvas></div>
   <div class="card chartbox"><h3>Children 0–14 reached by company</h3><canvas id="tcChild"></canvas></div>
   <div class="card chartbox"><h3>Top tours by subsidy</h3><canvas id="tcTour"></canvas></div>
   <div class="card chartbox"><h3>Tour venues by priority tier</h3><canvas id="tcTier"></canvas></div>
   <div class="card chartbox"><h3>Confirmed vs full potential subsidy</h3><canvas id="tcConf"></canvas></div>
 </div>`;
 const byCo={};rows.forEach(r=>{const name=r.co?r.co.name:'—';const o=byCo[name]=byCo[name]||{sub:0,child:0};o.sub+=r.a.subsidy;o.child+=r.a.child;});
 const coNames=Object.keys(byCo).sort((a,b)=>byCo[b].sub-byCo[a].sub);
 mk('tcCompany','bar',{labels:coNames,datasets:[{data:coNames.map(n=>Math.round(byCo[n].sub)),backgroundColor:'#EF476F',borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});
 mk('tcChild','bar',{labels:coNames,datasets:[{data:coNames.map(n=>byCo[n].child),backgroundColor:'#118AB2',borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});
 const top=rows.slice().sort((a,b)=>b.a.subsidy-a.a.subsidy).slice(0,10).filter(r=>r.a.subsidy>0);
 mk('tcTour','bar',{labels:top.map(r=>r.t.name),datasets:[{data:top.map(r=>Math.round(r.a.subsidy)),backgroundColor:'#FFD166',borderColor:'#073B4C',borderWidth:1}]},{indexAxis:'y',plugins:{legend:{display:false}},scales:{x:{beginAtZero:true}}});
 const tierCount={High:0,Medium:0,Low:0};rows.forEach(r=>{const m=tourModelOf(r.t);r.a.tvs.forEach(x=>{const c=computeWith(x.v,m);if(tierCount[c.tier]!=null)tierCount[c.tier]++;});});
 mk('tcTier','doughnut',{labels:['High','Medium','Low'],datasets:[{data:[tierCount.High,tierCount.Medium,tierCount.Low],backgroundColor:[TIERCOL.High,TIERCOL.Medium,TIERCOL.Low],borderColor:'#fff',borderWidth:2}]},{plugins:{legend:{position:'bottom'}}});
 let potential=0,confirmed=0;rows.forEach(r=>{const m=tourModelOf(r.t);r.a.tvs.forEach(x=>{const c=computeWith(x.v,m);if(c.subsidy>0){const amt=(x.fee||0)*c.subsidy;potential+=amt;if(x.confirmed)confirmed+=amt;}});});
 mk('tcConf','bar',{labels:['Confirmed','Full potential'],datasets:[{data:[Math.round(confirmed),Math.round(potential)],backgroundColor:['#EF476F','#5BC0BE'],borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});}
async function loadTourAsActive(tourId){const t=TOURS.find(x=>x.id===tourId);if(!t)return null;const sh=SHOWS.find(s=>s.id===t.show_id);curShow=t.show_id;curCompany=sh?sh.company_id:null;curTour=tourId;try{localStorage.setItem('ctii.tour',tourId);}catch(e){}applyTourViewDefaults();await loadTourVenues(tourId);if(t.model)applyTourModel();renderTourPanel();return t;}
function openTourFromList(tourId){guardDirty(async()=>{const t=await loadTourAsActive(tourId);if(t)createTourReport();});}
function activateTourFromList(tourId){guardDirty(async()=>{const t=await loadTourAsActive(tourId);if(t)showPage('venues');});}
function toggleBasketFloat(){floatCard('basketCard','basketFloatBtn',380,88,400);renderBasket();}
function basketDragStart(e){cardDragStart('basketCard',e);}
function toggleTourFloat(){floatCard('tourCard','tourFloatBtn',160,60,420);renderTourPanel();renderTourVenues();}
function tourDragStart(e){cardDragStart('tourCard',e);}
function toggleModelFloat(){floatCard('modelcard','modelFloatBtn',300,70,560);}
function modelDragStart(e){cardDragStart('modelcard',e);}
// ---------- subsidy report (PDF) ----------
function closeReport(){document.getElementById('reportView').classList.remove('open');}
function tierReportSVG(markIdx){const W=620,H=64,ax=16;const x=v=>v/10*W;
 const med=+MODEL.thr.med,high=+MODEL.thr.high,full=Math.max(+MODEL.sub.full,high);
 const xm=x(med),xh=x(high),xf=x(full);const yF=H-MODEL.sub.floor*H,yC=H-MODEL.sub.ceil*H;
 let s=`<svg width="100%" viewBox="0 0 ${W} ${H+ax}" preserveAspectRatio="xMidYMid meet" style="border:1.5px solid #073B4C;border-radius:5px;max-width:620px">`;
 s+=`<rect x="0" y="0" width="${xm}" height="${H}" fill="#5BC0BE"/><rect x="${xm}" y="0" width="${xh-xm}" height="${H}" fill="#FFD166"/><rect x="${xh}" y="0" width="${W-xh}" height="${H}" fill="#EF476F"/>`;
 s+=`<polygon points="${xh},${H} ${xh},${yF} ${xf},${yC} ${W},${yC} ${W},${H}" fill="rgba(7,59,76,.55)" stroke="#073B4C" stroke-width="1.5"/>`;
 for(let i=0;i<=10;i++){const xi=x(i);s+=`<line x1="${xi}" y1="0" x2="${xi}" y2="${H}" stroke="rgba(7,59,76,.18)" stroke-width="0.6"/><text x="${xi}" y="${H+12}" font-size="9" fill="#4A5859" text-anchor="middle" font-family="Inter,sans-serif">${i}</text>`;}
 s+=`<circle cx="${xh}" cy="${yF}" r="4" fill="#fff" stroke="#073B4C" stroke-width="1.5"/><circle cx="${xf}" cy="${yC}" r="4" fill="#fff" stroke="#073B4C" stroke-width="1.5"/>`;
 if(markIdx!=null&&!isNaN(markIdx)){const xv=x(Math.max(0,Math.min(10,markIdx)));
  s+=`<line x1="${xv}" y1="0" x2="${xv}" y2="${H}" stroke="#fff" stroke-width="2.5" stroke-dasharray="4,3"/><circle cx="${xv}" cy="10" r="8" fill="#073B4C" stroke="#fff" stroke-width="2"/><text x="${xv}" y="13.5" font-size="9" font-weight="bold" fill="#fff" text-anchor="middle" font-family="Inter,sans-serif">${(+markIdx).toFixed(1)}</text>`;}
 s+='</svg>';
 return s;}
// ---- report chart helpers (inline SVG, print-safe) ----
function rptStackBar(items){const W=620,H=34;const tot=items.reduce((a,x)=>a+(x.value||0),0)||1;let xp=0,segs='',lbls='';
 items.filter(x=>x.value>0).forEach(x=>{const w=x.value/tot*W;
  segs+=`<rect x="${xp}" y="0" width="${w}" height="${H}" fill="${x.color}"/>`;
  if(w>70)lbls+=`<text x="${xp+w/2}" y="${H/2+4}" font-size="11" font-weight="bold" fill="#fff" text-anchor="middle" font-family="Inter,sans-serif">${x.label} ${fmt$(x.value)}</text>`;
  xp+=w;});
 const legend=items.map(x=>`<span style="display:inline-flex;align-items:center;gap:5px;margin-right:16px;font-size:11px;color:#4A5859"><i style="width:10px;height:10px;border-radius:2px;background:${x.color};display:inline-block"></i>${x.label}: <b style="color:#073B4C">${fmt$(x.value)}</b> (${Math.round(x.value/tot*100)}%)</span>`).join('');
 return `<svg width="100%" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet" style="border:1.5px solid #073B4C;border-radius:5px;max-width:620px">${segs}</svg><div style="margin-top:5px">${legend}</div>`;}
function rptDonut(items){const CX=70,CY=70,R1=64,R2=36;const tot=items.reduce((a,x)=>a+(x.value||0),0);if(tot<=0)return '';
 let a0=-Math.PI/2,paths='';
 const arcs=items.filter(x=>x.value>0);
 if(arcs.length===1){paths=`<circle cx="${CX}" cy="${CY}" r="${(R1+R2)/2}" fill="none" stroke="${arcs[0].color}" stroke-width="${R1-R2}"/>`;}
 else arcs.forEach(x=>{const a1=a0+x.value/tot*2*Math.PI;const large=(a1-a0)>Math.PI?1:0;
  const p=(r,a)=>`${CX+r*Math.cos(a)},${CY+r*Math.sin(a)}`;
  paths+=`<path d="M${p(R1,a0)} A${R1},${R1} 0 ${large} 1 ${p(R1,a1)} L${p(R2,a1)} A${R2},${R2} 0 ${large} 0 ${p(R2,a0)} Z" fill="${x.color}" stroke="#fff" stroke-width="1.5"/>`;a0=a1;});
 const legend=items.map(x=>`<div style="display:flex;align-items:center;gap:6px;font-size:11.5px;color:#4A5859;margin:3px 0"><i style="width:10px;height:10px;border-radius:2px;background:${x.color};display:inline-block;flex:0 0 auto"></i><span style="flex:1">${x.label}</span><b style="color:#073B4C">${fmt$(x.value)}</b><span>(${Math.round(x.value/tot*100)}%)</span></div>`).join('');
 return `<div style="display:flex;gap:20px;align-items:center;margin:6px 0"><svg width="140" height="140" viewBox="0 0 140 140" style="flex:0 0 auto">${paths}</svg><div style="flex:1;min-width:0">${legend}</div></div>`;}
function rptHBars(items,max,fmt){const W=620,BH=22,GAP=8,LW=210;fmt=fmt||(v=>fmt$(v));
 const mx=max||Math.max(...items.map(x=>x.value||0))||1;
 const H=items.length*(BH+GAP);let out='';
 items.forEach((x,i)=>{const y=i*(BH+GAP);const bw=Math.max(2,(x.value||0)/mx*(W-LW-70));
  out+=`<text x="${LW-8}" y="${y+BH/2+4}" font-size="11" fill="#073B4C" text-anchor="end" font-family="Inter,sans-serif">${x.label}</text>`;
  out+=`<rect x="${LW}" y="${y}" width="${bw}" height="${BH}" rx="3" fill="${x.color||'#118AB2'}" stroke="#073B4C" stroke-width="1"/>`;
  out+=`<text x="${LW+bw+8}" y="${y+BH/2+4}" font-size="11" font-weight="bold" fill="#073B4C" font-family="Inter,sans-serif">${fmt(x.value||0)}</text>`;});
 return `<svg width="100%" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet" style="max-width:620px">${out}</svg>`;}
function modelReportName(){const t=activeTourObj();const tm=t?(stagedModel||t.model):null;
 if(t&&tm&&cfgEq(MODEL,tm))return {name:'Frozen model — '+t.name,desc:'This model is frozen to the tour “'+t.name+'” so its numbers stay stable.'};
 const m=(typeof MODELS!=='undefined'?MODELS:[]).find(x=>cfgEq(MODEL,x.config));
 return m?{name:m.name,desc:m.description||''}:{name:'Custom model (unsaved)',desc:''};}
function createModelReport(){
 const nm=modelReportName();
 const dt=new Date().toLocaleDateString('en-AU',{day:'numeric',month:'long',year:'numeric'});
 const logo=(document.querySelector('.brandlogo')||{}).src||'';
 const den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0)||1;
 const weights=IND.filter(([k])=>MODEL.on[k]).map(([k,l,col])=>({label:l,value:Math.round(MODEL.pct[k]/den*100),color:col}));
 const offInd=IND.filter(([k])=>!MODEL.on[k]).map(([k,l])=>l);
 // venue outcomes under this model
 const scored=V.filter(v=>v.cIndex!=null);
 const hiV=scored.filter(v=>v.cTier==='High'),medV=scored.filter(v=>v.cTier==='Medium'),loV=scored.filter(v=>v.cTier==='Low');
 const elig=scored.filter(v=>v.cSub>0);
 const childHigh=uniqueChild(hiV),childAll=uniqueChild(scored);
 // subsidy ladder
 const ladder={};elig.forEach(v=>{const pc=Math.round(v.cSub*100);ladder[pc]=(ladder[pc]||0)+1;});
 const ladderRows=Object.keys(ladder).map(Number).sort((a,b)=>a-b).map(pc=>({label:pc+'% subsidy',value:ladder[pc],color:'#EF476F'}));
 // index distribution
 const bands=[];for(let b=0;b<10;b++){const n=scored.filter(v=>v.cIndex>=b&&v.cIndex<b+1).length;bands.push({label:b+'–'+(b+1),value:n,color:idxColor(b+0.5)});}
 // national areas
 let aHi=0,aMed=0,aLo=0,aCh=0;for(const code in SA2LOOK){const r=computeSA2(code);if(!r)continue;if(r.tier==='High'){aHi++;aCh+=r.ch||0;}else if(r.tier==='Medium')aMed++;else aLo++;}
 const fmtsub=[['Emotional Maturity (EM)','em','min(10, EM% ÷ 25.17 × 5) — EM% is the share of children developmentally vulnerable or at-risk on the AEDC emotional-maturity domain (2024); 25.17% is the national average.'],
  ['Disadvantage (D)','seifa','11 − IRSD decile — the ABS SEIFA 2021 decile flipped, so the most disadvantaged 10% of areas score 10.'],
  ['Remoteness (R)','rem','Major Cities 0 · Inner Regional 2.5 · Outer Regional 5 · Remote 7.5 · Very Remote 10 (ABS Remoteness Areas).'],
  ['Developmentally Vulnerable (DV2)','dv2','min(10, DV2% ÷ 12.46 × 5) — DV2% is the share vulnerable on two or more AEDC domains (2024); 12.46% is the national average.']].filter(x=>MODEL.on[x[1]]);
 const html=`<div class="rpt">
   <div class="rpt-headbar">${logo?`<img class="rpt-logo" src="${logo}">`:''}<div class="rpt-title">${esc(nm.name)}</div><div class="rpt-subt">Access Index model — technical specification · ${dt}</div></div>
   <div class="rpt-body">
     ${nm.desc?`<p>${esc(nm.desc)}</p>`:''}
     <p>This document specifies how the model scores every Australian community 0–10 for the relative priority of children's theatre support, how scores become priority tiers and subsidy rates, and what the model produces across the venue network.</p><p style="font-size:11px;color:#6b7a80">The Access Index indicates relative priority for children's theatre support. It does not measure delivered impact, guarantee benefit, or make any subsidy automatic; funding decisions also weigh delivery readiness and the available budget.</p>
     <div class="rpt-hero">
       <div><div class="h">${geoLabel().toUpperCase()}</div><div class="l">Geography</div></div>
       <div><div class="h">${weights.length}</div><div class="l">Indicators in use</div></div>
       <div><div class="h pink">${elig.length}</div><div class="l">Venues subsidised</div></div>
       <div><div class="h">${childHigh.toLocaleString()}</div><div class="l">Children 0–14 in High venue areas</div></div>
     </div>
     <h3>Indicator weights</h3>
     ${rptDonut(weights.map(w2=>({label:w2.label,value:w2.value,color:w2.color})))}
     ${offInd.length?`<p style="font-size:11px;color:#6b7a80">Switched off in this model: ${offInd.join(' · ')}.</p>`:''}
     <h3>How each indicator is scored (0–10)</h3>
     <table><thead><tr><th>Indicator</th><th>Sub-score formula</th></tr></thead><tbody>
     ${fmtsub.map(x=>`<tr><td style="white-space:nowrap"><b>${x[0]}</b></td><td style="font-size:11.5px">${x[2]}</td></tr>`).join('')}
     </tbody></table>
     <p style="font-size:11.5px">The Access Index is the weighted average of the active sub-scores. Where an indicator has no data for an area, it is skipped and the remaining weights re-balance.</p>
     <h3>Tiers &amp; subsidy</h3>
     <div class="settings">
       <div>Priority tiers: <b>High ≥ ${(+MODEL.thr.high).toFixed(1)}</b>, Medium ≥ ${(+MODEL.thr.med).toFixed(1)}</div>
       <div>Subsidy: <b>${Math.round(MODEL.sub.floor*100)}% → ${Math.round(MODEL.sub.ceil*100)}%</b>, full at index ${(+MODEL.sub.full).toFixed(1)}+, 5% steps, High tier only</div>
     </div>
     ${tierReportSVG()}
     <h3>What this model produces — venues</h3>
     ${rptDonut([{label:'High',value:hiV.length,color:'#EF476F'},{label:'Medium',value:medV.length,color:'#FFD166'},{label:'Low',value:loV.length,color:'#5BC0BE'}])}
     <p style="font-size:11.5px"><b>${elig.length}</b> of ${scored.length} scored venues qualify for subsidy. Their communities hold <b>${childHigh.toLocaleString()}</b> of the <b>${childAll.toLocaleString()}</b> children 0–14 across all venue communities.</p>
     ${ladderRows.length?`<h3>Subsidy ladder — venues at each rate</h3>${rptHBars(ladderRows,null,v2=>v2+' venue'+(v2!=1?'s':''))}`:''}
     <h3>Venue index distribution</h3>
     ${rptHBars(bands,null,v2=>v2+' venue'+(v2!=1?'s':''))}
     ${(()=>{if(!elig.length)return '';
       const byS={};elig.forEach(v=>{const st=v.state||'Unassigned';(byS[st]=byS[st]||[]).push(v);});
       const sts=Object.keys(byS).sort();
       let rows='';
       sts.forEach(st=>{const arr=byS[st].slice().sort((a,b)=>(b.cIndex||0)-(a.cIndex||0));
         const ch=uniqueChild(arr);
         rows+=`<tr class="grp"><td colspan="4">${esc(st)} — ${arr.length} venue${arr.length!=1?'s':''} · ${ch.toLocaleString()} children 0–14</td></tr>`;
         arr.forEach(v=>{rows+=`<tr><td>${esc(v.name)}</td><td class="center">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</td><td class="center">${v.cTier}</td><td class="right"><b>${Math.round(v.cSub*100)}%</b></td></tr>`;});});
       return `<h3>Venues subsidised under this model</h3>
        <p style="font-size:11.5px;color:#6b7a80;margin-bottom:6px">The ${elig.length} venue${elig.length!=1?'s':''} that would attract a subsidy, grouped by state and ordered by Access Index.</p>
        <table><thead><tr><th>Venue</th><th class="center">Index</th><th>Tier</th><th class="right">Subsidy</th></tr></thead><tbody>${rows}</tbody></table>`;})()}
     <h3>Across the nation</h3>
     <p style="font-size:12px">Under this model, <b>${aHi.toLocaleString()}</b> SA2 communities score High (home to ~<b>${aCh.toLocaleString()}</b> children 0–14), <b>${aMed.toLocaleString()}</b> Medium and <b>${aLo.toLocaleString()}</b> Low.</p>
     <div class="rpt-foot">Data: AEDC 2024 (emotional maturity, DV2), ABS SEIFA 2021 (IRSD), ABS Remoteness Areas, ABS Census 2021 &amp; Estimated Resident Population. Prepared with the National Children's Theatre Initiative — Theatre for Every Child.</div>
   </div>
 </div>`;
 document.getElementById('reportBody').innerHTML=html;document.getElementById('reportView').classList.add('open');document.getElementById('reportView').scrollTop=0;}
function createReport(){
 if(!sel.size){toast('Select some venues in the Venues list first.',null,true);return;}
 let n=0,elig=0,sub=0,child=0,gross=0;const seen=new Set();const byState={};const pts=[];const stateSub={};
 sel.forEach(i=>{const v=V[i];if(!v)return;n++;const k=areaCode(v);if(k!=null&&!seen.has(k)){seen.add(k);child+=v.cChild||0;}
   if(v.ll)pts.push(v.ll);
   const s=v.cSub>0?basketFee*v.cSub:0;if(s>0)elig++;sub+=s;gross+=basketFee;
   const st=v.state||'Unassigned';(byState[st]=byState[st]||[]).push(v);stateSub[st]=(stateSub[st]||0)+s;});
 const pay=gross-sub;const R=resolveSources(sub,stateSub);
 const states=Object.keys(byState).sort();const multi=states.length>1;
 const den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0)||1;
 const wtxt=IND.filter(([k])=>MODEL.on[k]).map(([k,l,c,code])=>`${code} ${Math.round(MODEL.pct[k]/den*100)}%`).join(' · ')||'—';
 const dt=new Date().toLocaleDateString('en-AU',{day:'numeric',month:'long',year:'numeric'});
 const logo=(document.querySelector('.brandlogo')||{}).src||'';
 let vrows='';
 states.forEach(st=>{const arr=byState[st].slice().sort((a,b)=>(b.cIndex||0)-(a.cIndex||0));
   const stSub=arr.reduce((a,v)=>a+(v.cSub>0?basketFee*v.cSub:0),0);
   if(multi)vrows+=`<tr class="grp"><td colspan="6">${esc(st)} — ${arr.length} venue${arr.length!=1?'s':''} · subsidy ${fmt$(stSub)}</td></tr>`;
   arr.forEach(v=>{const s=v.cSub>0?basketFee*v.cSub:0;
     vrows+=`<tr><td>${esc(v.name)}</td>${multi?'':`<td>${esc(v.state||'')}</td>`}<td>${esc(v.status||'')}</td><td class="center">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</td><td class="center">${v.cTier}</td><td class="right">${v.cSub?Math.round(v.cSub*100)+'%':'–'}</td><td class="right">${s?fmt$(s):'–'}</td></tr>`;});});
 const vhead=`<tr><th>Venue</th>${multi?'':'<th>State</th>'}<th>Status</th><th class="center">Index</th><th>Tier</th><th class="right">Subsidy</th><th class="right">Amount</th></tr>`;
 const fundRows=R.rows.map(r=>`<tr><td>${esc(r.name)}</td><td class="right">${fmt$(r.amount)}</td></tr>`).join('')+(R.remaining>0.5?`<tr><td>Balance to be funded <span style="color:#6b7a80">(unallocated)</span></td><td class="right">${fmt$(R.remaining)}</td></tr>`:'');
 const html=`<div class="rpt">
   <div class="rpt-headbar">${logo?`<img class="rpt-logo" src="${logo}">`:''}<div class="rpt-title">Children's Theatre Access Index</div><div class="rpt-subt">Subsidy investment proposal · ${dt}</div></div>
   <div class="rpt-body">
     <p>This proposal sets out the subsidy sought to bring professional children's theatre to <b>${n}</b> high-priority ${multi?'communities across '+states.length+' states/territories':'communities'}, and the children it would reach. Priorities are set by the Children's Theatre Access Index; the model and settings used are stated below.</p><p style="font-size:11px;color:#6b7a80">The Access Index indicates relative priority for children's theatre support. It does not measure delivered impact, guarantee benefit, or make any subsidy automatic; funding decisions also weigh delivery readiness and the available budget.</p>
     <div class="rpt-hero">
       <div><div class="h pink">${fmt$(sub)}</div><div class="l">Subsidy sought</div></div>
       <div><div class="h">${n}</div><div class="l">Venues supported${elig!==n?` · ${elig} funded`:''}</div></div>
       <div><div class="h">${child.toLocaleString()}</div><div class="l">Children 0–14 reached</div></div>
       ${costPerChild(sub,child)?`<div class="cpc"><div class="h">${costPerChild(sub,child)}</div><div class="l">Subsidy per child</div></div>`:''}
     </div>
     ${costPerChild(sub,child)?`<p style="font-size:12.5px;color:#0F6E56"><b>${costPerChild(sub,child)} per child.</b> The subsidy of ${fmt$(sub)} reaches ${child.toLocaleString()} children aged 0–14 living in the communities supported.</p>`:''}
     <h3>Who pays</h3>
     ${rptStackBar([{label:'Subsidy',value:sub,color:'#EF476F'},{label:'Presenters',value:pay,color:'#118AB2'}])}
     <h3>Funding sources</h3>
     ${rptDonut(R.rows.map((r,i)=>({label:r.name,value:r.amount,color:['#EF476F','#118AB2','#5BC0BE','#FFD166','#9B5DE5','#F79256','#06D6A0'][i%7]})).concat(R.remaining>0.5?[{label:'Balance to be funded',value:R.remaining,color:'#C9D2D6'}]:[]))}
     <table><tbody>${fundRows}<tr class="grp"><td><b>Total subsidy sought</b></td><td class="right"><b>${fmt$(sub)}</b></td></tr></tbody></table>
     <p style="color:#6b7a80;font-size:11px">Gross presenter fees across the package: ${fmt$(gross)} · venues contribute ${fmt$(pay)} · subsidy covers the balance.</p>
     <h3>The model used</h3>
     <div class="settings">
       <div>Geography: <b>${geoLabel().toUpperCase()}</b></div>
       <div>Indicator weights: <b>${wtxt}</b></div>
       <div>Priority tiers: <b>High ≥ ${(+MODEL.thr.high).toFixed(1)}</b>, Medium ≥ ${(+MODEL.thr.med).toFixed(1)}</div>
       <div>Assumed package fee: <b>${fmt$(basketFee)}</b></div>
       <div style="grid-column:1/-1">Subsidy: <b>${Math.round(MODEL.sub.floor*100)}% → ${Math.round(MODEL.sub.ceil*100)}%</b> across the High band, full at index ${(+MODEL.sub.full).toFixed(1)}+, in 5% steps.</div>
     </div>
     ${tierReportSVG()}
     <h3>Where these venues are</h3>
     <div style="margin:6px 0 4px">${ausMapSVG(pts,400)}</div>
     <h3>Venues supported${multi?' (by state)':''}</h3>
     <table><thead>${vhead}</thead><tbody>${vrows}</tbody></table>
     <div class="rpt-foot">Index scoring from AEDC 2024 (emotional maturity), ABS SEIFA 2021 (disadvantage), ABS Remoteness Areas, ABS Census 2021 and Estimated Resident Population. "Children reached" counts children aged 0–14 in the distinct areas served (each area once). Prepared with the National Children's Theatre Initiative.</div>
   </div>
 </div>`;
 document.getElementById('reportBody').innerHTML=html;
 document.getElementById('reportView').classList.add('open');
 document.getElementById('reportView').scrollTop=0;}
function createVenueReport(i){const v=V[i];if(!v)return;const g=v[MODEL.geo==='catch'?'sa2':MODEL.geo]||{};
 const feeEl=document.getElementById('fee');const fee=feeEl?(parseFloat(feeEl.value)||basketFee):basketFee;
 const subPct=v.cSub||0,disc=fee*subPct,net=fee-disc;
 const submap={em:g.em_sub,seifa:g.seifa_sub,rem:g.rem_sub,dv2:g.dv2_sub};
 const den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0)||1;
 const activeParts=IND.filter(([k])=>MODEL.on[k]&&submap[k]!=null).map(([k])=>`${(+submap[k]).toFixed(1)}×${Math.round(MODEL.pct[k]/den*100)}%`).join(' + ')||'—';
 const dt=new Date().toLocaleDateString('en-AU',{day:'numeric',month:'long',year:'numeric'});
 const logo=(document.querySelector('.brandlogo')||{}).src||'';
 const area=v.sa2name||'this community',ra=(g.ra||'').replace(' Australia','');
 const mrow=(l,d,sub)=>`<tr><td><b>${l}</b><br><span style="color:#6b7a80">${d}</span></td><td class="right">${sub!=null?(+sub).toFixed(1)+' / 10':'—'}</td></tr>`;
 let measures='';
 if(MODEL.on.em)measures+=mrow("Emotional Maturity (EM)",(g.em_pct!=null?(+g.em_pct).toFixed(1)+'% of local children developmentally vulnerable or at-risk (AEDC)':'—'),g.em_sub);
 if(MODEL.on.seifa)measures+=mrow('Disadvantage (D)','SEIFA decile '+(g.decile==null?'—':g.decile)+' (1 = most disadvantaged nationally)',g.seifa_sub);
 if(MODEL.on.rem)measures+=mrow('Remoteness (R)',(ra||'—'),g.rem_sub);
 if(MODEL.on.dv2)measures+=mrow('Developmentally Vulnerable (DV2)',(g.dv2_pct!=null?(+g.dv2_pct).toFixed(1)+'% of local children developmentally vulnerable on two or more AEDC domains':'—'),g.dv2_sub);
 const wtxt=IND.filter(([k])=>MODEL.on[k]).map(([k,l,c,code])=>`${code} ${Math.round(MODEL.pct[k]/den*100)}%`).join(' · ')||'—';
 const offer=subPct>0
   ? `<p>Because ${esc(area)} is a <b>${v.cTier}-priority</b> community, it qualifies for a subsidy of <b>${Math.round(subPct*100)}%</b> on the presenter fee.</p>
      <table><tbody>
        <tr><td>Full package fee</td><td class="right">${fmt$(fee)}</td></tr>
        <tr><td>Subsidy (${Math.round(subPct*100)}%)</td><td class="right" style="color:#0a8f6e">− ${fmt$(disc)}</td></tr>
        <tr class="grp"><td><b>Your net fee</b></td><td class="right"><b>${fmt$(net)}</b></td></tr>
      </tbody></table>
      <div style="border:1.5px solid var(--navy);border-radius:8px;padding:12px 16px;background:#fff;margin:8px 0 4px"><b>The producing company and touring artists are paid the full package fee.</b> The subsidy covers the discount, so the work is fully funded — your venue simply pays the reduced net fee above.</div>`
   : `<p>Under the current model, ${esc(area)} sits in the <b>${v.cTier}</b> tier and does not currently attract a subsidy. This summary is provided for context.</p>`;
 const html=`<div class="rpt">
   <div class="rpt-headbar">${logo?`<img class="rpt-logo" src="${logo}">`:''}<div class="rpt-title">Children's Theatre Access Index</div><div class="rpt-subt">Venue subsidy summary · ${dt}</div></div>
   <div class="rpt-body">
     <div style="display:flex;justify-content:space-between;gap:20px;align-items:flex-start;margin-bottom:12px">
       <div><h2 style="font-family:'Charlie Kingdom';font-size:24px;color:var(--navy);margin:0 0 2px">${esc(v.name)}</h2>
       <div style="color:#6b7a80;font-size:12px">${[v.state,ra,v.postcode?'postcode '+v.postcode:''].filter(Boolean).join(' · ')}</div></div>
       ${v.ll?`<div style="text-align:center;flex:none"><div style="width:150px">${ausMapSVG([v.ll],150)}</div><div style="font-size:10px;color:#6b7a80;margin-top:3px">Location in Australia</div></div>`:''}
     </div>
     <p>This summary explains the subsidy the National Children's Theatre Initiative is offering ${esc(v.name)} — why your community is a priority, how the figure is calculated, and how it is funded. It is intended to make the offer clear as we discuss bringing professional children's theatre to ${esc(area)}.</p>
     <h3>Why your community is a priority</h3>
     <p>The Children's Theatre Access Index scores every community in Australia from 0 to 10 for its relative priority for children's theatre support, using children's emotional development (AEDC), socio-economic disadvantage (ABS SEIFA) and remoteness.</p><p style="font-size:11px;color:#6b7a80">The Access Index indicates relative priority for children's theatre support. It does not measure delivered impact, guarantee benefit, or make any subsidy automatic; funding decisions also weigh delivery readiness and the available budget.</p>
     <div class="rpt-hero"><div><div class="h pink">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}<span style="font-size:15px"> / 10</span></div><div class="l">${esc(area)} — ${v.cTier} priority</div></div><div><div class="h">${(v.cChild||0).toLocaleString()}</div><div class="l">Children 0–14 in the area</div></div></div>
     ${rptHBars(IND.filter(([k])=>MODEL.on[k]&&{em:g.em_sub,seifa:g.seifa_sub,rem:g.rem_sub,dv2:g.dv2_sub}[k]!=null).map(([k,l,col])=>({label:l,value:+({em:g.em_sub,seifa:g.seifa_sub,rem:g.rem_sub,dv2:g.dv2_sub}[k]),color:col})),10,v2=>v2.toFixed(1)+' / 10')}
     <h3>How the score is calculated</h3>
     <p>Each measure becomes a 0–10 sub-score; the Index is the weighted average. Under the current model (${wtxt}):</p>
     <p style="font-size:14px"><b>Index = ${activeParts} = ${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</b></p>
     <p style="font-size:11.5px;color:#6b7a80;margin-bottom:4px">Where ${esc(v.name)} sits on the tier &amp; subsidy scale:</p>
     ${tierReportSVG(v.cIndex)}
     <h3>The subsidy offer</h3>
     ${offer}
     <h3>Funding</h3>
     <p>Funding is sourced via the National Children's Theatre Initiative.</p>
     <h3>What it delivers</h3>
     <p>This brings professional children's theatre to approximately <b>${(v.cChild||0).toLocaleString()}</b> children aged 0–14 in ${esc(area)} — supporting their emotional and social development, and giving local families access to high-quality live performance close to home.</p>
     <div class="rpt-foot">Scoring from AEDC 2024 (emotional maturity), ABS SEIFA 2021 (disadvantage), ABS Remoteness Areas and ABS Estimated Resident Population. Prepared with the National Children's Theatre Initiative — Theatre for Every Child.</div>
   </div>
 </div>`;
 document.getElementById('reportBody').innerHTML=html;
 document.getElementById('reportView').classList.add('open');
 document.getElementById('reportView').scrollTop=0;}
// ---------- visual tier / subsidy editor ----------
function pctX(v){return Math.max(0,Math.min(100,(+v)/10*100));}
function renderTierViz(){const t=document.getElementById('tvtrack');if(!t)return;
 const med=+MODEL.thr.med,high=+MODEL.thr.high,full=Math.max(+MODEL.sub.full,high);
 const xMed=pctX(med),xHigh=pctX(high),xFull=pctX(full);
 const setZ=(id,l,w)=>{const e=document.getElementById(id);if(e){e.style.left=l+'%';e.style.width=Math.max(0,w)+'%';}};
 setZ('tvz_low',0,xMed);setZ('tvz_med',xMed,xHigh-xMed);setZ('tvz_high',xHigh,100-xHigh);
 const pos=(id,x)=>{const e=document.getElementById(id);if(e)e.style.left=x+'%';};
 pos('tvh_med',xMed);pos('tvh_high',xHigh);pos('tvh_full',xFull);
 const yF=100-MODEL.sub.floor*100,yC=100-MODEL.sub.ceil*100;
 const poly=document.getElementById('tvrampfill');if(poly)poly.setAttribute('points',`${xHigh},100 ${xHigh},${yF} ${xFull},${yC} 100,${yC} 100,100`);
 const pf=document.getElementById('tvp_floor');if(pf){pf.style.left=xHigh+'%';pf.style.top=yF+'%';}
 const pc=document.getElementById('tvp_full');if(pc){pc.style.left=xFull+'%';pc.style.top=yC+'%';}}
let _tvRAF=false;
function tvApply(){if(_tvRAF)return;_tvRAF=true;requestAnimationFrame(()=>{_tvRAF=false;recompute();render();});}
function tvDrag(kind,ev){ev.preventDefault();const track=document.getElementById('tvtrack');if(!track)return;
 const move=e=>{const r=track.getBoundingClientRect();const cx=e.touches?e.touches[0].clientX:e.clientX;let v=(cx-r.left)/r.width*10;v=Math.round(v*10)/10;v=Math.max(0,Math.min(10,v));
   if(kind==='med'){v=Math.max(0,Math.min(v,MODEL.thr.high-0.1));MODEL.thr.med=v;const el=document.getElementById('tMed');if(el)el.value=v;}
   else if(kind==='high'){v=Math.max(MODEL.thr.med+0.1,v);MODEL.thr.high=v;if(MODEL.sub.full<v){MODEL.sub.full=v;const ef=document.getElementById('sFull');if(ef)ef.value=v;}const el=document.getElementById('tHigh');if(el)el.value=v;}
   else{v=Math.max(MODEL.thr.high,v);MODEL.sub.full=v;const el=document.getElementById('sFull');if(el)el.value=v;}
   updateSubnote();renderTierViz();tvApply();};
 const up=()=>{document.removeEventListener('pointermove',move);document.removeEventListener('pointerup',up);recompute();render();};
 document.addEventListener('pointermove',move);document.addEventListener('pointerup',up);move(ev);}
function tvDragY(kind,ev){ev.preventDefault();ev.stopPropagation();const track=document.getElementById('tvtrack');if(!track)return;
 const move=e=>{const r=track.getBoundingClientRect();const cy=e.touches?e.touches[0].clientY:e.clientY;let p=1-(cy-r.top)/r.height;p=Math.round(p*20)/20;p=Math.max(0,Math.min(1,p));
   if(kind==='floor'){p=Math.min(p,MODEL.sub.ceil);MODEL.sub.floor=p;const el=document.getElementById('sFloor');if(el)el.value=Math.round(p*100);}
   else{p=Math.max(p,MODEL.sub.floor);MODEL.sub.ceil=p;const el=document.getElementById('sCeil');if(el)el.value=Math.round(p*100);}
   updateSubnote();renderTierViz();tvApply();};
 const up=()=>{document.removeEventListener('pointermove',move);document.removeEventListener('pointerup',up);recompute();render();};
 document.addEventListener('pointermove',move);document.addEventListener('pointerup',up);move(ev);}
// ---------- website header: burger menu, accordion, year ----------
function setMobileMenu(open){const b=document.querySelector('[data-burger]'),m=document.getElementById('mobile-menu');if(!b||!m)return;
 b.setAttribute('aria-expanded',String(open));b.setAttribute('aria-label',open?'Close menu':'Open menu');m.hidden=!open;}
function closeMobileMenu(){setMobileMenu(false);}
(function(){const b=document.querySelector('[data-burger]'),m=document.getElementById('mobile-menu');
 if(b)b.addEventListener('click',()=>setMobileMenu(b.getAttribute('aria-expanded')!=='true'));
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&b&&b.getAttribute('aria-expanded')==='true'){setMobileMenu(false);b.focus();}if(e.key==='Escape')closeUserMenu();});
 if(m)m.addEventListener('click',e=>{
  const t=e.target.closest('.m-toggle');
  if(t){const open=t.getAttribute('aria-expanded')!=='true';
   m.querySelectorAll('.m-toggle').forEach(o=>{const on=(o===t&&open);o.setAttribute('aria-expanded',String(on));const l=document.getElementById(o.getAttribute('aria-controls')||'');if(l)l.hidden=!on;});return;}
  if(e.target.closest('a'))setMobileMenu(false);});
 document.querySelectorAll('[data-year]').forEach(e=>{e.textContent=new Date().getFullYear();});})();
// ---------- auth + venue editing ----------
const sbc=window.supabase?window.supabase.createClient(SB_URL,SB_KEY):null;
let SESSION=null, PROFILE=null, EDIT=false, editingId=null, editData=null, _booted=false, _recovery=false;
function authToken(){return SESSION?SESSION.access_token:SB_KEY;}
function refreshSBH(){SBH.Authorization='Bearer '+authToken();}
function renderAuth(){const el=document.getElementById('authbox');if(!el)return;
 const mg=document.getElementById('m-account'),ms=document.getElementById('m-sub-account');
 const items=[['Profile','openProfile()']].concat(EDIT?[['Users','openUsers()'],['@Audit'],['Location audit','openAudit()'],['Change log','openChangeLog()'],['Version history','openVersions()'],['Maintenance','openMaint()']]:[]).concat([['Log out','signOut()']]);
 if(SESSION){
  el.innerHTML=`<div class="repmenuwrap"><button type="button" class="header-cta" id="acctBtn" aria-haspopup="menu" aria-expanded="false" aria-controls="usermenu" onclick="event.stopPropagation();toggleUserMenu()">Account<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4 L6 8 L10 4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>
  <div class="repmenu" id="usermenu" style="min-width:180px">${items.map(i=>i[0][0]==='@'?`<div class="menugrp">${i[0].slice(1)}</div>`:`<button type="button" onclick="closeUserMenu();${i[1]}">${i[0]}</button>`).join('')}</div></div>`;
  if(ms){ms.innerHTML=items.map(i=>i[0][0]==='@'?`<div class="m-grp">${i[0].slice(1)}</div>`:`<button type="button" onclick="closeMobileMenu();${i[1]}">${i[0]}</button>`).join('');}
  if(mg)mg.hidden=false;}
 else{el.innerHTML='';if(mg)mg.hidden=true;if(ms)ms.innerHTML='';}}
function toggleUserMenu(){const m=document.getElementById('usermenu');if(m){const o=m.classList.toggle('open');const b=document.getElementById('acctBtn');if(b)b.setAttribute('aria-expanded',String(o));}}
function closeUserMenu(){const m=document.getElementById('usermenu');if(m)m.classList.remove('open');const b=document.getElementById('acctBtn');if(b)b.setAttribute('aria-expanded','false');}
document.addEventListener('click',e=>{if(!e.target.closest('#authbox'))closeUserMenu();});
// ---------- gate ----------
function gateHTML(inner){return `<div style="max-width:400px;width:100%"><div style="font-family:'Charlie Kingdom';font-size:26px;color:var(--navy);margin-bottom:4px">Children's Theatre Access <span style="color:var(--pink)">Index</span></div>${inner}</div>`;}
function showGate(mode,msg){const g=document.getElementById('gateView');const ft=document.querySelector('.site-footer');if(ft)ft.style.display=mode?'none':'';
 if(!mode){g.style.display='none';return;}
 g.style.display='flex';
 if(mode==='login')g.innerHTML=gateHTML(`
   <p style="font-size:13px;color:var(--slate);margin:0 0 16px">Sign in to continue. Access is by invitation — contact the Initiative team if you need an account.</p>
   <input type="email" id="gEmail" placeholder="Email" autocomplete="username" style="width:100%;font-family:inherit;font-size:14px;padding:11px 12px;border:1.5px solid var(--navy);border-radius:7px;margin-bottom:8px" onkeydown="if(event.key==='Enter')doLogin()">
   <input type="password" id="gPw" placeholder="Password" autocomplete="current-password" style="width:100%;font-family:inherit;font-size:14px;padding:11px 12px;border:1.5px solid var(--navy);border-radius:7px" onkeydown="if(event.key==='Enter')doLogin()">
   <div id="gMsg" class="authmsg err" style="min-height:18px">${msg||''}</div>
   <button class="btn" id="gBtn" style="width:100%;padding:11px" onclick="doLogin()">Sign in</button>
   <div style="margin-top:10px;text-align:center"><a style="font-size:11.5px;color:var(--slate);cursor:pointer;text-decoration:underline" onclick="showGate('forgot')">Forgotten your password?</a></div>`);
 else if(mode==='forgot')g.innerHTML=gateHTML(`
   <p style="font-size:13px;color:var(--slate);margin:0 0 14px">Enter your email and we'll send you a link to set a new password.</p>
   <input type="email" id="fgEmail" placeholder="Email" autocomplete="username" style="width:100%;font-family:inherit;font-size:14px;padding:11px 12px;border:1.5px solid var(--navy);border-radius:7px" onkeydown="if(event.key==='Enter')doForgot()">
   <div id="gMsg" class="authmsg" style="min-height:18px"></div>
   <button class="btn" id="gBtn" style="width:100%;padding:11px" onclick="doForgot()">Send reset link</button>
   <div style="margin-top:10px;text-align:center"><a style="font-size:11.5px;color:var(--slate);cursor:pointer;text-decoration:underline" onclick="showGate('login')">← Back to sign in</a></div>`);
 else if(mode==='pending')g.innerHTML=gateHTML(`
   <p style="font-size:13px;color:var(--slate)">Your account <b>${esc(SESSION.user.email)}</b> is awaiting approval. An administrator needs to grant you access.</p>
   <button class="btn sec" style="margin-top:10px" onclick="signOut()">Log out</button>`);
 else if(mode==='forcepw')g.innerHTML=gateHTML(`
   <p style="font-size:13px;color:var(--slate);margin:0 0 14px">${_recovery?'Set a new password to continue.':'Please set a new password before continuing.'}</p>
   <input type="password" id="gPw1" placeholder="New password (min 8 characters)" autocomplete="new-password" style="width:100%;font-family:inherit;font-size:14px;padding:11px 12px;border:1.5px solid var(--navy);border-radius:7px;margin-bottom:8px">
   <input type="password" id="gPw2" placeholder="Repeat new password" autocomplete="new-password" style="width:100%;font-family:inherit;font-size:14px;padding:11px 12px;border:1.5px solid var(--navy);border-radius:7px" onkeydown="if(event.key==='Enter')doForcePw()">
   <div id="gMsg" class="authmsg err" style="min-height:18px"></div>
   <button class="btn" id="gBtn" style="width:100%;padding:11px" onclick="doForcePw()">Set password</button>`);}
async function doLogin(){const email=(document.getElementById('gEmail').value||'').trim(),pw=document.getElementById('gPw').value;
 const b=document.getElementById('gBtn');b.disabled=true;b.textContent='Signing in…';
 const {error}=await sbc.auth.signInWithPassword({email,password:pw});
 if(error){b.disabled=false;b.textContent='Sign in';document.getElementById('gMsg').textContent=error.message;}}
async function doForgot(){const email=(document.getElementById('fgEmail').value||'').trim();const msg=document.getElementById('gMsg');
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){msg.className='authmsg err';msg.textContent='Enter a valid email address.';return;}
 const b=document.getElementById('gBtn');b.disabled=true;b.textContent='Sending…';
 const {error}=await sbc.auth.resetPasswordForEmail(email,{redirectTo:location.origin+location.pathname});
 b.disabled=false;b.textContent='Send reset link';
 msg.className='authmsg '+(error?'err':'ok');
 msg.textContent=error?error.message:'Reset link sent — check your email, then open the link on this device.';}
async function doForcePw(){const p1=document.getElementById('gPw1').value,p2=document.getElementById('gPw2').value;
 if(p1.length<8){document.getElementById('gMsg').textContent='Password must be at least 8 characters.';return;}
 if(p1!==p2){document.getElementById('gMsg').textContent='Passwords do not match.';return;}
 const b=document.getElementById('gBtn');b.disabled=true;b.textContent='Saving…';
 const {error}=await sbc.auth.updateUser({password:p1});
 if(error){b.disabled=false;b.textContent='Set password';document.getElementById('gMsg').textContent=error.message;return;}
 _recovery=false;
 if(PROFILE&&PROFILE.must_change_password){await sbc.from('profiles').update({must_change_password:false}).eq('id',SESSION.user.id);PROFILE.must_change_password=false;}
 gate();toast('Password updated.');}
async function loadProfile(){PROFILE=null;EDIT=false;if(!SESSION)return;
 try{const {data}=await sbc.from('profiles').select('id,email,name,role,must_change_password').eq('id',SESSION.user.id).single();
  PROFILE=data||null;EDIT=!!(PROFILE&&PROFILE.role==='admin');}catch(e){}}
async function gate(){refreshSBH();
 if(!SESSION){showGate('login');renderAuth();return;}
 await loadProfile();renderAuth();
 if(!PROFILE){showGate('pending');return;}
 if(_recovery||PROFILE.must_change_password){showGate('forcepw');return;}
 showGate(null);
 if(!_booted){_booted=true;boot();}
 else render();}
async function signOut(){if(sbc)await sbc.auth.signOut();SESSION=null;PROFILE=null;EDIT=false;editingId=null;curTour=null;location.reload();}
function initAuth(){if(!sbc){showGate('login','Auth library failed to load — check your connection.');return;}
 sbc.auth.getSession().then(({data})=>{SESSION=data.session;gate();});
 sbc.auth.onAuthStateChange((ev,s)=>{const had=!!SESSION;SESSION=s;refreshSBH();
  if(ev==='PASSWORD_RECOVERY')_recovery=true;
  if(!!s!==had||ev==='PASSWORD_RECOVERY'||ev==='SIGNED_IN')gate();});}
// ---------- profile modal ----------
function openProfile(){const m=document.getElementById('profilemodal');
 document.getElementById('pfName').value=(PROFILE&&PROFILE.name)||'';
 document.getElementById('pfEmail').textContent=SESSION.user.email;document.getElementById('pfRole').textContent=EDIT?'Admin':'Viewer';
 document.getElementById('pfPw1').value='';document.getElementById('pfPw2').value='';
 document.getElementById('pfMsg').textContent='';m.classList.add('open');}
function closeProfile(){document.getElementById('profilemodal').classList.remove('open');}
async function saveProfile(){const name=document.getElementById('pfName').value.trim();
 const p1=document.getElementById('pfPw1').value,p2=document.getElementById('pfPw2').value;const msg=document.getElementById('pfMsg');
 if(p1||p2){if(p1.length<8){msg.textContent='Password must be at least 8 characters.';return;}if(p1!==p2){msg.textContent='Passwords do not match.';return;}
  const {error}=await sbc.auth.updateUser({password:p1});if(error){msg.textContent=error.message;return;}}
 if(PROFILE&&name!==(PROFILE.name||'')){const {error}=await sbc.from('profiles').update({name}).eq('id',SESSION.user.id);if(error){msg.textContent=error.message;return;}PROFILE.name=name;}
 closeProfile();renderAuth();toast('Profile saved.');}
// ---------- users admin ----------
let USERS=[];
async function openUsers(){if(!EDIT)return;document.getElementById('usersmodal').classList.add('open');await loadUsers();}
function closeUsers(){document.getElementById('usersmodal').classList.remove('open');}
let usSortK='created',usSortD=1;
function setUsSort(k){if(usSortK===k)usSortD*=-1;else{usSortK=k;usSortD=1;}renderUsers();}
async function loadUsers(){const box=document.getElementById('usersList');box.innerHTML='<div class="muted">Loading…</div>';
 const {data,error}=await sbc.from('profiles').select('id,email,name,role,must_change_password,created_at').order('created_at');
 if(error){box.innerHTML='<div class="authmsg err">'+esc(error.message)+'</div>';return;}
 USERS=data||[];renderUsers();}
function renderUsers(){const box=document.getElementById('usersList');if(!box)return;
 const kf={name:u=>u.name||u.email||'',email:u=>u.email||'',role:u=>u.role||'',must:u=>u.must_change_password?0:1,created:u=>u.created_at||''}[usSortK];
 const list=USERS.slice().sort((a,b)=>{const A=kf(a),B=kf(b);if(typeof A==='string')return usSortD*(''+A).localeCompare(''+B);return usSortD*(A-B);});
 const th=(k,l)=>`<th style="cursor:pointer;white-space:nowrap" onclick="setUsSort('${k}')">${l}${usSortK===k?(usSortD<0?' ▾':' ▴'):''}</th>`;
 box.innerHTML=`<table class="userstable"><thead><tr>${th('name','Name')}${th('email','Email')}${th('role','Role')}${th('must','Pw change due')}${th('created','Added')}<th></th></tr></thead><tbody>`+
 list.map(u=>`<tr>
   <td><b>${esc(u.name||'—')}</b></td><td>${esc(u.email)}</td>
   <td><select title="Change role" onchange="setUserRole('${u.id}',this.value)" ${u.id===SESSION.user.id?'disabled title="You cannot change your own role"':''}>
     <option value="viewer" ${u.role==='viewer'?'selected':''}>Viewer</option>
     <option value="admin" ${u.role==='admin'?'selected':''}>Admin</option></select></td>
   <td class="center">${u.must_change_password?'Yes':''}</td>
   <td style="font-size:11px;color:var(--slate)">${u.created_at?new Date(u.created_at).toLocaleDateString('en-AU'):''}</td>
   <td style="white-space:nowrap"><button class="iconbtn" title="Send password reset email" onclick="resetUserPw('${esc(u.email)}')">✉</button>
   <button class="iconbtn" title="Revoke access — they can no longer sign in" onclick="revokeUser('${u.id}','${esc(u.email)}')" ${u.id===SESSION.user.id?'disabled':''}>✕</button></td>
 </tr>`).join('')+`</tbody></table>`||'<div class="muted">No users yet.</div>';}
async function setUserRole(id,role){const {error}=await sbc.from('profiles').update({role}).eq('id',id);
 if(error){toast(error.message,null,true);}else toast('Role updated.');loadUsers();}
async function resetUserPw(email){const {error}=await sbc.auth.resetPasswordForEmail(email,{redirectTo:location.origin+location.pathname});
 toast(error?error.message:'Reset email sent to '+email,null,!!error);}
function revokeUser(id,email){openConfirm('Revoke access?','“'+email+'” will no longer be able to sign in to the Index. You can re-add them later.','Revoke',async()=>{const {error}=await sbc.from('profiles').delete().eq('id',id);if(error){toast(error.message,null,true);return;}toast('Access revoked for '+email);loadUsers();});}
async function addUser(){const name=(document.getElementById('nuName').value||'').trim();const email=(document.getElementById('nuEmail').value||'').trim();
 const pw=document.getElementById('nuPw').value,role=document.getElementById('nuRole').value,mustCh=document.getElementById('nuMust').checked;
 const msg=document.getElementById('nuMsg');msg.textContent='';
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){msg.textContent='Enter a valid email.';return;}
 if(pw.length<8){msg.textContent='Temporary password must be at least 8 characters.';return;}
 const b=document.getElementById('nuBtn');b.disabled=true;b.textContent='Creating…';
 try{
  const tmp=window.supabase.createClient(SB_URL,SB_KEY,{auth:{persistSession:false,autoRefreshToken:false}});
  const {data,error}=await tmp.auth.signUp({email,password:pw});
  if(error)throw error;
  const uid=data.user&&data.user.id;if(!uid)throw new Error('User was not created — check that sign-ups are enabled in Supabase Auth settings.');
  const {error:e2}=await sbc.from('profiles').insert({id:uid,email,name:name||null,role,must_change_password:mustCh});
  if(e2)throw e2;
  document.getElementById('nuName').value='';document.getElementById('nuEmail').value='';document.getElementById('nuPw').value='';
  toast('User created. Give them their email + temporary password.');loadUsers();
 }catch(e){msg.textContent=e.message;}
 b.disabled=false;b.textContent='Add user';}
async function editVenue(i){if(!EDIT)return;editingId=i;editData=null;render();
 const {data,error}=await sbc.from('venues').select('id,name,state,status,postcode,address,lat,lng,active,notes').eq('id',V[i].id).single();
 if(error){toast('Could not load venue: '+error.message,null,true);editingId=null;render();return;}
 editData=data;render();}
function cancelEdit(){editingId=null;editData=null;render();}
function editorRowHtml(v){const d=editData;
 if(!d)return `<tr class="editrow"><td colspan="${cols.length+(activeTourObj()?4:1)}">Loading…</td></tr>`;
 const sts=[...new Set(V.map(x=>x.status).filter(Boolean))];if(d.status&&!sts.includes(d.status))sts.unshift(d.status);
 const STATES=['','NSW','VIC','QLD','SA','WA','TAS','NT','ACT'];if(d.state&&!STATES.includes(d.state))STATES.push(d.state);
 const esc=s=>(''+s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
 return `<tr class="editrow"><td colspan="${cols.length+(activeTourObj()?4:1)}"><div class="editform">
   <div><label>Status</label><select id="ef_status">${sts.map(s=>`<option ${s===d.status?'selected':''}>${esc(s)}</option>`).join('')}</select></div>
   <div><label>Venue name</label><input id="ef_name" value="${esc(d.name||'')}"></div>
   <div class="full" style="display:flex;gap:8px;align-items:flex-end"><div style="flex:1"><label>Address</label><input id="ef_address" value="${esc(d.address||'')}" placeholder="street address" onkeydown="if(event.key==='Enter'){event.preventDefault();efGeocode();}"></div><button class="btn sec efbtn" onclick="efGeocode()" title="Look the address up — fills state, postcode and coordinates">Find address</button></div>
   <div class="full"><div id="ef_geo" class="muted" style="font-size:11px"></div></div>
   <div><label>State</label><select id="ef_state">${STATES.map(s=>`<option value="${s}" ${s===(d.state||'')?'selected':''}>${s||'—'}</option>`).join('')}</select></div>
   <div><label>Postcode</label><input id="ef_postcode" value="${esc(d.postcode||'')}"></div>
   <div><label>Latitude</label><input id="ef_lat" type="number" step="0.0001" value="${d.lat==null?'':d.lat}"></div>
   <div><label>Longitude</label><input id="ef_lng" type="number" step="0.0001" value="${d.lng==null?'':d.lng}"></div>
   <div class="full"><label>Notes</label><textarea id="ef_notes" rows="2">${esc(d.notes||'')}</textarea></div>
   <div class="full"><label class="chk"><input id="ef_active" type="checkbox" ${d.active?'checked':''}> Active — shown in the venue list, charts and map</label></div>
   <div class="full" style="display:flex;gap:8px;justify-content:flex-end;align-items:center;flex-wrap:wrap"><span class="muted" style="margin-right:auto;font-size:11px">Scores &amp; census are computed — not editable here.</span><button class="btn sec efbtn" onclick="openAreaChecker('edit',${v._i})" title="Check the SA2/SA3 assignment on a map, and maintain the venue’s catchment">Maintain area</button><button class="btn sec efbtn" style="border-color:var(--pink);color:var(--pink)" onclick="deleteVenue(${v._i})">Delete</button><button class="btn sec efbtn" onclick="cancelEdit()">Cancel</button><button class="btn efbtn" onclick="saveVenue()">Save</button></div>
 </div></td></tr>`;}
const STATE_ABBR={'New South Wales':'NSW','Victoria':'VIC','Queensland':'QLD','South Australia':'SA','Western Australia':'WA','Tasmania':'TAS','Northern Territory':'NT','Australian Capital Territory':'ACT'};
async function geocodeAddress(q){
 if(!q||q.trim().length<4)return [];
 const url='https://nominatim.openstreetmap.org/search?format=json&limit=3&countrycodes=au&addressdetails=1&q='+encodeURIComponent(q.trim());
 try{const r=await fetch(url,{headers:{'Accept':'application/json'}});
  if(r.status===429||r.status===403||r.status>=500){const e=new Error('rate-limited');e.rateLimited=true;throw e;}
  if(!r.ok)return [];
  const j=await r.json();return (j||[]).map(x=>{const a=x.address||{};
   return {lat:+x.lat,lng:+x.lon,label:x.display_name,postcode:a.postcode||'',state:STATE_ABBR[a.state]||a.state||''};});}
 catch(e){if(e.rateLimited)throw e;console.warn('geocode',e);return [];}}
const POA2SA2=JSON.parse('__POA__');
let areaMap=null,areaState=null;
function openAreaChecker(mode,i){
 if(!SA2GEO||!SA2GEO.features||!SA2GEO.features.length){toast('Area boundaries are still loading \u2014 try again in a moment.',null,true);return;}
 const g=id=>document.getElementById(id);
 let lat,lng,pc,code,name;
 if(mode==='add'){lat=parseFloat(g('av_lat').value);lng=parseFloat(g('av_lng').value);pc=(g('av_postcode').value||'').trim();code=(g('av_sa2').value||'').trim();name=g('av_name').value||'New venue';}
 else{const v=V[i];if(!v)return;lat=v.ll?v.ll[0]:NaN;lng=v.ll?v.ll[1]:NaN;pc=v.postcode||'';code=v.sa2code;name=v.name;
  const la=g('ef_lat'),lo=g('ef_lng'),pf=g('ef_postcode');
  if(la&&la.value!=='')lat=parseFloat(la.value);if(lo&&lo.value!=='')lng=parseFloat(lo.value);if(pf)pc=pf.value||pc;}
 areaState={mode,i,code:(code&&SA2LOOK[code])?String(code):null,geo:'sa2',pc:(''+pc).trim(),catEdit:false,cat:new Set()};
 if(mode==='edit'&&V[i]&&CATCH[V[i].id])CATCH[V[i].id].forEach(c2=>areaState.cat.add(String(c2)));
 amCatButtons();
 document.getElementById('amName').textContent=name||'';
 document.getElementById('areamodal').classList.add('open');
 document.querySelectorAll('#amGeo button').forEach(b=>b.classList.toggle('on',b.dataset.g==='sa2'));
 setTimeout(()=>{
  if(!areaMap){
   areaMap=L.map('areamap',{preferCanvas:true});
   addBasemap(areaMap,14);
   window._amLayer=L.geoJSON(SA2GEO,{style:amStyle,onEachFeature:(f,l)=>{l.on('click',()=>amSelect(f.properties.c));}}).addTo(areaMap);
  }
  const start=(isFinite(lat)&&isFinite(lng))?[lat,lng]:[-27,134];
  if(window._amMarker)areaMap.removeLayer(window._amMarker);
  window._amMarker=L.marker(start,{draggable:true,icon:L.divIcon({className:'ampin',html:'<div class="ampin-dot" title="Drag me to the venue"></div>',iconSize:[20,20],iconAnchor:[10,10]})}).addTo(areaMap);
  window._amMarker.on('dragend',()=>{const pt=window._amMarker.getLatLng();const c=sa2FromLatLng(pt.lat,pt.lng);if(c)areaState.code=String(c);amRestyle();amInfo();});
  areaMap.setView(start,(isFinite(lat)&&isFinite(lng))?11:4);
  areaMap.invalidateSize();
  if(!areaState.code&&isFinite(lat)&&isFinite(lng)){const c=sa2FromLatLng(lat,lng);if(c)areaState.code=String(c);}
  amRestyle();amInfo();
 },80);}
function amCandidates(){const pc=areaState&&areaState.pc;if(!pc||!POA2SA2[pc])return [];
 return POA2SA2[pc].map(x=>{const k=x.split(':');return {c:k[0],r:+k[1]};});}
function amStyle(f){if(!areaState)return {color:'rgba(7,59,76,.3)',weight:.5,fillOpacity:.03};
 const c=String(f.properties.c);const sel=c===areaState.code;
 const inSA3=areaState.geo==='sa3'&&areaState.code&&c.slice(0,5)===String(areaState.code).slice(0,5);
 const cand=amCandidates().some(x=>x.c===c);
 const member=areaState.cat&&areaState.cat.has(c)&&c!==areaState.code;
 if(sel)return {color:'#073B4C',weight:2.2,fillColor:'#EF476F',fillOpacity:.45};
 if(member)return {color:'#B97E00',weight:1.8,fillColor:'#FFB703',fillOpacity:areaState.catEdit?.45:.32,dashArray:areaState.catEdit?'5,4':null};
 if(inSA3)return {color:'#073B4C',weight:1.4,fillColor:'#EF476F',fillOpacity:.16};
 if(cand)return {color:'#118AB2',weight:2.2,dashArray:'6,4',fillColor:'#118AB2',fillOpacity:.08};
 return {color:'rgba(7,59,76,.3)',weight:.5,fillColor:'#FFF8E7',fillOpacity:.03};}
function amRestyle(){if(window._amLayer)window._amLayer.setStyle(amStyle);}
function amSelect(code){code=String(code);if(!SA2LOOK[code]){toast('That area has no Index data.',null,true);return;}
 if(areaState.catEdit){
  if(code===areaState.code){toast('The venue\u2019s own SA2 is always part of its catchment.',null,true);return;}
  if(areaState.cat.has(code))areaState.cat.delete(code);else areaState.cat.add(code);
  amRestyle();amInfo();amCatButtons();return;}
 areaState.code=code;amRestyle();amInfo();}
function amSetGeo(g2){areaState.geo=g2;document.querySelectorAll('#amGeo button').forEach(b=>b.classList.toggle('on',b.dataset.g===g2));amRestyle();amInfo();}
function amZoom(code){if(!window._amLayer)return;let bb=null;window._amLayer.eachLayer(l=>{if(l.feature&&String(l.feature.properties.c)===String(code))bb=l.getBounds();});if(bb)areaMap.fitBounds(bb.pad(0.5));}
function sa3Members(prefix){return Object.keys(SA2LOOK).filter(c=>c.slice(0,5)===String(prefix));}
function sa3Children(prefix){return sa3Members(prefix).reduce((t,c)=>t+((SA2LOOK[c]&&SA2LOOK[c].ch)||0),0);}
function useSA3AsCatchment(){if(!EDIT||!areaState||!areaState.code)return;
 const prefix=String(areaState.code).slice(0,5);
 areaState.cat=new Set(sa3Members(prefix).filter(c=>c!==areaState.code));
 if(!areaState.catEdit)areaState.catEdit=true;
 amCatButtons();amRestyle();amInfo();
 toast('Catchment seeded with the '+(areaState.cat.size+1)+' communities of SA3 '+prefix+' \u2014 review in amber, then lock in.');}
function amCatButtons(){const st=areaState||{};const isEdit=st.mode==='edit'&&EDIT;
 const be=document.getElementById('amCatEdit'),bl=document.getElementById('amCatLock'),bc=document.getElementById('amCatClear'),bu=document.getElementById('amUseBtn');
 if(!be)return;
 be.style.display=isEdit?'':'none';
 be.textContent=st.catEdit?'Stop editing':'Edit catchment';
 bl.style.display=(isEdit&&st.catEdit)?'':'none';
 bl.textContent='Lock in catchment ('+((st.cat?st.cat.size:0)+1)+')';
 bc.style.display=(isEdit&&st.catEdit&&((st.cat&&st.cat.size)||(st.i!=null&&V[st.i]&&CATCH[V[st.i].id]&&CATCH[V[st.i].id].length)))?'':'none';
 if(bu)bu.style.display=st.catEdit?'none':'';}
function toggleCatEdit(){if(!EDIT)return;areaState.catEdit=!areaState.catEdit;amCatButtons();amRestyle();amInfo();}
async function lockCatchment(){if(!EDIT)return;const v=V[areaState.i];if(!v||!areaState.code){toast('Pick the venue\u2019s own SA2 first.',null,true);return;}
 const codes=[areaState.code,...areaState.cat].filter((x,ix,a)=>a.indexOf(x)===ix);
 try{
  let {error:e1}=await sbc.from('venue_catchments').delete().eq('venue_id',v.id);if(e1)throw e1;
  if(codes.length>1){const {error:e2}=await sbc.from('venue_catchments').insert(codes.map(c2=>({venue_id:v.id,sa2_code:c2})));if(e2)throw e2;
   CATCH[v.id]=codes;}
  else delete CATCH[v.id];
  areaState.catEdit=false;amCatButtons();amRestyle();amInfo();recompute();render();
  toast(codes.length>1?('Catchment locked in: '+codes.length+' communities for \u201c'+esc(v.name)+'\u201d.'):'Catchment cleared \u2014 back to the venue\u2019s own SA2.');
 }catch(e){toast('Could not save the catchment: '+e.message+(/.relation|does not exist/i.test(e.message||'')?' \u2014 run venue-catchments.sql in Supabase.':''),null,true);}}
async function clearCatchment(){if(!EDIT)return;areaState.cat=new Set();await lockCatchment();}
function amInfo(){const el=document.getElementById('amInfo');if(!el)return;const c=areaState.code;const cands=amCandidates();
 let h='';
 if(c){const f=areaFieldsFor(c);const idx=computeSA2(c);const L=SA2LOOK[c];
  const sa3v=areaState.geo==='sa3';
  const km=L?(sa3v?L.db3:L.db2):null, pdb=L?(sa3v?L.pdb3:L.pdb2):null;
  const kids=sa3v?sa3Children(c.slice(0,5)):(f?f.c2_t:null);
  const dec=sa3v?(f?f.sa3_decile:null):(f?f.sa2_decile:null);
  const emp=sa3v?(f?f.sa3_em_pct:null):(f?f.sa2_em_pct:null);
  const raRaw=sa3v?(f?f.sa3_ra:null):(f?f.sa2_ra:null);
  const ra=raRaw?String(raRaw).replace(' Australia','').replace(' of',''):null;
  h+=`<div class="amcard">
    <div class="amhead"><b>${f&&f.sa2_name?esc(f.sa2_name):'SA2 '+esc(c)}</b><span class="ammeta">SA2 ${esc(c)} \u00b7 SA3 ${c.slice(0,5)}${sa3v?' (showing SA3 catchment)':''}</span>
      ${idx?`<span class="amindex" style="background:${TIERCOL[idx.tier]}">${idx.idx.toFixed(1)} \u00b7 ${idx.tier}</span>`:''}</div>
    <div class="amtiles">
      <div class="amtile amdist"><div class="amv">${km!=null?((km<1?'<1':Math.round(km).toLocaleString())+' km'):'\u2014'}</div><div class="aml">to nearest venue${sa3v?' \u00b7 sa3':''}</div><div class="ams">${pdb!=null?('poorer access than '+Math.round(pdb*10)+'% of communities'):(km==null?'not computed yet \u2014 Audit \u2192 Maintenance':'')}</div></div>
      <div class="amtile"><div class="amv">${kids!=null?(+kids).toLocaleString():'\u2014'}</div><div class="aml">children 0\u201314${sa3v?' \u00b7 sa3':''}</div></div>
      <div class="amtile"><div class="amv">${dec!=null?dec:'\u2014'}</div><div class="aml">SEIFA decile${sa3v?' \u00b7 sa3':''}</div></div>
      <div class="amtile"><div class="amv" style="font-size:12px;padding-top:3px">${ra?esc(ra):'\u2014'}</div><div class="aml">remoteness${sa3v?' \u00b7 sa3':''}</div></div>
      <div class="amtile"><div class="amv">${emp!=null?(+emp).toFixed(1)+'%':'\u2014'}</div><div class="aml">EM at risk / vuln${sa3v?' \u00b7 sa3':''}</div></div>
    </div>
    ${(sa3v&&areaState.mode==='edit'&&EDIT)?`<div style="margin-top:8px"><button class="btn sec" style="border-color:#B97E00;color:#7A5200;padding:6px 12px;font-size:12px" onclick="useSA3AsCatchment()">Use this SA3\u2019s ${sa3Members(c.slice(0,5)).length} communities as the catchment</button><span class="muted" style="font-size:10.5px;margin-left:8px">seeds the catchment for review \u2014 nothing is saved until you lock in</span></div>`:''}
    </div>`;
  const catSet=areaState.cat||new Set();
  if(areaState.catEdit||catSet.size){
   const codes=[c,...catSet].filter((x,ix,a)=>a.indexOf(x)===ix);
   let n=0,d=0,ch=0;const members=[];
   let emN=0,emD=0,decN=0,decD=0,kmN=0,kmD=0,kmMin=null,kmMax=null;const raSet=new Set();
   codes.forEach(cd=>{const L2=SA2LOOK[cd];if(!L2)return;const r=computeSA2(cd);const w=(L2.ch&&L2.ch>0)?L2.ch:1;ch+=L2.ch||0;
    if(r&&r.idx!=null){n+=r.idx*w;d+=w;}
    const em=L2.e2!=null?Math.round(L2.e2/5*25.17*10)/10:null;
    const dec=L2.d2!=null?Math.round(11-L2.d2):null;
    const ra2=RAMAP[L2.r2]?String(RAMAP[L2.r2]).replace(' Australia','').replace(' of',''):null;
    const km2=L2.db2;
    if(em!=null){emN+=em*w;emD+=w;}
    if(dec!=null){decN+=dec*w;decD+=w;}
    if(km2!=null){kmN+=km2*w;kmD+=w;kmMin=kmMin==null?km2:Math.min(kmMin,km2);kmMax=kmMax==null?km2:Math.max(kmMax,km2);}
    if(ra2)raSet.add(ra2);
    members.push({cd,nm:L2.nm||('SA2 '+cd),ch:L2.ch||0,idx:r?r.idx:null,tier:r?r.tier:null,em,dec,ra:ra2,km:km2});});
   const agEm=emD?Math.round(emN/emD*10)/10:null;
   const agDec=decD?Math.round(decN/decD*10)/10:null;
   const agKm=kmD?Math.round(kmN/kmD):null;
   const raArr=[...raSet];const agRa=raArr.length===0?null:(raArr.length===1?raArr[0]:raArr.length+' classes');
   members.sort((a,b)=>(a.cd===c?-1:b.cd===c?1:(b.idx||0)-(a.idx||0)));
   const wIdx=d?Math.round(n/d*10)/10:null;const wTier=wIdx==null?null:(wIdx>=MODEL.thr.high?'High':wIdx>=MODEL.thr.med?'Medium':'Low');
   const own=computeSA2(c);const ownIdx=own?own.idx:null;const ownTier=own?own.tier:null;
   const delta=(wIdx!=null&&ownIdx!=null)?Math.round((wIdx-ownIdx)*10)/10:null;
   h+=`<div style="margin-top:8px;background:#FFF3D0;border:1.5px solid #B97E00;border-radius:8px;padding:8px 10px">
     <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:12px;color:#7A5200"><b>Catchment \u00b7 ${codes.length} communit${codes.length===1?'y':'ies'}</b>
       <span style="margin-left:auto">${ch.toLocaleString()} children 0\u201314</span></div>
     <div class="amaggs">
       <div class="amagg dist"><div class="v">${agKm!=null?agKm+' km':'\u2014'}</div><div class="l">to venue \u00b7 weighted${kmMin!=null&&kmMax!=null&&Math.round(kmMin)!==Math.round(kmMax)?' ('+Math.round(kmMin)+'\u2013'+Math.round(kmMax)+')':''}</div></div>
       <div class="amagg"><div class="v">${ch.toLocaleString()}</div><div class="l">children 0\u201314</div></div>
       <div class="amagg"><div class="v">${agEm!=null?agEm.toFixed(1)+'%':'\u2014'}</div><div class="l">EM at risk/vuln</div></div>
       <div class="amagg"><div class="v">${agDec!=null?agDec.toFixed(1):'\u2014'}</div><div class="l">SEIFA decile</div></div>
       <div class="amagg" title="${raArr.join(' \u00b7 ')}"><div class="v" style="font-size:10.5px;padding-top:2px">${agRa?esc(agRa):'\u2014'}</div><div class="l">remoteness</div></div>
       <div class="amagg"><div class="v">${codes.length}</div><div class="l">communities</div></div>
     </div>
     <div style="font-size:9px;color:#7A5200;margin-top:3px">Rates are child-weighted across the catchment \u00b7 distance from each community\u2019s centre</div>
     <div style="margin-top:6px;max-height:190px;overflow-y:auto;background:#fff;border:1px solid #E8D9AE;border-radius:6px">
       ${members.map(m2=>`<div class="amrow2" onclick="amZoom('${m2.cd}')" title="${esc(m2.nm)} \u00b7 click to zoom">
          <div class="l1">
            <span class="amrn">${esc(m2.nm)}</span>
            <span class="amridx" style="background:${m2.tier?TIERCOL[m2.tier]:'#ddd'}">${m2.idx!=null?m2.idx.toFixed(1):'\u2014'}</span>
            ${m2.cd===c?'<span class="amhome">HOME</span>':(areaState.catEdit?`<button class="amrx" title="Remove from catchment" onclick="event.stopPropagation();amSelect('${m2.cd}')">\u2715</button>`:'')}
          </div>
          <div class="l2">${m2.ch.toLocaleString()} kids \u00b7 EM ${m2.em!=null?m2.em.toFixed(1)+'%':'\u2014'} \u00b7 decile ${m2.dec!=null?m2.dec:'\u2014'} \u00b7 ${m2.ra||'\u2014'} \u00b7 ${m2.km!=null?(m2.km<1?'<1':Math.round(m2.km))+' km to venue':'distance not computed'}</div>
        </div>`).join('')}
     </div>
     <div class="amdelta">
       <span style="font-size:10px;font-weight:800;letter-spacing:.4px;color:var(--slate)">OWN SA2</span>
       <span class="big" style="color:var(--navy)">${ownIdx!=null?ownIdx.toFixed(1):'\u2014'}</span>
       ${ownTier?`<span class="amridx" style="background:${TIERCOL[ownTier]}">${ownTier}</span>`:''}
       <span style="font-size:16px;color:#B97E00">\u2192</span>
       <span style="font-size:10px;font-weight:800;letter-spacing:.4px;color:#7A5200">CATCHMENT</span>
       <span class="big" style="color:#7A5200">${wIdx!=null?wIdx.toFixed(1):'\u2014'}</span>
       ${wTier?`<span class="amridx" style="background:${TIERCOL[wTier]}">${wTier}</span>`:''}
       ${delta!=null&&delta!==0?`<span style="margin-left:auto;font-weight:800;font-size:12px;color:${delta>0?'#0F7B57':'var(--pink)'}">${delta>0?'+':''}${delta.toFixed(1)}</span>`:(delta===0?'<span style="margin-left:auto;font-size:11px;color:var(--slate)">no change</span>':'')}
     </div>
     ${wTier&&ownTier&&wTier!==ownTier?`<div style="font-size:10.5px;font-weight:700;color:var(--pink);margin-top:5px">Tier changes: ${ownTier} \u2192 ${wTier}${(ownTier==='High')!==(wTier==='High')?' \u2014 subsidy eligibility changes with it':''}</div>`:''}
     ${areaState.catEdit?`<div style="font-size:10.5px;color:#7A5200;margin-top:5px">Click areas on the map to add or remove them (amber), or \u2715 in the list. The venue\u2019s own SA2 is always included. Lock in to save.</div>`:`<div style="font-size:10.5px;color:#7A5200;margin-top:5px">Used by models with the Catchment geography. The venue\u2019s own SA2 stays the default elsewhere.</div>`}
   </div>`;}}
 else h+='<div class="muted" style="font-size:12px">No SA2 selected \u2014 drag the pin onto the venue, or click an area.</div>';
 if(areaState.pc)h+=`<div style="margin-top:6px;font-size:11px;color:var(--slate)">Postcode ${esc(areaState.pc)} ${cands.length?('overlaps '+cands.length+' scored SA2'+(cands.length>1?'s':'')+' \u2014 click to compare:'):'\u2014 no scored SA2 overlap on record.'}</div>`;
 if(cands.length)h+='<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:5px">'+cands.map(x=>`<button class="fchip2" style="${x.c===c?'background:var(--pink);color:#fff;border-color:var(--pink)':''}" onclick="amSelect('${x.c}');amZoom('${x.c}')">${x.c} \u00b7 ${Math.round(x.r*100)}%</button>`).join('')+'</div>';
 el.innerHTML=h;}
async function amGeocode(){const q=document.getElementById('amAddr').value;
 let hits=[];try{const r=await geocodeSmart(q);hits=r.hits;}catch(e){hits=[];}
 if(!hits.length){toast('Address not found.',null,true);return;}
 const h=hits[0];
 if(window._amMarker)window._amMarker.setLatLng([h.lat,h.lng]);
 areaMap.setView([h.lat,h.lng],13);
 const c=sa2FromLatLng(h.lat,h.lng);if(c){areaState.code=String(c);}
 amRestyle();amInfo();toast('Pin moved to: '+h.label.split(',').slice(0,3).join(','));}
let clogRows=[],clogOldest=null,clogTable='',clogQ='',clogSortK='at',clogSortD=-1,clogPage=1,clogSize=20,clogOpen=new Set();
const CLOG_FIELDS={sa2_code:'SA2',sa3_code:'SA3',sa2_em_pct:'EM % (SA2)',sa3_em_pct:'EM % (SA3)',sa2_decile:'D decile (SA2)',sa3_decile:'D decile (SA3)',sa2_ra:'Remoteness (SA2)',sa3_ra:'Remoteness (SA3)',subsidy_confirmed:'Subsidy confirmed',default_fee:'Default fee',must_change_password:'Password change due',sort_order:'Order'};
function clogFieldName(k){return CLOG_FIELDS[k]||k.replace(/_/g,' ');}
function clogVal(v){if(v===null||v===undefined)return '—';if(typeof v==='object')return JSON.stringify(v).slice(0,60)+(JSON.stringify(v).length>60?'…':'');return String(v);}
// ---------- Maintenance: Distance Barrier recomputation ----------
const DB_RULE='Venues with coordinates, excluding status Not active/Closed';
const DB_METHOD='Straight-line (great-circle) distance in km from each SA2 geometric centroid (app boundary file) to the nearest eligible venue. SA3 = child-population-weighted mean of member SA2 distances. Sub-score = mid-rank percentile, 0\u201310, higher = poorer access.';
let MAINT_RUNS;
function dbReady(){for(const k in SA2LOOK){return SA2LOOK[k].pdb2!=null;}return false;}
function venueRegisterSnapshot(){const el=V.filter(v=>v.ll&&v.ll.length===2&&!/not\s*active|closed/i.test(v.status||''));
 const key=el.map(v=>v.id+':'+(+v.ll[0]).toFixed(4)+':'+(+v.ll[1]).toFixed(4)).sort().join('|');
 let h=0;for(let i=0;i<key.length;i++){h=(h*31+key.charCodeAt(i))>>>0;}
 return {venues:el,count:el.length,hash:'v'+el.length+'-'+h.toString(36)};}
function polyCentroid(geom){if(!geom)return null;let rings=[];
 if(geom.type==='Polygon')rings=[geom.coordinates[0]];
 else if(geom.type==='MultiPolygon')rings=geom.coordinates.map(p=>p[0]);
 let best=null,bestA=0;
 for(const ring of rings){let a=0,cx=0,cy=0;
  for(let i=0;i<ring.length-1;i++){const f=ring[i][0]*ring[i+1][1]-ring[i+1][0]*ring[i][1];a+=f;cx+=(ring[i][0]+ring[i+1][0])*f;cy+=(ring[i][1]+ring[i+1][1])*f;}
  a=a/2;if(Math.abs(a)>Math.abs(bestA)){bestA=a;best=a!==0?[cy/(6*a),cx/(6*a)]:null;}}
 return best;} // returns [lat,lng]
function havKm(a,b){const R=6371,d=Math.PI/180;const dLat=(b[0]-a[0])*d,dLon=(b[1]-a[1])*d;
 const q=Math.sin(dLat/2)**2+Math.cos(a[0]*d)*Math.cos(b[0]*d)*Math.sin(dLon/2)**2;
 return 2*R*Math.asin(Math.sqrt(q));}
function midrankSubs(pairs){const vals=pairs.filter(p=>p[1]!=null).map(p=>p[1]);
 const sorted=vals.slice().sort((x,y)=>x-y);const n=sorted.length;const out={};
 pairs.forEach(([k,v])=>{if(v==null){out[k]=null;return;}
  let lo=0,hi=0;for(const x of sorted){if(x<v)lo++;else if(x===v)hi++;}
  out[k]=Math.round(((lo+0.5*hi)/n*100)/10*100)/100;});
 return out;}
async function openMaint(){if(!EDIT){toast('Only admins can open Maintenance.',null,true);return;}
 document.getElementById('maintmodal').classList.add('open');renderMaint();
 try{MAINT_RUNS=await sbAll('indicator_runs','id,indicator,run_at,user_email,venue_count,venue_rule,venue_hash,method,notes');}
 catch(e){MAINT_RUNS=null;}
 renderMaint();}
function closeMaint(){document.getElementById('maintmodal').classList.remove('open');}
function renderMaint(){const el=document.getElementById('maintBody');if(!el)return;
 const snap=venueRegisterSnapshot();
 const runs=(MAINT_RUNS||[]).filter(r=>r.indicator==='db').sort((a,b)=>(''+b.run_at).localeCompare(''+a.run_at));
 const last=runs[0];
 let st,col;
 if(MAINT_RUNS===null){st='Run distance-barrier.sql in Supabase first \u2014 the run log and DB columns are not set up yet.';col='var(--pink)';}
 else if(!last&&!dbReady()){st='Not yet computed.';col='var(--slate)';}
 else if(last&&last.venue_hash===snap.hash){st='Up to date with the current venue register.';col='#0F7B57';}
 else{st='The venue register has changed since the last computation \u2014 recompute recommended.';col='var(--pink)';}
 el.innerHTML=`
  <div class="card" style="box-shadow:none;border:1.5px solid var(--navy);padding:12px 14px;margin-bottom:10px">
   <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-family:'Charlie Kingdom';font-size:15px;color:var(--navy)">Distance Barrier (DB)</b>
     <span style="font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:var(--pink);border:1.2px solid currentColor;border-radius:10px;padding:1px 8px">experimental \u00b7 pilot register</span></div>
   <div style="font-size:12px;color:${col};font-weight:700;margin:6px 0">${st}</div>
   <div style="font-size:11.5px;color:var(--slate);line-height:1.5">
     Eligible venues now: <b>${snap.count}</b> \u00b7 register fingerprint <b>${snap.hash}</b><br>
     ${last?`Last computed <b>${fmtDate(last.run_at)}</b> by ${esc(last.user_email||'\u2014')} against <b>${last.venue_count}</b> venues (fingerprint ${esc(last.venue_hash||'\u2014')}).`:'No runs recorded.'}<br>
     Rule: ${esc(DB_RULE)}<br>Method: ${esc(DB_METHOD)}</div>
   ${EDIT?`<button class="btn" style="margin-top:10px" id="dbRecomputeBtn" onclick="recomputeDB()">Recompute Distance Barrier</button>`:''}
   <div class="muted" id="dbRecompMsg" style="font-size:11px;margin-top:6px"></div>
  </div>
  <div style="font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:var(--slate);margin:10px 0 6px">Run history</div>
  ${runs.length?runs.map(r=>`<div style="font-size:11.5px;border-bottom:1px solid #EAE1C4;padding:5px 0"><b>${fmtDate(r.run_at)}</b> \u00b7 ${esc(r.user_email||'\u2014')} \u00b7 ${r.venue_count} venues \u00b7 ${esc(r.venue_hash||'')}${r.notes?` \u00b7 ${esc(r.notes)}`:''}</div>`).join(''):'<div class="muted" style="font-size:11.5px">No runs yet.</div>'}`;}
async function recomputeDB(){if(!EDIT)return;
 const msg=document.getElementById('dbRecompMsg');const btn=document.getElementById('dbRecomputeBtn');
 if(!GEO_READY||!SA2GEO.features.length){toast('Area boundaries are still loading \u2014 try again in a moment.',null,true);return;}
 const snap=venueRegisterSnapshot();
 if(!snap.count){toast('No eligible venues with coordinates in the register.',null,true);return;}
 btn.disabled=true;msg.textContent='Computing centroids and distances\u2026';
 try{
  const cent={};SA2GEO.features.forEach(f=>{const c=polyCentroid(f.geometry);if(c)cent[f.properties.c]=c;});
  const pts=snap.venues.map(v=>v.ll);
  const km={};
  for(const code in SA2LOOK){const c=cent[code];if(!c){km[code]=null;continue;}
   let m=Infinity;for(const p of pts){const d=havKm(c,p);if(d<m)m=d;}
   km[code]=Math.round(m*10)/10;}
  // SA3: child-weighted mean of member SA2 distances
  const g={};for(const code in SA2LOOK){const s3=code.slice(0,5);const d=km[code];if(d==null)continue;
   const w=SA2LOOK[code].ch||0;const a=g[s3]||(g[s3]={n:0,d:0});a.n+=d*(w||1);a.d+=(w||1);}
  const km3={};for(const s3 in g)km3[s3]=Math.round(g[s3].n/g[s3].d*10)/10;
  const p2=midrankSubs(Object.keys(SA2LOOK).map(c=>[c,km[c]]));
  const s3codes=Object.keys(km3);
  const p3raw=midrankSubs(s3codes.map(c=>[c,km3[c]]));
  msg.textContent='Saving to the database\u2026';
  const rows=Object.keys(SA2LOOK).map(c=>({sa2_code:c,db2:km[c],pdb2:p2[c],db3:km3[c.slice(0,5)]??null,pdb3:p3raw[c.slice(0,5)]??null}));
  for(let i=0;i<rows.length;i+=400){
   const {error}=await sbc.from('sa2_scores').upsert(rows.slice(i,i+400),{onConflict:'sa2_code'});
   if(error)throw error;
   msg.textContent='Saving to the database\u2026 '+Math.min(i+400,rows.length)+' of '+rows.length;}
  rows.forEach(r=>{const L=SA2LOOK[r.sa2_code];if(L){L.db2=r.db2;L.pdb2=r.pdb2;L.db3=r.db3;L.pdb3=r.pdb3;}});
  const {error:e2}=await sbc.from('indicator_runs').insert({indicator:'db',user_email:(SESSION&&SESSION.user&&SESSION.user.email)||null,venue_count:snap.count,venue_rule:DB_RULE,venue_hash:snap.hash,method:DB_METHOD,notes:'Recomputed from the app'});
  if(e2)throw e2;
  msg.textContent='';toast('Distance Barrier recomputed across '+rows.length+' communities against '+snap.count+' venues.');
  recompute();render();
  MAINT_RUNS=await sbAll('indicator_runs','id,indicator,run_at,user_email,venue_count,venue_rule,venue_hash,method,notes');
  renderMaint();
 }catch(e){msg.textContent='';toast('Recompute failed: '+e.message,null,true);}
 btn.disabled=false;}
function maintTouchRegister(){if(!EDIT)return;if(!dbReady())return;
 toast('The venue register changed \u2014 Distance Barrier scores may be stale. Recompute from the burger menu \u2192 Audit \u2192 Maintenance.');}
const VERSIONS=[
 {v:'1.2',when:'October 2026',status:'in development',title:'Access measurement (review R3, stage one)',items:[
  ['Distance Barrier (DB) indicator \u2014 experimental','Straight-line distance from each community\u2019s centre to the nearest eligible venue in the pilot register, converted to a 0\u201310 mid-rank percentile (percentile in both scoring methods, since distance has no national-average anchor). Added alongside Remoteness, which is retained as the reviewers recommended, so the two can be compared. Off by default. The register snapshot, eligibility rule and method are recorded with every computation.'],
  ['Maintenance section','New page under Audit for computed indicators: shows the register fingerprint the scores were built against, warns when venues have changed since, recomputes in one step, and keeps a permanent run log.'],
  ['Venue catchments \u2014 Catchment geography','A venue can now carry a curated catchment of the communities it serves (Maintain area \u2192 Edit catchment, shown in amber, locked in explicitly and audit-logged). Models using the new Catchment geography score such venues as the child-population-weighted average of their member communities\u2019 scores, per the review\u2019s \u201cscore communities first\u201d recommendation; venues without a catchment fall back to their own SA2. Children reached are counted once per community across overlapping catchments.'],
  ['Layout fixes, December 2026','Table header rows on the Index and Tours pages no longer cover the first rows, and stay pinned under the site header while you scroll. On phones and tablets the page now fits the screen: the summary tiles and wide tables scroll sideways inside their own strips instead of pushing the page off the edge.']]},
 {v:'1.1',when:'October 2026',status:'in development',title:'Methodology review, round one',items:[
  ['R1 · Renamed to the Children\u2019s Theatre Access Index','Previously the Impact Index. The score is now described as relative priority for children\u2019s theatre support, with explicit \u201cuse it to / it does not mean\u201d guidance and the three decision layers (priority \u2192 readiness and delivery \u2192 funding) on the About page and in every report. Scoring is unchanged.'],
  ['R2 · Common percentile scoring, as a model option','Models can now score every indicator on one common rule: the sub-score is the share of communities with less need (8.0 \u2248 80th percentile), with disadvantage measured from the raw SEIFA IRSD score rather than the decile. The original method is kept and named Anchored (each indicator\u2019s own rule, 5 = national average). Two saved models \u2014 Balanced · Anchored and Balanced · Percentile — hold everything else equal so the methods can be compared side by side.']]},
 {v:'0',when:'August – October 2026',status:'baseline',title:'Original prototype',items:[
  ['Children\u2019s Theatre Impact Index','Four indicators (EM, D, R, DV2) anchored to national averages; priority tiers and the subsidy ramp; venues, tours, reports, users and audit. This is the version reviewed by the UWA School of Population and Global Health in October 2026.']]}];
function openVersions(){const el=document.getElementById('versList');
 el.innerHTML=VERSIONS.map(V=>`<div class="card" style="box-shadow:none;border:1.5px solid var(--navy);padding:12px 14px;margin-bottom:10px">
   <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><b style="font-family:'Charlie Kingdom';font-size:16px;color:var(--navy)">Version ${V.v}</b>
    <span style="font-size:10.5px;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:${V.status==='baseline'?'var(--slate)':'var(--pink)'};border:1.2px solid currentColor;border-radius:10px;padding:1px 8px">${V.status}</span>
    <span class="muted" style="font-size:11px;margin-left:auto">${V.when}</span></div>
   <div style="font-size:12.5px;font-weight:700;color:var(--navy);margin:4px 0 6px">${V.title}</div>
   ${V.items.map(it=>`<div style="margin:0 0 8px"><div style="font-size:12px;font-weight:700;color:var(--navy)">${it[0]}</div><div style="font-size:11.5px;color:var(--slate);line-height:1.45">${it[1]}</div></div>`).join('')}
 </div>`).join('');
 document.getElementById('versmodal').classList.add('open');}
function closeVersions(){document.getElementById('versmodal').classList.remove('open');}
async function openChangeLog(){if(!EDIT)return;
 document.getElementById('clogmodal').classList.add('open');
 clogRows=[];clogOldest=null;await loadChangeLog(false);}
function closeChangeLog(){document.getElementById('clogmodal').classList.remove('open');}
async function loadChangeLog(older){
 const box=document.getElementById('clogList');if(!clogRows.length)box.innerHTML='<div class="muted">Loading…</div>';
 try{
  let q=sbc.from('audit_log').select('id,table_name,row_id,row_label,action,changes,user_email,at').order('at',{ascending:false}).limit(150);
  if(older&&clogOldest)q=q.lt('at',clogOldest);
  const {data,error}=await q;
  if(error)throw error;
  if(older)clogRows=clogRows.concat(data||[]);else clogRows=data||[];
  if(clogRows.length)clogOldest=clogRows[clogRows.length-1].at;
  document.getElementById('clogMore').style.display=(data&&data.length===150)?'':'none';
  renderChangeLog();
 }catch(e){box.innerHTML='<div class="authmsg err">'+esc(e.message)+' — has audit-log.sql been run?</div>';}}
function setClogSort(k){if(clogSortK===k)clogSortD*=-1;else{clogSortK=k;clogSortD=(k==='at')?-1:1;}clogPage=1;renderChangeLog();}
function toggleClogRow(id){if(clogOpen.has(id))clogOpen.delete(id);else clogOpen.add(id);renderChangeLog();}
function setClogSize(v){clogSize=(v==='all')?Infinity:+v;clogPage=1;renderChangeLog();}
function clogGoto(n){clogPage=n;renderChangeLog();}
function renderChangeLog(){const box=document.getElementById('clogList');if(!box)return;
 let list=clogRows.slice();
 if(clogTable)list=list.filter(r=>r.table_name===clogTable);
 if(clogQ){const q=clogQ.toLowerCase();list=list.filter(r=>((r.row_label||'')+' '+(r.user_email||'')+' '+JSON.stringify(r.changes||{})).toLowerCase().includes(q));}
 const kf={at:r=>r.at||'',user:r=>r.user_email||'',action:r=>r.action||'',table:r=>r.table_name||'',label:r=>r.row_label||''}[clogSortK]||(r=>r.at||'');
 list.sort((a,b)=>{const A=kf(a),B=kf(b);return clogSortD*(''+A).localeCompare(''+B);});
 const total=list.length;
 if(!total){box.innerHTML='<div class="muted" style="padding:8px">No changes match.</div>';const pg0=document.getElementById('clogPager');if(pg0)pg0.innerHTML='';return;}
 const size=clogSize===Infinity?total:clogSize;const pages=Math.max(1,Math.ceil(total/size));if(clogPage>pages)clogPage=pages;
 const start=clogSize===Infinity?0:(clogPage-1)*clogSize;const end=clogSize===Infinity?total:Math.min(total,start+clogSize);
 const pageRows=list.slice(start,end);
 const tlbl={venues:'Venue',tours:'Tour',tour_venues:'Tour venue',models:'Model',companies:'Company',shows:'Work'};
 const th=(k,l)=>`<th style="cursor:pointer;white-space:nowrap" onclick="setClogSort('${k}')">${l}${clogSortK===k?(clogSortD<0?' ▾':' ▴'):''}</th>`;
 let h=`<table class="clogtable"><thead><tr>${th('at','When')}${th('user','User')}${th('action','Action')}${th('table','Type')}${th('label','Record')}<th></th></tr></thead><tbody>`;
 pageRows.forEach(r=>{
  const dt=new Date(r.at);
  const when=dt.toLocaleDateString('en-AU',{day:'numeric',month:'short',year:'numeric'})+' '+dt.toLocaleTimeString('en-AU',{hour:'2-digit',minute:'2-digit'});
  const act=r.action==='insert'?'<span class="clact ins">created</span>':r.action==='delete'?'<span class="clact del">deleted</span>':'<span class="clact upd">changed</span>';
  const nCh=r.action==='update'&&r.changes?Object.keys(r.changes).length:0;
  const open=clogOpen.has(r.id);
  h+=`<tr class="clogr" onclick="toggleClogRow(${r.id})"><td style="white-space:nowrap">${when}</td><td>${esc(r.user_email||'—')}</td><td>${act}</td><td>${esc(tlbl[r.table_name]||r.table_name)}</td><td class="cllbl">${esc(r.row_label||'')}</td><td style="white-space:nowrap;color:var(--slate);font-size:10.5px">${nCh?nCh+' field'+(nCh>1?'s':'')+' '+(open?'▾':'▸'):''}</td></tr>`;
  if(open&&nCh){h+=`<tr><td colspan="6" style="background:#FBF7EA"><div class="cldiffs" style="margin:2px 0">${Object.keys(r.changes).map(k=>`<div class="cldiff"><span class="clf">${esc(clogFieldName(k))}</span><span class="clfrom">${esc(clogVal(r.changes[k].from))}</span><span style="color:var(--slate)">→</span><span class="clto">${esc(clogVal(r.changes[k].to))}</span></div>`).join('')}</div></td></tr>`;}
  else if(open&&r.action!=='update'){h+=`<tr><td colspan="6" style="background:#FBF7EA;font-size:11px;color:var(--slate)">${esc(clogVal(r.changes))}</td></tr>`;}});
 h+='</tbody></table>';
 box.innerHTML=h;
 const pg=document.getElementById('clogPager');
 if(pg){const opts=[20,50,100].map(n=>`<option value="${n}" ${clogSize===n?'selected':''}>${n}</option>`).join('')+`<option value="all" ${clogSize===Infinity?'selected':''}>All</option>`;
  let btns='';
  if(pages>1)btns=`<div class="pbtns"><button onclick="clogGoto(1)" ${clogPage===1?'disabled':''}>« First</button><button onclick="clogGoto(${clogPage-1})" ${clogPage===1?'disabled':''}>‹ Prev</button><span style="padding:0 6px">Page <b>${clogPage}</b> of <b>${pages}</b></span><button onclick="clogGoto(${clogPage+1})" ${clogPage===pages?'disabled':''}>Next ›</button><button onclick="clogGoto(${pages})" ${clogPage===pages?'disabled':''}>Last »</button></div>`;
  pg.innerHTML=`<label>Show <select onchange="setClogSize(this.value)">${opts}</select> per page</label> <span>Showing <b>${start+1}–${end}</b> of <b>${total}</b> loaded</span>${btns}`;}}
function exportChangeLogCSV(){
 const esc2=x=>'"'+String(x==null?'':x).replace(/"/g,'""')+'"';
 const rows=[['When','User','Action','Table','Record','Changes'].map(esc2).join(',')];
 clogRows.forEach(r=>rows.push([r.at,r.user_email||'',r.action,r.table_name,r.row_label||'',JSON.stringify(r.changes||{})].map(esc2).join(',')));
 const blob=new Blob([rows.join('\n')],{type:'text/csv'});
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);
 a.download='ctii-change-log-'+new Date().toISOString().slice(0,10)+'.csv';a.click();
 setTimeout(()=>URL.revokeObjectURL(a.href),2000);}
let auditRows=[],auditRunning=false;
function openAudit(){if(!EDIT)return;
 if(!SA2GEO||!SA2GEO.features||!SA2GEO.features.length){toast('Area boundaries are still loading \u2014 try again shortly.',null,true);return;}
 auditRows=V.map(v=>({v,status:v.address?'pending':'noaddr',found:null,det:null}));
 document.getElementById('auditmodal').classList.add('open');renderAudit();}
function closeAudit(){auditRunning=false;document.getElementById('auditmodal').classList.remove('open');}
function renderAudit(){const box=document.getElementById('auditList');if(!box)return;
 const done=auditRows.filter(r=>['ok','moved','notfound','applied'].includes(r.status)).length;
 document.getElementById('auditProg').textContent=auditRunning?('Checking '+done+' of '+auditRows.filter(r=>r.v.address).length+'\u2026'):(done?done+' checked \u00b7 '+auditRows.filter(r=>r.status==='moved').length+' moved \u00b7 '+auditRows.filter(r=>r.status==='notfound').length+' not found':auditRows.filter(r=>r.v.address).length+' venues have an address to check.');
 const badge=st=>st==='ok'?'<span class="audb ok">\u2713 matches</span>':st==='moved'?'<span class="audb mv">\u26a0 different SA2</span>':st==='notfound'?'<span class="audb nf">\u2715 not found</span>':st==='checking'?'<span class="audb">\u2026</span>':st==='noaddr'?'<span class="audb na">no address</span>':st==='applied'?'<span class="audb ok">updated \u2713</span>':'';
 const order={moved:0,notfound:1,checking:2,pending:3,ok:4,applied:4,noaddr:5};
 box.innerHTML=auditRows.slice().sort((a,b)=>(order[a.status]??9)-(order[b.status]??9)).map(r=>{
  const i=auditRows.indexOf(r);
  let detail='';
  if(r.status==='moved')detail=`<span style="font-size:10.5px;color:var(--slate)">assigned ${esc(r.v.sa2code||'\u2014')} \u2192 address says <b>${esc(r.det)}</b></span> <button class="btn efbtn" style="height:24px;font-size:10.5px!important" onclick="applyAuditRow(${i})">Apply</button>`;
  return `<div class="audrow"><span class="aud-name">${esc(r.v.name)}</span>${badge(r.status)}${detail}</div>`;}).join('');}
function addrVariants(a){a=(a||'').trim();const out=[a];
 const parts=a.split(',').map(x=>x.trim()).filter(Boolean);
 if(parts.length>1&&!/^\d/.test(parts[0]))out.push(parts.slice(1).join(', '));
 const m=a.match(/\d.*$/);if(m&&m[0]!==a&&m[0].length>8)out.push(m[0]);
 if(parts.length>2)out.push(parts.slice(-3).join(', '));
 if(parts.length>1)out.push(parts.slice(-2).join(', '));
 return [...new Set(out.filter(x=>x&&x.length>6))];}
async function geocodeSmart(addr){
 for(const q of addrVariants(addr)){
  const hits=await geocodeAddress(q);
  if(hits.length)return {hits,used:q,fallback:q!==addr.trim()};
  await new Promise(res=>setTimeout(res,350));}
 return {hits:[],used:null,fallback:false};}
async function auditLookup(addr){
 for(let attempt=0;attempt<4;attempt++){
  try{const r=await geocodeSmart(addr);return r.hits;}
  catch(e){if(!e.rateLimited)return [];
   const wait=8000*(attempt+1);
   const pr=document.getElementById('auditProg');if(pr)pr.textContent='Rate-limited by OpenStreetMap — waiting '+(wait/1000)+'s before retrying…';
   for(let t=0;t<wait/250;t++){if(!auditRunning)return null;await new Promise(res=>setTimeout(res,250));}}}
 return null;}
async function runAudit(){if(auditRunning)return;auditRunning=true;
 document.getElementById('auditRunBtn').textContent='Stop';
 for(const r of auditRows){
  if(!auditRunning)break;
  if(!r.v.address||['ok','moved','applied'].includes(r.status))continue;
  r.status='checking';renderAudit();
  const hits=await auditLookup(r.v.address);
  if(!auditRunning)break;
  if(hits===null){r.status='pending';break;}
  if(!hits.length){r.status='notfound';}
  else{r.found=hits[0];const det=sa2FromLatLng(hits[0].lat,hits[0].lng);
   r.det=det?String(det):null;
   r.status=(r.det&&r.det===String(r.v.sa2code))?'ok':(r.det?'moved':'notfound');}
  renderAudit();
  await new Promise(res=>setTimeout(res,1500));}
 auditRunning=false;const b=document.getElementById('auditRunBtn');if(b)b.textContent='Run audit';renderAudit();}
function exportAuditCSV(){
 const esc2=x=>'"'+String(x==null?'':x).replace(/"/g,'""')+'"';
 const rows=[['Venue','Status','Assigned SA2','Detected SA2','Latitude','Longitude','Address'].map(esc2).join(',')];
 auditRows.forEach(r=>rows.push([r.v.name,r.status,r.v.sa2code||'',r.det||'',r.found?r.found.lat:'',r.found?r.found.lng:'',r.v.address||''].map(esc2).join(',')));
 const blob=new Blob([rows.join('\n')],{type:'text/csv'});
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);
 a.download='ctii-location-audit-'+new Date().toISOString().slice(0,10)+'.csv';a.click();
 setTimeout(()=>URL.revokeObjectURL(a.href),2000);}
function copyAuditResults(){const lines=auditRows.filter(r=>r.status!=='pending').map(r=>[r.v.name,r.status,r.v.sa2code||'',r.det||'',r.v.address||''].join('\t'));
 const txt='Venue\tStatus\tAssigned SA2\tDetected SA2\tAddress\n'+lines.join('\n');
 navigator.clipboard.writeText(txt).then(()=>toast('Results copied — paste into a spreadsheet or a chat.')).catch(()=>toast('Could not copy.',null,true));}
async function applyAuditRow(i){const r=auditRows[i];if(!r||!r.det||!EDIT)return;
 const upd=Object.assign({lat:+r.found.lat.toFixed(6),lng:+r.found.lng.toFixed(6)},areaFieldsFor(r.det));
 const {error}=await sbc.from('venues').update(upd).eq('id',r.v.id);
 if(error){toast(error.message,null,true);return;}
 const {data:full,error:e2}=await sbc.from('venue_full').select('*').eq('id',r.v.id).single();
 if(!e2&&full){full._i=r.v._i;V[r.v._i]=full;r.v=full;}
 r.status='applied';recompute();render();renderAudit();toast('\u201c'+esc(r.v.name)+'\u201d re-located and re-scored.');}
function closeAreaChecker(){document.getElementById('areamodal').classList.remove('open');}
async function applyAreaChecker(){const c=areaState&&areaState.code;if(!c){toast('Pick an SA2 first.',null,true);return;}
 const pt=window._amMarker?window._amMarker.getLatLng():null;
 if(areaState.mode==='add'){const g=id=>document.getElementById(id);
  g('av_sa2').value=c;if(pt){g('av_lat').value=pt.lat.toFixed(5);g('av_lng').value=pt.lng.toFixed(5);}avShowArea();closeAreaChecker();return;}
 if(!EDIT){closeAreaChecker();return;}
 const v=V[areaState.i];if(!v)return;
 const upd=Object.assign({lat:pt?+pt.lat.toFixed(6):null,lng:pt?+pt.lng.toFixed(6):null},areaFieldsFor(c));
 const {error}=await sbc.from('venues').update(upd).eq('id',v.id);
 if(error){toast(error.message,null,true);return;}
 const {data:full,error:e2}=await sbc.from('venue_full').select('*').eq('id',v.id).single();
 if(!e2&&full){full._i=v._i;V[v._i]=full;}
 editingId=null;editData=null;
 recompute();render();if(map)paintMarkers();closeAreaChecker();toast('\u201c'+esc(v.name)+'\u201d assigned to SA2 '+c+'.');}
function pipRing(pt,ring){let inside=false;for(let i=0,j=ring.length-1;i<ring.length;j=i++){const xi=ring[i][0],yi=ring[i][1],xj=ring[j][0],yj=ring[j][1];
 if(((yi>pt[1])!==(yj>pt[1]))&&(pt[0]<(xj-xi)*(pt[1]-yi)/((yj-yi)||1e-12)+xi))inside=!inside;}return inside;}
function sa2FromLatLng(lat,lng){if(!SA2GEO||!SA2GEO.features||!SA2GEO.features.length)return null;const pt=[lng,lat];
 for(const f of SA2GEO.features){const g=f.geometry;if(!g)continue;
  const polys=g.type==='Polygon'?[g.coordinates]:(g.type==='MultiPolygon'?g.coordinates:[]);
  for(const poly of polys){if(!poly.length)continue;if(pipRing(pt,poly[0])){let hole=false;for(let i=1;i<poly.length;i++)if(pipRing(pt,poly[i])){hole=true;break;}
   if(!hole)return f.properties&&f.properties.c;}}}
 return null;}
const RAMAP={0:'Major Cities of Australia',2.5:'Inner Regional Australia',5:'Outer Regional Australia',7.5:'Remote Australia',10:'Very Remote Australia'};
function areaFieldsFor(sa2code){const L=SA2LOOK[sa2code];if(!L)return null;
 const sa3=String(sa2code).slice(0,5);
 const sib2=V.find(v=>v.sa2code===sa2code),sib3=V.find(v=>v.sa3code===sa3);
 const pct=(sub,nat)=>sub==null?null:Math.round(sub/5*nat*100)/100;
 return {sa2_code:String(sa2code),sa3_code:sa3,
  sa2_em_pct:pct(L.e2,25.17),sa2_decile:L.d2==null?null:Math.round(11-L.d2),sa2_ra:RAMAP[L.r2]||null,
  sa3_em_pct:pct(L.e3,25.17),sa3_decile:L.d3==null?null:Math.round(11-L.d3),sa3_ra:RAMAP[L.r3]||null,
  sa2_name:sib2?sib2.sa2name:null,
  c2_t:L.ch==null?null:Math.round(L.ch),
  c2_0_4:sib2&&sib2.childSA2?sib2.childSA2.a[0]:null,c2_5_9:sib2&&sib2.childSA2?sib2.childSA2.a[1]:null,c2_10_14:sib2&&sib2.childSA2?sib2.childSA2.a[2]:null,
  c3_t:sib3&&sib3.childSA3?sib3.childSA3.t:null,
  c3_0_4:sib3&&sib3.childSA3?sib3.childSA3.a[0]:null,c3_5_9:sib3&&sib3.childSA3?sib3.childSA3.a[1]:null,c3_10_14:sib3&&sib3.childSA3?sib3.childSA3.a[2]:null};}
function openAddVenue(){if(!EDIT){toast('Only admins can add venues.',null,true);return;}
 const sts=[...new Set(V.map(x=>x.status).filter(Boolean))];
 document.getElementById('avBody').innerHTML=`
  <div class="editform">
    <div><label>Venue name</label><input id="av_name" placeholder="e.g. Griffith Regional Theatre"></div>
    <div><label>Status</label><select id="av_status">${sts.map(x=>`<option>${esc(x)}</option>`).join('')}</select></div>
    <div class="full" style="display:flex;gap:8px;align-items:flex-end"><div style="flex:1"><label>Address</label><input id="av_address" placeholder="e.g. 1 Neville Pl, Griffith NSW 2680" onkeydown="if(event.key==='Enter'){event.preventDefault();avGeocode();}"></div><button class="btn sec efbtn" style="height:38px" onclick="avGeocode()" title="Look the address up — fills state, postcode, coordinates and SA2">Find address</button></div>
    <div class="full"><div id="av_geo" class="muted" style="font-size:11px"></div></div>
    <div><label>State</label><select id="av_state">${['','NSW','VIC','QLD','SA','WA','TAS','NT','ACT'].map(x=>`<option value="${x}">${x||'—'}</option>`).join('')}</select></div>
    <div><label>Postcode</label><input id="av_postcode" placeholder="auto from address"></div>
    <div><label>Latitude</label><input id="av_lat" type="number" step="0.0001" placeholder="auto from address" oninput="avDetect()"></div>
    <div><label>Longitude</label><input id="av_lng" type="number" step="0.0001" placeholder="auto from address" oninput="avDetect()"></div>
    <div class="full" style="display:flex;gap:8px;align-items:flex-end"><div style="flex:1"><label>SA2 code</label><input id="av_sa2" placeholder="detected from coordinates" oninput="avShowArea()"></div><button class="btn sec efbtn" style="height:38px" onclick="openAreaChecker('add')" title="Pick the area on a map">Check area</button></div>
    <div class="full"><div id="av_area" class="muted" style="font-size:11.5px"></div></div>
    <div class="full"><label>Notes</label><textarea id="av_notes" rows="2"></textarea></div>
  </div>
  <div id="av_msg" class="authmsg err"></div>`;
 document.getElementById('addvenuemodal').classList.add('open');
 setTimeout(()=>{const e=document.getElementById('av_name');if(e)e.focus();},40);}
async function avGeocode(){const q=document.getElementById('av_address').value;const box=document.getElementById('av_geo');
 box.textContent='Searching…';
 let hits=[];try{const r=await geocodeSmart(q);hits=r.hits;}catch(e){hits=[];}
 if(!hits.length){box.innerHTML='<span style="color:var(--pink)">Address not found — refine it, or type coordinates / use Check area.</span>';return;}
 const h=hits[0];
 document.getElementById('av_lat').value=h.lat.toFixed(5);document.getElementById('av_lng').value=h.lng.toFixed(5);
 if(h.state&&['NSW','VIC','QLD','SA','WA','TAS','NT','ACT'].includes(h.state))document.getElementById('av_state').value=h.state;
 if(h.postcode)document.getElementById('av_postcode').value=h.postcode;
 box.textContent='Found: '+h.label;
 avDetect();}
function closeAddVenue(){document.getElementById('addvenuemodal').classList.remove('open');}
let _avT=null;
function avDetect(){clearTimeout(_avT);_avT=setTimeout(()=>{
 const lat=parseFloat(document.getElementById('av_lat').value),lng=parseFloat(document.getElementById('av_lng').value);
 if(isNaN(lat)||isNaN(lng))return;
 const code=sa2FromLatLng(lat,lng);
 if(code){document.getElementById('av_sa2').value=code;avShowArea();}
 else document.getElementById('av_area').innerHTML=(SA2GEO&&SA2GEO.features&&SA2GEO.features.length)?'<span style="color:var(--pink)">No SA2 found for those coordinates — enter the SA2 code manually.</span>':'Boundaries still loading — enter the SA2 code manually, or wait a moment.';},260);}
function avShowArea(){const code=(document.getElementById('av_sa2').value||'').trim();const box=document.getElementById('av_area');
 if(!code){box.textContent='';return;}
 const L=SA2LOOK[code];
 if(!L){box.innerHTML='<span style="color:var(--pink)">Unknown SA2 code — it must be one of the '+Object.keys(SA2LOOK).length.toLocaleString()+' scored areas.</span>';return;}
 const f=areaFieldsFor(code);const idx=computeSA2(code);
 box.innerHTML=`Area <b>${esc(code)}</b>${f.sa2_name?' \u00b7 '+esc(f.sa2_name):''} — ${f.sa2_ra||'—'} \u00b7 SEIFA decile ${f.sa2_decile==null?'—':f.sa2_decile} \u00b7 ~${(f.c2_t||0).toLocaleString()} children 0–14`+(idx?` \u00b7 Index <b>${idx.idx.toFixed(1)}</b> (${idx.tier})`:'');}
async function createVenue(){const g=id=>document.getElementById(id);const msg=g('av_msg');msg.textContent='';
 const name=g('av_name').value.trim(),code=(g('av_sa2').value||'').trim();
 const lat=parseFloat(g('av_lat').value),lng=parseFloat(g('av_lng').value);
 if(!name){msg.textContent='Give the venue a name.';return;}
 if(!code||!SA2LOOK[code]){msg.textContent='A valid SA2 code is required — type coordinates to detect it, or enter it directly.';return;}
 const btn=g('avBtn');btn.disabled=true;btn.textContent='Adding…';
 try{
  const row=Object.assign({name,address:g('av_address').value.trim()||null,state:g('av_state').value||null,status:g('av_status').value||null,postcode:g('av_postcode').value.trim()||null,
   lat:isNaN(lat)?null:lat,lng:isNaN(lng)?null:lng,active:true,notes:g('av_notes').value||null},areaFieldsFor(code));
  const {data,error}=await sbc.from('venues').insert(row).select('id').single();
  if(error)throw error;
  const {data:full,error:e2}=await sbc.from('venue_full').select('*').eq('id',data.id).single();
  if(e2)throw e2;
  full._i=V.length;V.push(full);DATA.venues=V;
  recompute();initFilters();restoreFilters();render();if(map)paintMarkers();
  closeAddVenue();toast('\u201c'+esc(name)+'\u201d added.');maintTouchRegister();
 }catch(e){msg.textContent=e.message;}
 btn.disabled=false;btn.textContent='Add venue';}
function deleteVenue(i){if(!EDIT)return;const v=V[i];if(!v)return;
 openConfirm('Delete venue?','\u201c'+v.name+'\u201d will be permanently removed, along with its place on any tour. This cannot be undone.','Delete',async()=>{
  const {error}=await sbc.from('venues').delete().eq('id',v.id);
  if(error){toast(error.message,null,true);return;}
  V=V.filter(x=>x.id!==v.id);V.forEach((x,n)=>x._i=n);DATA.venues=V;
  tourVenues=tourVenues.filter(x=>x.venue_id!==v.id);ALLTV=ALLTV.filter(x=>x.venue_id!==v.id);
  sel.clear();editingId=null;editData=null;
  recompute();render();if(map)paintMarkers();toast('Venue deleted.');maintTouchRegister();});}
async function efGeocode(){const q=document.getElementById('ef_address').value;const box=document.getElementById('ef_geo');
 box.textContent='Searching…';
 let hits=[];try{const r=await geocodeSmart(q);hits=r.hits;}catch(e){hits=[];}
 if(!hits.length){box.innerHTML='<span style="color:var(--pink)">Address not found.</span>';return;}
 const h=hits[0];
 document.getElementById('ef_lat').value=h.lat.toFixed(5);document.getElementById('ef_lng').value=h.lng.toFixed(5);
 const st=document.getElementById('ef_state');if(h.state&&st&&[...st.options].some(o=>o.value===h.state))st.value=h.state;
 if(h.postcode)document.getElementById('ef_postcode').value=h.postcode;
 box.textContent='Found: '+h.label+' — state, postcode and coordinates updated; Save to keep, or Check area to verify the SA2.';}
async function saveVenue(){const g=id=>document.getElementById(id);
 const upd={status:g('ef_status').value,name:g('ef_name').value.trim(),state:g('ef_state').value.trim(),postcode:g('ef_postcode').value.trim(),address:g('ef_address').value.trim()||null,lat:parseFloat(g('ef_lat').value),lng:parseFloat(g('ef_lng').value),active:g('ef_active').checked,notes:g('ef_notes').value};
 if(isNaN(upd.lat))upd.lat=null;if(isNaN(upd.lng))upd.lng=null;
 const id=editData.id;const {error}=await sbc.from('venues').update(upd).eq('id',id);
 if(error){toast('Save failed: '+error.message,null,true);return;}
 const v=V.find(x=>x.id===id);if(v){v.name=upd.name;v.state=upd.state;v.status=upd.status;v.postcode=upd.postcode;v.address=upd.address;v.ll=[upd.lat,upd.lng];}
 editingId=null;editData=null;recompute();render();if(map){paintMarkers();}maintTouchRegister();}
// ---------- saved models ----------
let MODELS=[];
function fmtDate(iso){try{return new Date(iso).toLocaleDateString('en-AU',{day:'numeric',month:'short',year:'numeric'});}catch(e){return '';}}
function modelEq(c){if(!c)return false;const M=MODEL;
 if((c.geo||'sa2')!==M.geo)return false;
 if((c.scoring||'anchored')!==(M.scoring||'anchored'))return false;
 for(const k of INDKEYS){if(!!(c.on&&c.on[k])!==!!M.on[k])return false;if((+((c.pct&&c.pct[k])||0))!==(+M.pct[k]))return false;}
 if(c.thr&&(+c.thr.high!==+M.thr.high||+c.thr.med!==+M.thr.med))return false;
 if(c.sub&&(+c.sub.floor!==+M.sub.floor||+c.sub.ceil!==+M.sub.ceil||+c.sub.full!==+M.sub.full))return false;
 return true;}
function sortModels(){MODELS.sort((a,b)=>{if(!!b.starred!==!!a.starred)return b.starred?1:-1;const ao=a.ord==null?9999:a.ord,bo=b.ord==null?9999:b.ord;if(ao!==bo)return ao-bo;return (''+a.name).localeCompare(b.name);});}
async function toggleStar(id){if(!EDIT){toast('Only admins can change models.',null,true);return;}
 const m=MODELS.find(x=>x.id===id);if(!m)return;
 const {error}=await sbc.from('models').update({starred:!m.starred}).eq('id',id);
 if(error){toast(error.message,null,true);return;}
 m.starred=!m.starred;sortModels();renderModels();
 toast(m.starred?'\u201c'+esc(m.name)+'\u201d starred \u2014 moved to the top.':'\u201c'+esc(m.name)+'\u201d unstarred.');}
async function moveModel(id,dir){if(!EDIT)return;
 const group=MODELS.filter(x=>!!x.starred===!!(MODELS.find(y=>y.id===id)||{}).starred);
 const i=group.findIndex(x=>x.id===id);const j=i+dir;
 if(i<0||j<0||j>=group.length)return;
 const a=group[i],b=group[j];
 const ao=a.ord==null?9999:a.ord,bo=b.ord==null?9999:b.ord;
 a.ord=bo;b.ord=ao;
 if(a.ord===b.ord){a.ord=bo+(dir>0?1:-1);}
 sortModels();renderModels();
 const r1=await sbc.from('models').update({sort_order:a.ord}).eq('id',a.id);
 const r2=await sbc.from('models').update({sort_order:b.ord}).eq('id',b.id);
 if((r1&&r1.error)||(r2&&r2.error))toast('Order saved locally but not to the database.',null,true);}
function renderModels(){const el=document.getElementById('savedmodels');if(!el)return;
 let h='';
 if(!MODELS.length)h+='<span class="muted" style="font-size:11px;margin-right:4px">No saved models yet.</span>';
 MODELS.forEach(m=>{const on=modelEq(m.config);
  const tip='Created '+(m.date||'—')+(m.description?('\n\n'+m.description):'');
  const grp=MODELS.filter(x=>!!x.starred===!!m.starred);const gi=grp.findIndex(x=>x.id===m.id);
  h+=`<span class="modelchip ${on?'on':''}">${EDIT?`<button class="modelstar ${m.starred?'on':''}" title="${m.starred?'Unstar — return to the ordinary list':'Star — pin this model to the top'}" onclick="event.stopPropagation();toggleStar(${m.id})">${m.starred?'★':'☆'}</button>`:(m.starred?'<span class="modelstar on" title="Starred">★</span>':'')}<button class="modelapply" onclick="applyModel(${m.id})" title="Apply: ${esc(m.name)}">${esc(m.name)}</button><span class="modelicons2"><span class="modelinfo" title="${esc(tip)}">ⓘ</span>${EDIT?`<button title="Move up" ${gi<=0?'disabled style="opacity:.3"':''} onclick="event.stopPropagation();moveModel(${m.id},-1)">▲</button><button title="Move down" ${gi>=grp.length-1?'disabled style="opacity:.3"':''} onclick="event.stopPropagation();moveModel(${m.id},1)">▼</button><button title="Edit name &amp; description" onclick="event.stopPropagation();renameModel(${m.id})">✎</button><button title="Delete" onclick="event.stopPropagation();deleteModel(${m.id})">✕</button>`:''}</span></span>`;});
 el.innerHTML=h;}
function applyModel(id){const m=MODELS.find(x=>x.id===id);if(!m||!m.config)return;const c=m.config;
 MODEL.geo=c.geo||'sa2';MODEL.on={em:!!c.on.em,seifa:!!c.on.seifa,rem:!!c.on.rem,dv2:!!c.on.dv2,db:!!c.on.db};
 MODEL.pct={em:+c.pct.em||0,seifa:+c.pct.seifa||0,rem:+c.pct.rem||0,dv2:+c.pct.dv2||0,db:+c.pct.db||0};
 MODEL.thr={high:+c.thr.high,med:+c.thr.med};MODEL.sub={floor:+c.sub.floor,ceil:+c.sub.ceil,full:+c.sub.full};MODEL.scoring=c.scoring||'anchored';if(typeof setScoringButtons==='function')setScoringButtons();
 document.querySelectorAll('#geo button').forEach(b=>b.classList.toggle('on',b.dataset.g===MODEL.geo));
 const gv=(i,v)=>{const e=document.getElementById(i);if(e&&v!=null&&!isNaN(v))e.value=v;};
 gv('tHigh',MODEL.thr.high);gv('tMed',MODEL.thr.med);gv('sFloor',Math.round(MODEL.sub.floor*100));gv('sCeil',Math.round(MODEL.sub.ceil*100));gv('sFull',MODEL.sub.full);
 buildInd();updateSubnote();recompute();render();}
function deleteCurrentModel(){if(!EDIT){toast('Only admins can delete models.',null,true);return;}
 const m=(typeof MODELS!=='undefined'?MODELS:[]).find(x=>cfgEq(MODEL,x.config));
 if(!m){toast('The current settings are not a saved model — nothing to delete.',null,true);return;}
 deleteModel(m.id);}
function autoModelName(){const den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0)||1;
 const parts=IND.filter(([k])=>MODEL.on[k]&&MODEL.pct[k]>0).map(([k,l,c,code])=>code+Math.round(MODEL.pct[k]/den*100));
 const w=parts.length?parts.join('\u00b7'):'no indicators';
 const sub=`${Math.round(MODEL.sub.floor*100)}\u2013${Math.round(MODEL.sub.ceil*100)}%@${(+MODEL.sub.full).toFixed(1).replace(/\.0$/,'')}`;
 return `${w} \u00b7 ${geoLabel().toUpperCase()}${(MODEL.scoring||'anchored')==='percentile'?' \u00b7 pct':''} \u00b7 H${(+MODEL.thr.high).toFixed(1)} \u00b7 ${sub}`;}
function autoModelDesc(){const den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0)||1;
 const on=IND.filter(([k])=>MODEL.on[k]).map(([k,l,c,code])=>`${code} ${Math.round(MODEL.pct[k]/den*100)}%`).join(', ')||'none';
 const off=IND.filter(([k])=>!MODEL.on[k]).map(([k,l,c,code])=>code);
 return `Geography ${geoLabel().toUpperCase()}. Weights ${on}${off.length?` (${off.join(', ')} off)`:''}. `+
  `Tiers: High \u2265 ${(+MODEL.thr.high).toFixed(1)}, Medium \u2265 ${(+MODEL.thr.med).toFixed(1)}. `+
  `Subsidy ${Math.round(MODEL.sub.floor*100)}% \u2192 ${Math.round(MODEL.sub.ceil*100)}%, full at ${(+MODEL.sub.full).toFixed(1)}. `+
  ((MODEL.scoring||'anchored')==='percentile'?'Common percentile scoring (sub-score = share of communities with less need).':'Anchored scoring (5 = national average).');}
function uniqueModelName(base){const names=new Set((typeof MODELS!=='undefined'?MODELS:[]).map(m=>m.name));
 if(!names.has(base))return base;let i=2;while(names.has(base+' ('+i+')'))i++;return base+' ('+i+')';}
function saveCurrentModel(){if(!EDIT){toast('Only admins can save models.',null,true);return;}openModel('Save model',uniqueModelName(autoModelName()),autoModelDesc(),'Save',doSaveModel,{sub:'Named automatically from the current settings \u2014 edit either field if you prefer.'});}
async function doSaveModel(name,desc){const maxOrd=MODELS.reduce((a,m)=>Math.max(a,m.ord==null?0:m.ord),0);const {data,error}=await sbc.from('models').insert({name:name,description:desc||null,config:MODEL,starred:false,sort_order:maxOrd+10}).select('id,name,description,config,created_at').single();
 if(error){toast('Save failed: '+error.message,null,true);return;}
 MODELS.push({id:data.id,name:data.name,description:data.description,config:data.config,date:fmtDate(data.created_at)});MODELS.sort((a,b)=>(''+a.name).localeCompare(b.name));renderModels();}
function renameModel(id){if(!EDIT)return;const m=MODELS.find(x=>x.id===id);if(!m)return;
 openModel('Edit model',m.name,m.description||'','Save',async (name,desc)=>{const {error}=await sbc.from('models').update({name,description:desc||null}).eq('id',id);if(error){toast(error.message,null,true);return;}m.name=name;m.description=desc;MODELS.sort((a,b)=>(''+a.name).localeCompare(b.name));renderModels();});}
function updateModelToCurrent(id){if(!EDIT)return;const m=MODELS.find(x=>x.id===id);if(!m)return;
 openConfirm('Update saved model?','Overwrite “'+m.name+'” with the model settings currently on screen?','Update',async ()=>{const {data,error}=await sbc.from('models').update({config:MODEL}).eq('id',id).select('config').single();if(error){toast(error.message,null,true);return;}m.config=data.config;renderModels();});}
function deleteModel(id){if(!EDIT)return;const m=MODELS.find(x=>x.id===id);if(!m)return;
 openConfirm('Delete model?','This removes “'+m.name+'” for everyone. This cannot be undone.','Delete',async ()=>{const {error}=await sbc.from('models').delete().eq('id',id);if(error){toast(error.message,null,true);return;}MODELS=MODELS.filter(x=>x.id!==id);renderModels();});}
// naming / confirm modal
let _mmCb=null,_mmMode='model';
function openModel(title,name,desc,okLabel,cb,opts){opts=opts||{};_mmCb=cb;_mmMode='model';
 document.getElementById('mm_title').textContent=title;document.getElementById('mm_sub').textContent=opts.sub||'A short name shows on the button; the description appears in the ⓘ tooltip.';
 const inp=document.getElementById('mm_input');inp.style.display='';inp.value=name||'';inp.placeholder=opts.namePlaceholder||'Short name — shown on the button';
 const d=document.getElementById('mm_desc');
 if(opts.showDesc===false){d.style.display='none';}else{d.style.display='';d.value=desc||'';d.placeholder=opts.descPlaceholder||'Description (optional) — shown in the ⓘ tooltip';}
 document.getElementById('mm_ok').textContent=okLabel||'Save';document.getElementById('mm_msg').textContent='';
 document.getElementById('modelmodal').classList.add('open');setTimeout(()=>{inp.focus();inp.select();},40);}
function openConfirm(title,sub,okLabel,cb){_mmCb=cb;_mmMode='confirm';
 document.getElementById('mm_title').textContent=title;document.getElementById('mm_sub').textContent=sub||'';
 document.getElementById('mm_input').style.display='none';document.getElementById('mm_desc').style.display='none';
 document.getElementById('mm_ok').textContent=okLabel||'Confirm';document.getElementById('mm_msg').textContent='';
 document.getElementById('modelmodal').classList.add('open');}
function closeName(){document.getElementById('modelmodal').classList.remove('open');_mmCb=null;}
function submitName(){if(!_mmCb)return;
 if(_mmMode==='confirm'){const cb=_mmCb;_mmCb=null;document.getElementById('modelmodal').classList.remove('open');cb();return;}
 const val=document.getElementById('mm_input').value.trim();
 if(!val){const mm=document.getElementById('mm_msg');mm.textContent='Please enter a short name.';mm.className='authmsg err';return;}
 const desc=document.getElementById('mm_desc').value.trim();
 const cb=_mmCb;_mmCb=null;document.getElementById('modelmodal').classList.remove('open');cb(val,desc);}

function computeWith(v,m){
 if((m.geo||'sa2')==='catch'){const a=catchAgg(v,m);
  if(a.idx==null)return{index:null,tier:'—',subsidy:0,elig:'No'};
  const idx=a.idx;const tier=idx>=m.thr.high?'High':idx>=m.thr.med?'Medium':'Low';
  let sub=0;if(tier==='High'){const span=m.sub.full-m.thr.high;const frac=span<=0?1:Math.min(1,Math.max(0,(idx-m.thr.high)/span));sub=round5pct(m.sub.floor+(m.sub.ceil-m.sub.floor)*frac);}
  return{index:idx,tier,subsidy:sub,elig:(tier==='High')?'Yes':'No'};}
 const g=v[m.geo||'sa2'];if(!g)return{index:null,tier:'—',subsidy:0,elig:'No'};let map={em:g.em_sub,seifa:g.seifa_sub,rem:g.rem_sub,dv2:g.dv2_sub};
 if((m.scoring||'anchored')==='percentile'){const L=SA2LOOK[v.sa2code];if(L&&L.pe2!=null)map=(m.geo==='sa3')?{em:L.pe3,seifa:L.pd3,rem:L.pr3,dv2:L.pv3}:{em:L.pe2,seifa:L.pd2,rem:L.pr2,dv2:L.pv2};else if(!window._pctWarned){window._pctWarned=true;toast('Percentile scoring needs percentile-scoring.sql — using anchored sub-scores until it is run.',null,true);}}
 const Ldb=SA2LOOK[v.sa2code];map.db=Ldb?((m.geo==='sa3')?Ldb.pdb3:Ldb.pdb2):null;
 let num=0,den=0;for(const k of INDKEYS){if(m.on[k]&&map[k]!=null){num+=m.pct[k]*map[k];den+=m.pct[k];}}
 if(den===0)return{index:null,tier:'—',subsidy:0,elig:'No'};
 const idx=Math.round(num/den*10)/10;const tier=idx>=m.thr.high?'High':idx>=m.thr.med?'Medium':'Low';
 let sub=0;if(tier==='High'){const span=m.sub.full-m.thr.high;const frac=span<=0?1:Math.min(1,Math.max(0,(idx-m.thr.high)/span));sub=round5pct(m.sub.floor+(m.sub.ceil-m.sub.floor)*frac);}
 return{index:idx,tier,subsidy:sub,elig:(tier==='High')?'Yes':'No'};}
function catchAgg(v,m){const codes=venueCatchCodes(v);let n=0,d=0,ch=0,used=0;
 for(const code of codes){const L=SA2LOOK[code];if(!L)continue;
  const sub=communitySubs(code,m);let nn=0,dd=0;
  for(const k of INDKEYS){if(m.on[k]&&sub[k]!=null){nn+=m.pct[k]*sub[k];dd+=m.pct[k];}}
  const w=(L.ch&&L.ch>0)?L.ch:1;ch+=L.ch||0;
  if(dd>0){n+=(nn/dd)*w;d+=w;used++;}}
 return {idx:d?Math.round(n/d*10)/10:null,ch,codes,used};}
function computeOne(v){return computeWith(v,MODEL);}
function recompute(){const catchGeo=MODEL.geo==='catch';
 for(const v of V){const c=computeOne(v);const g=v[catchGeo?'sa2':MODEL.geo];const ch=v[MODEL.geo==='sa3'?'childSA3':'childSA2'];
 v.cIndex=c.index;v.cTier=c.tier;v.cSub=c.subsidy;v.cElig=c.elig;v.cEm=g?g.em_pct:null;v.cDec=g?g.decile:null;v.cRA=g?g.ra:null;
 if(catchGeo){const codes=venueCatchCodes(v);let t=0;codes.forEach(cd=>{const L=SA2LOOK[cd];t+=(L&&L.ch)||0;});v.cChild=t;v.cAges=(codes.length===1&&ch)?ch.a:null;}
 else{v.cChild=ch?ch.t:null;v.cAges=ch?ch.a:[0,0,0];}}
 recomputeComm();}

// ---- model UI ----
const INDTIP={em:'Emotional Maturity (EM)\nSource: AEDC 2024, emotional maturity domain — prosocial behaviour, anxiety, aggression, hyperactivity/inattention.\nMeasure: % of children developmentally vulnerable or at risk.\nSub-score: min(10, EM% ÷ 25.17 × 5) — 5 = national average.',
 seifa:'Disadvantage (D)\nSource: ABS SEIFA 2021, Index of Relative Socio-economic Disadvantage (IRSD).\nMeasure: national decile (1 = most disadvantaged 10%).\nSub-score: 11 − decile.',
 rem:'Remoteness (R)\nSource: ABS ASGS 2021 Remoteness Structure.\nMeasure: remoteness class of the area.\nSub-score: Major Cities 0 · Inner Regional 2.5 · Outer Regional 5 · Remote 7.5 · Very Remote 10.',
 dv2:'Developmentally Vulnerable (DV2)\nSource: AEDC 2024 summary measure.\nMeasure: % of children developmentally vulnerable on two or more of the five AEDC domains.\nSub-score: min(10, DV2% ÷ 12.46 × 5) — 5 = national average.\nCoverage: 91% of SA2s (AEDC suppresses small areas).',
 db:'Distance Barrier (DB) — experimental, pilot venue register\nSource: straight-line distance from each community\u2019s centre to the nearest eligible venue in the register (Audit → Maintenance shows the snapshot used).\nMeasure: kilometres to the nearest venue able to host children\u2019s theatre.\nSub-score: mid-rank percentile of communities with poorer access (always percentile, in both scoring methods).\nCaveat: the register is a pilot (~161 venues); missing venues overstate the barrier nearby. Recompute after register changes.'};
function buildInd(){document.getElementById('ind').innerHTML=IND.map(([k,label,col])=>`
 <div class="name" id="row_${k}" title="${esc(INDTIP[k]||'')}"><input type="checkbox" ${MODEL.on[k]?'checked':''} onchange="setOn('${k}',this.checked)">
   <span class="indname">${label}</span><span class="indinfo" title="${esc(INDTIP[k]||'')}">ⓘ</span></div>
 <input type="range" id="sl_${k}" min="0" max="100" step="5" value="${MODEL.pct[k]}" oninput="setW('${k}',this.value)" ${MODEL.on[k]?'':'disabled'}>
 <div class="wv" id="wv_${k}" style="color:${col}">${MODEL.pct[k]}%</div>`).join('');updateEff();}
function syncSliders(){INDKEYS.forEach(k=>{const sl=document.getElementById('sl_'+k),wv=document.getElementById('wv_'+k);if(sl){sl.value=MODEL.pct[k];sl.disabled=!MODEL.on[k];}if(wv)wv.textContent=MODEL.pct[k]+'%';});updateEff();}
function updateEff(){IND.forEach(([k])=>{document.getElementById('row_'+k)?.classList.toggle('off',!MODEL.on[k]);});}
const PRESETS={em_seifa:{on:{em:true,seifa:true,rem:false},pct:{em:50,seifa:50,rem:0},high:7},all:{on:{em:true,seifa:true,rem:true},pct:{em:40,seifa:40,rem:20},high:6.3},em_only:{on:{em:true,seifa:false,rem:false},pct:{em:100,seifa:0,rem:0}}};
function applyPreset(key){const p=PRESETS[key];MODEL.on={em:!!p.on.em,seifa:!!p.on.seifa,rem:!!p.on.rem,dv2:!!p.on.dv2};MODEL.pct={em:+p.pct.em||0,seifa:+p.pct.seifa||0,rem:+p.pct.rem||0,dv2:+p.pct.dv2||0};
 if(p.high!=null){MODEL.thr.high=p.high;const e=document.getElementById('tHigh');if(e)e.value=p.high;}
 buildInd();updateSubnote();recompute();render();}
function markActivePreset(){for(const key in PRESETS){const p=PRESETS[key];const m=INDKEYS.every(k=>!!MODEL.on[k]===!!p.on[k]&&(+MODEL.pct[k]||0)===(+p.pct[k]||0));const b=document.getElementById('ps_'+key);if(b)b.classList.toggle('on',m);}}
function setGeo(g){MODEL.geo=g;document.querySelectorAll('#geo button').forEach(b=>b.classList.toggle('on',b.dataset.g===g));
 const n=document.getElementById('geoNote');if(n)n.style.display=(g==='catch')?'':'none';
 recompute();render();}
function pctReady(){const L=SA2LOOK[Object.keys(SA2LOOK)[0]];return !!(L&&L.pe2!=null);}
function setScoring(sc){MODEL.scoring=sc;setScoringButtons();recompute();render();}
function setScoringButtons(){document.querySelectorAll('#scoringBtns [data-sc]').forEach(b=>b.classList.toggle('on',b.dataset.sc===(MODEL.scoring||'anchored')));
 const n=document.getElementById('scoringNote');if(!n)return;
 n.textContent=(MODEL.scoring||'anchored')==='percentile'
  ?(pctReady()?'Common percentile scale (UWA R2): every sub-score is the share of communities with less need — 8.0 ≈ 80th percentile. Disadvantage uses the raw IRSD score.'
             :'Percentile data is not loaded yet — run percentile-scoring.sql in Supabase, then reload.')
  :'Anchored to national averages (the original method): each indicator has its own rule, with 5 = the national average.';}
function setW(k,val){if(!MODEL.on[k])return;val=Math.max(0,Math.min(100,round5(+val)));MODEL.pct[k]=val;
 let others=activeKeys().filter(o=>o!==k);let rem=100-val;let os=others.reduce((a,o)=>a+MODEL.pct[o],0);
 if(others.length===0){MODEL.pct[k]=100;}
 else if(os<=0){let e=round5(rem/others.length);others.forEach(o=>MODEL.pct[o]=e);}
 else{others.forEach(o=>MODEL.pct[o]=round5(rem*MODEL.pct[o]/os));}
 fixSum(k);syncSliders();recompute();render();}
function setOn(k,on){MODEL.on[k]=on;
 if(!on){MODEL.pct[k]=0;let ak=activeKeys();let s=ak.reduce((a,x)=>a+MODEL.pct[x],0);
   if(ak.length){if(s<=0){let e=round5(100/ak.length);ak.forEach(x=>MODEL.pct[x]=e);}else{ak.forEach(x=>MODEL.pct[x]=round5(100*MODEL.pct[x]/s));}fixSum(null);}}
 else{let ak=activeKeys();let t=round5(100/ak.length);MODEL.pct[k]=t;let others=ak.filter(o=>o!==k);let os=others.reduce((a,o)=>a+MODEL.pct[o],0);
   if(os<=0){let e=round5((100-t)/Math.max(1,others.length));others.forEach(o=>MODEL.pct[o]=e);}else{others.forEach(o=>MODEL.pct[o]=round5((100-t)*MODEL.pct[o]/os));}fixSum(k);}
 buildInd();recompute();render();}
function setThr(){const h=parseFloat(document.getElementById('tHigh').value),m=parseFloat(document.getElementById('tMed').value);
 if(!isNaN(h))MODEL.thr.high=h;if(!isNaN(m))MODEL.thr.med=m;updateSubnote();recompute();render();}
function setSub(){const f=parseFloat(document.getElementById('sFloor').value),c=parseFloat(document.getElementById('sCeil').value),u=parseFloat(document.getElementById('sFull').value);
 if(!isNaN(f))MODEL.sub.floor=f/100;if(!isNaN(c))MODEL.sub.ceil=c/100;if(!isNaN(u))MODEL.sub.full=u;updateSubnote();recompute();render();}
function updateSubnote(){}
function resetModel(){MODEL={geo:'sa2',scoring:'anchored',on:{em:true,seifa:true,rem:true,dv2:false,db:false},pct:{em:40,seifa:40,rem:20,dv2:0,db:0},thr:{high:6.3,med:3.8},sub:{floor:0.5,ceil:1.0,full:8.0}};
 setScoringButtons();
 document.querySelectorAll('#geo button').forEach(b=>b.classList.toggle('on',b.dataset.g==='sa2'));
 const gv=(id,val)=>{const e=document.getElementById(id);if(e)e.value=val;};
 gv('tHigh',6.3);gv('tMed',3.8);gv('sFloor',50);gv('sCeil',100);gv('sFull',8.0);
 buildInd();updateSubnote();recompute();render();}

// ---- filters ----
function uniq(k){return [...new Set(V.map(v=>v[k]).filter(x=>x!=null&&x!==''))].sort();}
const F={tier:new Set(),idx:new Set(),elig:new Set(),status:new Set(),state:new Set(),rem:new Set()};
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');}
function buildMulti(id,key,vals){F[key].clear();document.getElementById(id).innerHTML=`<button type="button" onclick="toggleMs('${id}',event)"><span id="${id}_lbl">All</span><span>▾</span></button><div class="panel">${vals.map(v=>`<label class="opt"><input type="checkbox" value="${esc(v)}" onchange="msChange('${id}','${key}')">${esc(v)}</label>`).join('')}</div>`;}
function toggleMs(id,ev){ev.stopPropagation();document.querySelectorAll('.ms').forEach(m=>{if(m.id!==id)m.classList.remove('open');});document.getElementById(id).classList.toggle('open');}
function msChange(id,key){const set=F[key];set.clear();document.getElementById(id).querySelectorAll('input:checked').forEach(c=>set.add(c.value));document.getElementById(id+'_lbl').textContent=set.size?set.size+' selected':'All';render();}
document.addEventListener('click',e=>{if(!e.target.closest('.ms'))document.querySelectorAll('.ms').forEach(m=>m.classList.remove('open'));});
function initFilters(){buildMulti('mTier','tier',['High','Medium','Low']);buildMulti('mIdx','idx',['0','1','2','3','4','5','6','7','8','9+']);buildMulti('mElig','elig',['Yes','No']);buildMulti('mStatus','status',uniq('status'));buildMulti('mState','state',uniq('state'));buildMulti('mRem','rem',['Major Cities of Australia','Inner Regional Australia','Outer Regional Australia','Remote Australia','Very Remote Australia']);}
function resetF(){fTourOnly=false;fSubOnly=false;document.getElementById('q').value='';Object.values(F).forEach(s=>s.clear());document.querySelectorAll('.ms input:checked').forEach(c=>c.checked=false);document.querySelectorAll('.ms [id$=_lbl]').forEach(l=>l.textContent='All');render();}
// ---- unified toolbar: chips, drawer, report menu ----
const FMSID={tier:'mTier',idx:'mIdx',elig:'mElig',status:'mStatus',state:'mState',rem:'mRem'};
const FLBL={tier:'Tier',idx:'Index',elig:'Eligible',status:'Status',state:'State',rem:'Remote'};
function removeFilterVal(key,val){const box=document.getElementById(FMSID[key]);if(box){box.querySelectorAll('input').forEach(c=>{if(c.value===val)c.checked=false;});msChange(FMSID[key],key);}else render();}
function clearQ(){document.getElementById('q').value='';render();}
function renderFilterChips(){const el=document.getElementById('fchips');if(!el)return;
 let h='';const q=document.getElementById('q')?document.getElementById('q').value:'';
 if(q)h+=`<span class="fchip2" onclick="clearQ()"><b>“${esc(q)}”</b> ✕</span>`;
 let n=q?1:0;
 Object.keys(F).forEach(k=>F[k].forEach(v=>{n++;const short=k==='rem'?String(v).replace(' Australia','').replace(' of','') : v;h+=`<span class="fchip2" onclick="removeFilterVal('${k}','${esc(v)}')">${FLBL[k]}: <b>${esc(short)}</b> ✕</span>`;}));
 if(fTourOnly){n++;h+=`<span class="fchip2" style="border-color:var(--pink);color:var(--pink)" onclick="fTourOnly=false;render()">On tour only ✕</span>`;}
 if(fSubOnly){n++;h+=`<span class="fchip2" style="border-color:var(--pink);color:var(--pink)" onclick="fSubOnly=false;render()">Subsidised only ✕</span>`;}
 if(n>1)h+=`<span class="fchip2" style="border-style:dashed" onclick="resetF()">Clear all ✕</span>`;
 el.innerHTML=h;
 const btn=document.getElementById('filtersBtn');if(btn)btn.textContent='Filters'+(n?' ('+n+')':'');}
function toggleFilterDrawer(){const fc=document.getElementById('filterCard');fc.classList.toggle('opendrawer');fc.classList.remove('collapsed');}
function toggleRepMenu(ev){ev.stopPropagation();const m=document.getElementById('repmenu');
 if(!m.classList.contains('open')){const t=activeTourObj();
  m.innerHTML=`<button onclick="closeRepMenu();createReport()" ${sel.size?'':'disabled'}>Funder subsidy report<span class="rm-sub">${sel.size?sel.size+' selected venue'+(sel.size>1?'s':''):'tick venues in the list first'}</span></button>
   <button onclick="closeRepMenu();createTourReport()" ${t?'':'disabled'}>Tour report<span class="rm-sub">${t?esc(t.name):'activate a tour first'}</span></button>
   <button onclick="closeRepMenu();createModelReport()">Model report<span class="rm-sub">technical document for the model in use</span></button>
   <button disabled>Venue report<span class="rm-sub">open a venue from the list — the report button is in its profile</span></button>`;}
 m.classList.toggle('open');}
function closeRepMenu(){document.getElementById('repmenu').classList.remove('open');}
document.addEventListener('click',e=>{if(!e.target.closest('.repmenuwrap'))closeRepMenu();});
function filtered(){const q=document.getElementById('q').value.toLowerCase();
 const _tA=activeTourObj();
 let a=V.filter(v=>{if(_tA){const tv=tvOf(v);if(fTourOnly&&!tv)return false;if(fSubOnly&&!(tv&&tv.confirmed&&v.cSub>0))return false;}return true;}).filter(v=>(!q||(v.name||'').toLowerCase().includes(q))&&(F.tier.size===0||F.tier.has(v.cTier))&&(F.idx.size===0||(v.cIndex!=null&&F.idx.has(bandLabel(v.cIndex))))&&(F.elig.size===0||F.elig.has(v.cElig))&&(F.status.size===0||F.status.has(v.status))&&(F.state.size===0||F.state.has(v.state))&&(F.rem.size===0||F.rem.has(v.cRA)));
 const tourKeyFns={ontour:v=>{return tvOf(v)?0:1;},tfee:v=>{const tv=tvOf(v);return tv?(tv.fee||0):-1;},tsub:v=>{const tv=tvOf(v);return (tv&&tv.confirmed&&v.cSub>0)?(tv.fee||0)*v.cSub:-1;},tnet:v=>{const tv=tvOf(v);return tv?tourNetFee(tv,v):-1;}};
 if(tourKeyFns[sortKey]){const f=tourKeyFns[sortKey];a.sort((x,y)=>sortDir*(f(x)-f(y)));return a;}
 const g={index:'cIndex',em_pct:'cEm',decile:'cDec',subsidy:'cSub',tier:'cTier',eligible:'cElig',ra:'cRA',child:'cChild'};const sk=g[sortKey]||sortKey;
 a.sort((x,y)=>{let A=x[sk],B=y[sk];if(typeof A==='string')return sortDir*(''+A).localeCompare(''+B);return sortDir*((A??-999)-(B??-999));});return a;}

const cols=[['name','Venue'],['state','State'],['status','Status'],['ra','Remoteness'],['em_pct','EM %'],['decile','D decile'],['index','Index'],['tier','Tier'],['subsidy','Subsidy'],['eligible','Eligible'],['child','Children 0–14']];
let charts={};
function applyTourViewDefaults(){fTourOnly=false;fSubOnly=false;groupBy='state';collapsedGroups.clear();pageSize=Infinity;pageNum=1;const gb=document.getElementById('groupBy');if(gb)gb.value='state';}
function resetTourViewDefaults(){fTourOnly=false;fSubOnly=false;groupBy='';collapsedGroups.clear();pageSize=20;pageNum=1;const gb=document.getElementById('groupBy');if(gb)gb.value='';}
function tvOf(v){return tourVenues.find(x=>x.venue_id===v.id);}
function toggleVenueOnTour(i){const t=activeTourObj();if(!t||!EDIT)return;const v=V[i];const tv=tvOf(v);
 if(tv)tourVenues=tourVenues.filter(x=>x!==tv);
 else{const b=tourBaseline&&tourBaseline.venues.find(x=>x.venue_id===v.id);
  tourVenues.push(b?{id:b.id,venue_id:v.id,fee:b.fee,confirmed:b.confirmed,v}:{id:null,venue_id:v.id,fee:t.default_fee||basketFee,confirmed:v.cTier==='High',v});}
 render();}
function render(){const a=filtered();const _cc=document.getElementById('count');if(_cc)_cc.textContent=a.length+' of '+V.length+' venues';
 const tourActive=activeTourObj();document.body.classList.toggle('tourmode',!!tourActive);
 const curCols=tourActive?[['name','Venue'],['ontour','On tour'],['index','Index'],['tier','Tier'],['subsidy','Subsidy'],['eligible','Eligible'],['tfee','Fee $'],['tsub','Tour subsidy'],['tnet','Net fee $'],['state','State'],['status','Status'],['ra','Remoteness'],['em_pct','EM %'],['decile','D decile'],['child','Children 0–14']]:cols;
 const kpiSet=tourActive?tourVenues.map(x=>x.v).filter(Boolean):(sel.size?[...sel].map(i=>V[i]).filter(Boolean):a);
 const kpiLbl=tourActive?'Tour venues':(sel.size?'Selected venues':'Venues');
 const hi=kpiSet.filter(v=>v.cTier==='High').length,me=kpiSet.filter(v=>v.cTier==='Medium').length,lo=kpiSet.filter(v=>v.cTier==='Low').length,el=kpiSet.filter(v=>v.cElig==='Yes').length;
 const avg=kpiSet.length?kpiSet.reduce((s,v)=>s+(v.cIndex||0),0)/kpiSet.length:0;
 const totChild=uniqueChild(kpiSet),highChild=uniqueChild(kpiSet.filter(v=>v.cTier==='High'));
 document.getElementById('kpis').innerHTML=`
   <div class="tstat"><div class="tsv">${kpiSet.length}</div><div class="tsl">${kpiLbl}</div></div>
   <div class="tstat"><div class="tsv">${avg.toFixed(1)}</div><div class="tsl">Avg index</div></div>
   <div class="tstat"><div class="tmbar" style="width:108px">${hi?`<span style="flex:${hi};background:#EF476F"></span>`:''}${me?`<span style="flex:${me};background:#FFD166"></span>`:''}${lo?`<span style="flex:${lo};background:#5BC0BE"></span>`:''}</div><div class="tsl" style="margin-top:5px"><b style="color:#EF476F">${hi}</b> High · <b style="color:#B9922E">${me}</b> Med · <b style="color:#3E8F8C">${lo}</b> Low</div></div>
   <div class="tstat"><div class="tsv" style="color:#06D6A0">${el}</div><div class="tsl">Subsidy eligible</div></div>
   <div class="tstat" title="Children aged 0–14 living in the distinct areas that host these venues — each SA2/SA3 counted once."><div class="tsv" style="color:#118AB2">${totChild.toLocaleString()}</div><div class="tsl">Children 0–14 ${MODEL.geo==='sa3'?'(SA3)':'(SA2)'}</div></div>
   <div class="tstat" title="Of those, children living in High-tier areas."><div class="tsv" style="color:#EF476F">${highChild.toLocaleString()}</div><div class="tsl">In High areas</div></div>
   ${tourActive?`<div class="tstat" title="Confirmed subsidy across the active tour."><div class="tsv" style="color:var(--pink)">${fmt$(tourTotals().sub)}</div><div class="tsl">Tour subsidy</div></div>`
    :`<div class="tstat" title="Total subsidy required for ${sel.size?'the selected venues':'these venues'} at the ${fmt$(basketFee)} package fee, under the current model. The Subsidy panel shows how it is funded."><div class="tsv" style="color:var(--pink)">${fmt$(kpiSet.reduce((s,v)=>s+(v.cSub>0?basketFee*v.cSub:0),0))}</div><div class="tsl">Subsidy required</div></div>`}`;
 document.getElementById('thead').innerHTML='<th style="width:26px;cursor:default"><input type="checkbox" id="selAll" onclick="selectAllFiltered(this.checked)" title="Select all in this view"></th>'+curCols.map(c=>`<th onclick="setSort('${c[0]}')">${c[1]}${sortKey===c[0]?(sortDir<0?' ▾':' ▴'):''}</th>`).join('');
 const tw=document.querySelector('#page-venues .tablewrap');const total=a.length;
 const tvfeeCell=v=>{const tv=tvOf(v);const dis=EDIT?'':'disabled';
   return `<td class="center" onclick="event.stopPropagation()">${tv?`<span class="tvfee"><input type="number" value="${tv.fee||0}" step="500" min="0" ${dis} onchange="setTourVenueFee(${v.id},this.value)"></span>`:'<span class="muted">–</span>'}</td>`;};
 const CELL={
  name:v=>`<td><b>${v.name}</b>${hasCatchment(v)?` <span title="Custom catchment · ${CATCH[v.id].length} communities (Maintain area)" style="color:#B97E00;cursor:help">⬢</span>`:''}${EDIT?` <button class="pencil" title="Edit venue" onclick="event.stopPropagation();editVenue(${v._i})">✎</button>`:''}</td>`,
  ontour:v=>{const tv=tvOf(v);const dis=EDIT?'':'disabled';return `<td class="center" onclick="event.stopPropagation()"><input type="checkbox" ${tv?'checked':''} ${dis} title="${tv?'Remove from':'Add to'} ${esc(tourActive?tourActive.name:'')}" onclick="event.stopPropagation();toggleVenueOnTour(${v._i})"></td>`;},
  tfee:tvfeeCell,
  tsub:v=>{const tv=tvOf(v);const dis=EDIT?'':'disabled';const amt=(tv&&tv.confirmed&&v.cSub>0)?fmt$((tv.fee||0)*v.cSub):'';
   return `<td onclick="event.stopPropagation()" style="white-space:nowrap">${tv?`<input type="checkbox" ${tv.confirmed?'checked':''} ${dis} title="Subsidy confirmed" onchange="toggleTourVenueConfirmed(${v.id},this.checked)"> <b style="color:var(--pink)">${amt||'–'}</b>`:'<span class="muted">–</span>'}</td>`;},
  tnet:v=>{const tv=tvOf(v);if(!tv)return '<td class="right"><span class="muted">–</span></td>';
   const net=tourNetFee(tv,v);const subbed=tv.confirmed&&v.cSub>0;
   return `<td class="right" title="${subbed?'Fee minus the confirmed tour subsidy':'Full fee — no confirmed subsidy'}"><b${subbed?' style="color:#0F7B57"':''}>${fmt$(net)}</b></td>`;},
  state:v=>`<td>${v.state||''}</td>`,
  status:v=>`<td style="font-size:11.5px">${v.status||''}</td>`,
  ra:v=>`<td>${(v.cRA||'').replace(' Australia','')}</td>`,
  em_pct:v=>`<td class="right">${v.cEm!=null?(+v.cEm).toFixed(1):''}</td>`,
  decile:v=>`<td class="center">${v.cDec??''}</td>`,
  index:v=>`<td class="center"><b>${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</b></td>`,
  tier:v=>`<td class="center"><span class="chip tier-${v.cTier}">${v.cTier}</span></td>`,
  subsidy:v=>`<td class="center">${v.cSub?Math.round(v.cSub*100)+'%':'–'}</td>`,
  eligible:v=>`<td class="center"><span class="pill-${v.cElig}">${v.cElig}</span></td>`,
  child:v=>`<td class="right">${v.cChild!=null?v.cChild.toLocaleString():''}</td>`};
 const rowHtml=v=>`<tr onclick="openD(${v._i})" class="${tourActive&&tvOf(v)?'ontourrow':''}"><td class="center" onclick="event.stopPropagation()"><input type="checkbox" ${sel.has(v._i)?'checked':''} onclick="event.stopPropagation();toggleSel(${v._i})"></td>${curCols.map(c=>CELL[c[0]](v)).join('')}</tr>`;
 if(groupBy){const ord={High:0,Medium:1,Low:2};
   const arr=a.slice().sort((x,y)=>groupBy==='tier'?((ord[x.cTier]??9)-(ord[y.cTier]??9)):(''+(x.state||'')).localeCompare(''+(y.state||'')));
   const groups={};arr.forEach(v=>{const gk=(groupBy==='tier'?v.cTier:v.state)||'—';(groups[gk]=groups[gk]||[]).push(v);});
   let html='',cur=null;
   arr.forEach(v=>{const gk=(groupBy==='tier'?v.cTier:v.state)||'—';if(gk!==cur){cur=gk;const G=groups[gk];const avg=(G.reduce((s,x)=>s+(x.cIndex||0),0)/G.length).toFixed(1);const col=collapsedGroups.has(gk);html+=`<tr class="grouphdr" onclick="toggleGroup('${(''+gk).replace(/'/g,"\\'")}')"><td colspan="${curCols.length+1}"><span style="display:inline-block;width:14px">${col?'▸':'▾'}</span>${gk} · ${G.length} venue${G.length!=1?'s':''} · avg index ${avg}</td></tr>`;}if(!collapsedGroups.has(gk))html+=rowHtml(v)+(editingId===v._i?editorRowHtml(v):'');});
   document.getElementById('tbody').innerHTML=html;
   if(tw){tw.style.maxHeight='';tw.style.overflow='';} /* sizing and overflow come from the stylesheet (wide tables scroll sideways below 1024px) */
   document.getElementById('pager').innerHTML=`<span>Grouped by <b>${groupBy}</b> · <b>${Object.keys(groups).length}</b> groups · <b>${total}</b> venues</span>`;
 }else{const ps=pageSize;const pages=ps===Infinity?1:Math.max(1,Math.ceil(total/ps));if(pageNum>pages)pageNum=pages;if(pageNum<1)pageNum=1;
   const start=ps===Infinity?0:(pageNum-1)*ps;const end=ps===Infinity?total:Math.min(total,start+ps);const rows=a.slice(start,end);
   if(tw){tw.style.maxHeight='';tw.style.overflow='';} /* sizing and overflow come from the stylesheet (wide tables scroll sideways below 1024px) */
   renderPager(total,start,end,pages);
   document.getElementById('tbody').innerHTML=rows.map(v=>rowHtml(v)+(editingId===v._i?editorRowHtml(v):'')).join('');}
 const fgT=document.getElementById('fgTour');if(fgT){fgT.style.display=tourActive?'':'none';const c1=document.getElementById('fTourOnlyCb'),c2=document.getElementById('fSubOnlyCb');if(c1)c1.checked=fTourOnly;if(c2)c2.checked=fSubOnly;}
 const cl=document.getElementById('cardlist');
 if(cl&&curPage==='venues'){const rows=a.slice(0,80);
   cl.innerHTML=rows.map(v=>`<div class="vcard" onclick="openD(${v._i})"><input type="checkbox" ${sel.has(v._i)?'checked':''} onclick="event.stopPropagation();toggleSel(${v._i})"><span class="vc-name">${esc(v.name)}</span><span class="chip tier-${v.cTier}" style="font-size:9px;padding:1px 7px">${v.cTier}</span><span class="vc-meta">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}${v.cSub?' · '+Math.round(v.cSub*100)+'%':''}</span></div>`).join('')+(a.length>80?`<div class="muted" style="font-size:11px;text-align:center;padding:6px">Showing first 80 of ${a.length} — refine the filters</div>`:'');}
 renderBasket();updateSelAll();
 if(curPage==='charts')drawCharts(a);
 if(curPage==='map'){schedulePaint();paintMarkers();}
 const tfb=document.getElementById('tourFreezeBox');
 if(tfb)tfb.innerHTML=(tourActive&&EDIT)?`<button class="btn sec" style="width:100%;margin-top:8px;padding:7px 10px;font-size:12px;border-color:var(--pink);color:var(--pink)" onclick="saveModelToTour()" title="Stage the current settings as “${esc(tourActive.name)}”’s frozen model — Save on the bar commits it">Apply model to current tour</button>`:'';
 renderModels();renderTierViz();renderTourPanel();renderTourBar();renderTourVenues();
 renderFilterChips();renderContext();renderTray();saveFilters();
 if(isCommPage(curPage))renderComm();}
function setSort(k){if(sortKey===k)sortDir*=-1;else{sortKey=k;sortDir=(['name','state','status','ra','tier','eligible','ontour'].includes(k))?1:-1;}render();}
function showPage(p){if(!EXPLORE_ON&&isCommPage(p))p='venues';
 curPage=p;const explorer=(p==='venues'||p==='map'||p==='charts');const comm=isCommPage(p);
 document.body.classList.toggle('aboutmode',p==='about');document.body.classList.toggle('toursmode',p==='tours');
 document.querySelectorAll('.page').forEach(e=>e.classList.remove('active'));document.getElementById('page-'+p).classList.add('active');
 {const act={venues:explorer,explore:comm,tours:p==='tours',about:p==='about'};
  document.querySelectorAll('[data-nav]').forEach(a=>{const on=!!act[a.dataset.nav];a.classList.toggle('active',on);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
  if(typeof closeMobileMenu==='function')closeMobileMenu();}
 document.querySelectorAll('.viewswitch button[data-view]').forEach(b=>b.classList.toggle('active',b.dataset.view===p));
 document.querySelectorAll('.viewswitch button[data-cview]').forEach(b=>b.classList.toggle('active',b.dataset.cview===p));
 const xb=document.getElementById('exploreBar');if(xb)xb.style.display=explorer?'':'none';
 const kp=document.getElementById('kpis');if(kp)kp.style.display=explorer?'':'none';
 const cb=document.getElementById('commBar');if(cb)cb.style.display=comm?'':'none';
 const ck=document.getElementById('ckpis');if(ck)ck.style.display=comm?'':'none';
 const cf=document.getElementById('commFilterCard');if(cf&&!comm)cf.style.display='none';
 else if(cf&&comm)cf.style.display=cf.classList.contains('opendrawer')?'':'none';
 const gb=document.getElementById('groupByWrap');if(gb)gb.style.display=(p==='venues')?'':'none';
 const cgw=document.getElementById('cGroupBy');if(cgw&&cgw.parentNode)cgw.parentNode.style.display=(p==='xlist')?'':'none';
 const av=document.getElementById('addVenueBtn');if(av)av.style.display=(p==='venues'&&EDIT)?'':'none';
 const wbm=document.getElementById('wb-mapb');if(wbm)wbm.style.display=comm?'':'none';
 const wbb=document.getElementById('wb-basket');if(wbb)wbb.style.display=comm?'none':'';
 if(comm&&dockOpen==='basket')openDock('mapb',true);
 if(!comm&&dockOpen==='mapb')openDock('basket',true);
 try{if(location.hash!=='#/'+p)history.replaceState(null,'','#/'+p);}catch(e){}
 try{localStorage.setItem('ctii.page',p);}catch(e){}
 if(p==='map'){const h=document.getElementById('mapSkelHost');
  if(h&&!GEO_READY&&!document.getElementById('mapSkelNote'))h.innerHTML='<div class="skmapnote" id="mapSkelNote"><span class="skspin"></span>Loading area boundaries — venue pins are ready, shading appears shortly.</div>';
  if(!map)initMap();setTimeout(()=>{if(map){map.invalidateSize();paintMap();paintMarkers();}},60);}
 if(p==='tours'){const sk=document.getElementById('toursSkel'),hd=document.getElementById('toursHead'),bd=document.getElementById('toursBody');
  if(!ALLTV.length){if(sk)sk.style.display='';if(hd)hd.innerHTML='';if(bd)bd.innerHTML='';}
  loadAllTourVenues().then(()=>{if(sk)sk.style.display='none';renderToursPage();});}
 if(comm){
  if(!COMM.sa2)loadComm();
  if(p==='xmap'){const h=document.getElementById('cmapSkelHost');
   if(h&&!GEO_READY&&!document.getElementById('cmapSkelNote'))h.innerHTML='<div class="skmapnote" id="cmapSkelNote"><span class="skspin"></span>Loading area boundaries — the community map appears shortly.</div>';
   if(!cmap&&GEO_READY&&COMM.sa2)initCommMap();
   setTimeout(()=>{if(cmap){cmap.invalidateSize();paintCommMap();paintCommMarkers();}},60);}}
 render();}
function drawCharts(a){const tiers=['High','Medium','Low'],tc=tiers.map(t=>a.filter(v=>v.cTier===t).length);
 const rlab=['Major Cities of Australia','Inner Regional Australia','Outer Regional Australia','Remote Australia','Very Remote Australia'];const rc=rlab.map(r=>a.filter(v=>v.cRA===r).length);
 const bins=[0,1,2,3,4,5,6,7,8,9];const hc=bins.map(b=>a.filter(v=>v.cIndex>=b&&v.cIndex<b+1).length);
 const stCount={};a.forEach(v=>{if(v.state)stCount[v.state]=(stCount[v.state]||0)+1;});
 const states=Object.keys(stCount).sort((x,y)=>stCount[y]-stCount[x]||x.localeCompare(y));const sc=states.map(s=>stCount[s]);
 const ctc=tiers.map(t=>uniqueChild(a.filter(v=>v.cTier===t)));
 mk('cChildTier','bar',{labels:tiers,datasets:[{data:ctc,backgroundColor:[TIERCOL.High,TIERCOL.Medium,TIERCOL.Low],borderColor:'#073B4C',borderWidth:1}]},{layout:{padding:{top:18}},plugins:{legend:{display:false}},scales:{y:{beginAtZero:true,ticks:{callback:v=>Number(v).toLocaleString()}}}},[barValuePlugin]);
 const tcTot=tc.reduce((x,y)=>x+y,0)||1;
 mk('cTier','doughnut',{labels:tiers,datasets:[{data:tc,backgroundColor:[TIERCOL.High,TIERCOL.Medium,TIERCOL.Low],borderColor:'#073B4C',borderWidth:1.5}]},
  {plugins:{legend:{position:'right',labels:{generateLabels(c){return c.data.labels.map((l,i)=>({text:l+'  '+Math.round(c.data.datasets[0].data[i]/tcTot*100)+'%',fillStyle:c.data.datasets[0].backgroundColor[i],strokeStyle:'#073B4C',lineWidth:1.5,index:i}));}}},
   tooltip:{callbacks:{label:cx=>cx.label+': '+cx.parsed+' venues ('+Math.round(cx.parsed/tcTot*100)+'%)'}}}},[pctPlugin]);
 mk('cRem','bar',{labels:['Major\nCities','Inner\nReg','Outer\nReg','Remote','Very\nRemote'],datasets:[{data:rc,backgroundColor:'#3E6BA3',borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});
 const histCol=bins.map(b=>{const mid=b+0.5;const t=mid>=MODEL.thr.high?'High':mid>=MODEL.thr.med?'Medium':'Low';return TIERCOL[t];});
 mk('cHist','bar',{labels:bins.map(b=>b+'–'+(b+1)),datasets:[{data:hc,backgroundColor:histCol,borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});
 mk('cState','bar',{labels:states,datasets:[{data:sc,backgroundColor:'#EF476F',borderColor:'#073B4C',borderWidth:1}]},{layout:{padding:{top:18}},plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}},[barValuePlugin]);}
function mk(id,type,data,opts,plugins){if(charts[id])charts[id].destroy();charts[id]=new Chart(document.getElementById(id),{type,data,options:Object.assign({responsive:true,maintainAspectRatio:false},opts),plugins:plugins||[]});}
const barValuePlugin={id:'barValue',afterDatasetsDraw(c){const{ctx}=c;ctx.save();
 ctx.font='700 11px Inter, sans-serif';ctx.fillStyle='#073B4C';ctx.textAlign='center';ctx.textBaseline='bottom';
 c.data.datasets.forEach((ds,di)=>{const meta=c.getDatasetMeta(di);if(meta.hidden)return;
  meta.data.forEach((el,i)=>{const v=ds.data[i];if(v==null||v===0)return;
   ctx.fillText(Number(v).toLocaleString(),el.x,el.y-4);});});
 ctx.restore();}};
const pctPlugin={id:'pctLabel',afterDatasetsDraw(c){const{ctx}=c;const ds=c.data.datasets[0];
 const tot=ds.data.reduce((a,b)=>a+(+b||0),0);if(!tot)return;ctx.save();
 ctx.font='800 12px Inter, sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
 c.getDatasetMeta(0).data.forEach((el,i)=>{const v=+ds.data[i]||0;if(!v)return;
  const pct=Math.round(v/tot*100);if(pct<5)return;
  const pos=el.tooltipPosition();
  ctx.fillStyle=(c.data.labels[i]==='Medium')?'#073B4C':'#fff';
  ctx.fillText(pct+'%',pos.x,pos.y);});
 ctx.restore();}};

// ---- profile ----
let curIdx=null;
function ordinal(n){return n+({1:'st',2:'nd',3:'rd'}[n]||'th');}
function ausLocatorSVG(v){if(!v.ll)return '';const lon=v.ll[1],lat=v.ll[0];
 const px=(lon-AUS.lonmin)*AUS.coslat*AUS.scale,py=(AUS.latmax-lat)*AUS.scale;
 const paths=AUS.states.map(d=>`<path d="${d}" fill="#EDE3C8" stroke="#073B4C" stroke-width="0.7"/>`).join('');
 return `<svg viewBox="0 0 ${AUS.w} ${AUS.h}" width="140" style="border:1.5px solid var(--navy);border-radius:6px;background:#EAF3F6;display:block">${paths}<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="4.6" fill="#EF476F" stroke="#fff" stroke-width="1.6"/></svg>`;}
function ausMapSVG(pts,w){w=w||300;if(!AUS.states||!AUS.states.length)return '';
 const paths=AUS.states.map(d=>`<path d="${d}" fill="#EDE3C8" stroke="#073B4C" stroke-width="0.7"/>`).join('');
 const dots=(pts||[]).map(ll=>{if(!ll)return '';const px=(ll[1]-AUS.lonmin)*AUS.coslat*AUS.scale,py=(AUS.latmax-ll[0])*AUS.scale;return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="4" fill="#EF476F" stroke="#fff" stroke-width="1.3"/>`;}).join('');
 return `<svg viewBox="0 0 ${AUS.w} ${AUS.h}" width="${w}" style="border:1.5px solid #073B4C;border-radius:6px;background:#EAF3F6;display:block;margin:0 auto;max-width:100%">${paths}${dots}</svg>`;}
function ausTourMap(items,w){w=w||400;if(!AUS.states||!AUS.states.length)return '';
 const paths=AUS.states.map(d=>`<path d="${d}" fill="#EDE3C8" stroke="#073B4C" stroke-width="0.7"/>`).join('');
 const draw=sub=>(items||[]).filter(it=>!!it.sub===sub&&it.ll).map(it=>{const px=(it.ll[1]-AUS.lonmin)*AUS.coslat*AUS.scale,py=(AUS.latmax-it.ll[0])*AUS.scale;const col=it.sub?'#EF476F':'#118AB2';return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="4" fill="${col}" stroke="#fff" stroke-width="1.3"/>`;}).join('');
 // draw non-subsidised first, subsidised on top
 return `<svg viewBox="0 0 ${AUS.w} ${AUS.h}" width="${w}" style="border:1.5px solid #073B4C;border-radius:6px;background:#EAF3F6;display:block;margin:0 auto;max-width:100%">${paths}${draw(false)}${draw(true)}</svg>`;}
function areaSummary(v,g){const em=g.em_pct,dec=g.decile,ra=(g.ra||'').replace(' Australia','');
 const emTxt=em!=null?`<b>${(+em).toFixed(1)}%</b> of young children here are developmentally vulnerable or at-risk on the AEDC emotional-maturity domain — ${em>=25.17?'<b>above</b>':'below'} the national average of about 25%. ${em>=25.17?'Higher rates point to greater developmental vulnerability among local children, which lifts the Index score.':'Lower rates ease the emotional-maturity part of the score.'}`:'Emotional-maturity data is not available for this area.';
 let decTxt='Disadvantage (SEIFA) data is not available for this area.';
 if(dec!=null){const band=dec<=3?'among the more socio-economically disadvantaged areas in Australia':dec<=7?'around the middle of the national distribution':'among the more advantaged areas in Australia';
   decTxt=`It sits in the <b>${ordinal(dec)} SEIFA decile</b> (1 = most disadvantaged 10% nationally), placing it ${band}.`;}
 const parts=[['emotional maturity (EM)',g.em_sub,MODEL.on.em],['disadvantage (D)',g.seifa_sub,MODEL.on.seifa],['remoteness (R)',g.rem_sub,MODEL.on.rem],['developmental vulnerability (DV2)',g.dv2_sub,MODEL.on.dv2]].filter(p=>p[2]&&p[1]!=null).sort((a,b)=>b[1]-a[1]);
 let why='';
 if(parts.length){const drivers=parts.filter(p=>p[1]>=6).map(p=>p[0]);
   why=`Under the current model the Access Index is <b>${v.cIndex!=null?v.cIndex.toFixed(1):'—'} / 10</b> (${v.cTier} priority). `+(drivers.length?`The score is lifted mainly by ${drivers.join(' and ')}.`:`No single factor is extreme; the score reflects a moderate mix of ${parts.map(p=>p[0]).join(', ')}.`);}
 const kids=v.cChild!=null?`About <b>${v.cChild.toLocaleString()}</b> children aged 0–14 live in this ${MODEL.geo==='catch'?'catchment':geoLabel().toUpperCase()}${v.cAges?` (${(v.cAges[0]||0).toLocaleString()} aged 0–4, ${(v.cAges[1]||0).toLocaleString()} 5–9, ${(v.cAges[2]||0).toLocaleString()} 10–14)`:''} — the scale of children who could be reached.`:'';
 const C=g.census;let cen='';
 if(C){const row=(l,val)=>val==null?'':`<div class="cl">${l}</div><div class="cv">${val}</div>`;
   const $=n=>'$'+Number(n).toLocaleString()+'/wk',pc=n=>n+'%';
   cen=`<div style="margin-top:8px;border-top:1px dashed var(--slate);padding-top:8px">
   <p style="margin:0 0 6px"><b>Community profile</b> <span class="muted">(ABS Census 2021, ${geoLabel().toUpperCase()})</span></p>
   <div class="cgrid">${[row('Median age',C.age),row('Median household income',C.hhinc!=null?$(C.hhinc):null),row('Median rent',C.rent!=null?$(C.rent):null),row('Unemployment',C.unemp!=null?pc(C.unemp):null),row('Single-parent families',C.oneparent!=null?pc(C.oneparent):null),row('Completed Year 12',C.y12!=null?pc(C.y12):null),row('First Nations',C.indig!=null?pc(C.indig):null),row('Language other than English at home',C.lote!=null?pc(C.lote):null),row('Rented homes',C.rental!=null?pc(C.rental):null),row('Social housing',C.social!=null?pc(C.social):null)].join('')}</div></div>`;}
 return `<div class="about" style="font-size:13px;line-height:1.5">
   <p><b>${v.sa2name||'This area'}</b> — ${[v.state,ra].filter(Boolean).join(', ')||'location'}.</p>
   <p>${emTxt}</p><p>${decTxt}</p>${kids?`<p>${kids}</p>`:''}<p>${why}</p>${cen}
   <p class="muted" style="margin-top:8px">Sources: AEDC 2024 (emotional-maturity domain), ABS SEIFA 2021 (IRSD), ABS Remoteness Areas, ABS ERP 2024 (child population), ABS Census 2021 General Community Profile (medians, family, education, labour force, cultural &amp; housing).</p></div>`;}
function openD(i){curIdx=i;const v=V[i];const g=v[MODEL.geo==='catch'?'sa2':MODEL.geo];let den=activeKeys().reduce((a,k)=>a+MODEL.pct[k],0);
 const _pct=(MODEL.scoring||'anchored')==='percentile';const _L=_pct?SA2LOOK[v.sa2code]:null;
 const submap=(_pct&&_L&&_L.pe2!=null)?(MODEL.geo==='sa3'?{em:_L.pe3,seifa:_L.pd3,rem:_L.pr3,dv2:_L.pv3}:{em:_L.pe2,seifa:_L.pd2,rem:_L.pr2,dv2:_L.pv2}):{em:g.em_sub,seifa:g.seifa_sub,rem:g.rem_sub,dv2:g.dv2_sub};
 const _Ld=SA2LOOK[v.sa2code];submap.db=_Ld?((MODEL.geo==='sa3')?_Ld.pdb3:_Ld.pdb2):null;
 let _catBanner='';
 if(MODEL.geo==='catch'){const _codes=venueCatchCodes(v);
  if(_codes.length>1){const wm={};INDKEYS.forEach(k=>{let nn=0,dd=0;_codes.forEach(cd=>{const L2=SA2LOOK[cd];if(!L2)return;const sb=communitySubs(cd,MODEL);if(sb&&sb[k]!=null){const w2=(L2.ch&&L2.ch>0)?L2.ch:1;nn+=sb[k]*w2;dd+=w2;}});wm[k]=dd?Math.round(nn/dd*100)/100:null;});
   INDKEYS.forEach(k=>submap[k]=wm[k]);
   _catBanner=`<div style="background:#FFF3D0;border:1.5px solid #B97E00;border-radius:7px;padding:7px 10px;font-size:11.5px;color:#7A5200;margin:8px 0"><b>Custom catchment · ${_codes.length} communities.</b> Sub-scores and the Index are child-weighted averages across the catchment. Edit it under Maintain area.</div>`;}
  else _catBanner=`<div class="muted" style="font-size:11px;margin:8px 0">Catchment geography: this venue has no custom catchment, so its own SA2 is used.</div>`;}
 const meta={em:'EM '+(g.em_pct!=null?(+g.em_pct).toFixed(1)+'% at-risk/vuln':'—'),seifa:'SEIFA decile '+(g.decile??'—'),rem:(g.ra||'').replace(' Australia',''),
   dv2:'vulnerable 2+ domains',db:_Ld&&_Ld.db2!=null?((MODEL.geo==='sa3'?_Ld.db3:_Ld.db2).toFixed(0)+' km to nearest venue'):'not computed yet'};
 const rows=IND.map(([k,label,col])=>{const on=MODEL.on[k];const sub=submap[k];const contrib=(on&&den&&sub!=null)?MODEL.pct[k]/den*sub:0;
  return `<div class="comprow"><div class="top"><span>${label} <span class="muted">(${meta[k]||'—'})</span>${on?'':' <span style="color:#EF476F">· OFF</span>'}</span><span>${sub!=null?(+sub).toFixed(1):'—'} / 10</span></div>
   <div class="compbar"><span style="width:${sub!=null?sub*10:0}%;background:${on?col:'#ccc'}"></span></div>
   <div class="muted" style="margin-top:2px">${on?`sub-score ${(+sub).toFixed(1)} × weight ${den?Math.round(MODEL.pct[k]/den*100):0}% = <b>${contrib.toFixed(2)}</b>`:'excluded from this model'}</div></div>`;}).join('');
 const activeParts=IND.filter(([k])=>MODEL.on[k]&&submap[k]!=null).map(([k,l,col])=>`<span style="color:${col};font-weight:700">${(+submap[k]).toFixed(1)}×${den?Math.round(MODEL.pct[k]/den*100):0}%</span>`).join(' + ')||'—';
 const html=`<div class="dhead"><span class="x" onclick="closeD()">×</span><h2>${v.name}</h2>
   <div class="loc">${[v.state,(g.ra||'').replace(' Australia',''),v.status].filter(Boolean).join(' · ')} · postcode ${v.postcode||'—'} · ${geoLabel().toUpperCase()} ${v.sa2name||''}</div></div>
  <div class="dbody">
   <div style="display:flex;gap:12px;align-items:center;margin-bottom:6px"><div class="card" style="padding:10px 16px;text-align:center"><div class="disp" style="font-size:34px;color:${TIERCOL[v.cTier]}">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</div><div class="muted">Access Index</div></div>
     <div><span class="chip tier-${v.cTier}" style="font-size:13px">${v.cTier} priority</span><br><br><span class="muted">Subsidy: </span><b>${v.cSub?Math.round(v.cSub*100)+'%':'none'}</b> · <span class="muted">Eligible: </span><b>${v.cElig}</b></div>
     <div style="margin-left:auto;text-align:center;cursor:pointer" title="Open the area checker — verify this venue's SA2/SA3 on a live map" onclick="closeD();openAreaChecker('edit',${i})">${ausLocatorSVG(v)}<div style="font-size:10px;font-weight:800;color:var(--pink);margin-top:3px;text-decoration:underline">Check location</div></div></div>
   ${v.address?`<div class="muted" style="font-size:11.5px;margin:4px 0 2px">${esc(v.address)}</div>`:''}${EDIT?`<button class="btn sec" style="margin:8px 0 2px" onclick="closeD();editVenue(${i})">✎ Edit details</button>`:''}
   <div class="muted" style="margin:8px 0 2px">Model: <b>${geoLabel().toUpperCase()}</b>, weights normalised across active indicators</div>
   ${rows}
   ${_catBanner}<div class="formula"><div class="muted">Index under the current model · ${(MODEL.scoring||'anchored')==='percentile'?'percentile scoring (sub-score ≈ share of communities with less need)':'anchored scoring (5 = national average)'}</div><div style="margin-top:4px">Index = ${activeParts} = <span class="big" style="color:${TIERCOL[v.cTier]}">${v.cIndex!=null?v.cIndex.toFixed(1):'—'}</span></div></div>
   <div class="card" style="padding:12px 14px;margin-top:14px;box-shadow:none;border:1.5px dashed var(--navy)">
     <div style="font-weight:700;margin-bottom:5px">Children in the area <span class="muted">(${geoLabel().toUpperCase()}, ERP 2024)</span></div>
     <div style="display:flex;gap:16px;flex-wrap:wrap;font-size:13px">${v.cAges?`<span><b>${(v.cAges[0]||0).toLocaleString()}</b> aged 0–4</span><span><b>${(v.cAges[1]||0).toLocaleString()}</b> 5–9</span><span><b>${(v.cAges[2]||0).toLocaleString()}</b> 10–14</span>`:`<span class="muted" style="font-size:11.5px;align-self:center">age bands shown per single area only</span>`}<span style="color:var(--pink)"><b>${(v.cChild||0).toLocaleString()}</b> total 0–14</span></div>
     <div class="muted" style="margin-top:6px">The Index measures need <i>intensity</i>; these counts show the <i>scale</i> of children who could be reached. ${v.cTier==='High'?'High-priority area — subsidy here benefits this group.':'A '+v.cTier+'-priority area under this model.'}</div>
   </div>
   <button class="btn sec" style="margin-top:14px" onclick="const p=document.getElementById('aboutArea');const h=p.classList.toggle('hidden');this.textContent=(h?'About the area ▾':'About the area ▴')">About the area ▾</button>
   <div class="hidden card" id="aboutArea" style="padding:12px 14px;margin-top:10px;box-shadow:none;border:1.5px solid var(--navy)">${areaSummary(v,g)}</div>
   <div class="calc"><h3>Fee &amp; discount calculator</h3>
     ${(()=>{const _t=activeTourObj();const _tv=_t?tvOf(v):null;if(!_tv)return '';
       return `<div style="font-size:11.5px;color:var(--pink);font-weight:700;margin-bottom:6px">● Linked to ${esc(_t.name)}${EDIT?' — changing the fee here updates the tour (staged until Save)':' — fee shown from the tour'}</div>`;})()}
     <div class="presets"><span class="muted" style="align-self:center">Package fee:</span><button onclick="setFee(12500)">$12.5k</button><button onclick="setFee(14000)">$14k</button><button onclick="setFee(16000)">$16k</button></div>
     <div class="row"><span>Presenter fee (editable)</span><span>$ <input type="number" id="fee" value="${(()=>{const _t=activeTourObj();const _tv=_t?tvOf(v):null;return _tv?(_tv.fee||0):12500;})()}" step="500" style="width:110px" oninput="calc()"></span></div>
     <div class="row"><span>Subsidy (from tier)</span><b id="cSubp"></b></div>
     <div class="row"><span>Discount</span><b id="cDisc" style="color:#06D6A0"></b></div>
     <hr style="border:none;border-top:1.5px solid var(--navy)"><div class="row"><span><b>Net fee to venue</b></span><span class="net" id="cNet"></span></div>
     <div class="muted" id="calcnote"></div></div>
   <button class="btn" style="margin-top:14px;width:100%" onclick="createVenueReport(${i})">Create venue report (PDF)</button></div>`;
 document.getElementById('drawer').innerHTML=html;document.getElementById('drawer').classList.add('open');document.getElementById('ov').classList.add('open');calc();}
function setFee(f){document.getElementById('fee').value=f;calc();}
let _calcSync=null;
function calc(){const v=V[curIdx];const fee=parseFloat(document.getElementById('fee').value)||0;const s=v.cSub||0;const disc=fee*s;
 document.getElementById('cSubp').textContent=Math.round(s*100)+'%';document.getElementById('cDisc').textContent=fmt$(disc);document.getElementById('cNet').textContent=fmt$(fee-disc);
 const t=activeTourObj();const tv=t?tvOf(v):null;
 let note=s>0?`${v.name} is High tier under this model, so it receives a ${Math.round(s*100)}% subsidy.`:`${v.name} is ${v.cTier} tier under this model, so no subsidy.`;
 if(tv&&s>0)note+=tv.confirmed?' Subsidy is confirmed on this tour.':' Subsidy is not yet confirmed on this tour (tick Tour subsidy in the list).';
 document.getElementById('calcnote').textContent=note;
 // Two-way link: on the active tour, the calculator edits the staged tour fee.
 if(tv&&EDIT&&(tv.fee||0)!==fee){tv.fee=Math.max(0,fee);
  clearTimeout(_calcSync);_calcSync=setTimeout(()=>{render();},350);}}
function closeD(){document.getElementById('drawer').classList.remove('open');document.getElementById('ov').classList.remove('open');}

// ---------- MAP ----------
// Basemap: Esri light-grey canvas plus its place-name reference layer.
// Labels go in their own pane ABOVE the choropleth (but below popups) so
// town and suburb names stay readable over the coloured areas.
function addBasemap(m,maxZoom){
 L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}',{maxZoom:maxZoom,attribution:'\u00a9 Esri \u00b7 \u00a9 OpenStreetMap contributors'}).addTo(m);
 try{const pane=m.createPane('lbls');pane.style.zIndex=650;pane.style.pointerEvents='none';
  L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Reference/MapServer/tile/{z}/{y}/{x}',{maxZoom:maxZoom,pane:'lbls'}).addTo(m);}catch(e){}}

let map=null,sa2Layer=null,venueLayer=null,mapMode='tier',paintScheduled=false,legendCtl=null;
function idxBand(x){return Math.min(9,Math.max(0,Math.floor(x)));}
function bandLabel(x){const b=idxBand(x);return b===9?'9+':String(b);}
// map areas obey the shared Tier + Access Index filters from the main filter bar
function passFilter(r){if(!r)return true;return (F.tier.size===0||F.tier.has(r.tier))&&(F.idx.size===0||F.idx.has(bandLabel(r.idx)))&&(F.state.size===0||F.state.has(r.st));}
const STATEBYDIGIT={'1':'NSW','2':'VIC','3':'QLD','4':'SA','5':'WA','6':'TAS','7':'NT','8':'ACT','9':'OT'};
function sa2State(code){return STATEBYDIGIT[String(code)[0]];}
function communitySubs(code,m){const L=SA2LOOK[code];if(!L)return null;
 const sa3=(m.geo==='sa3');
 const pct=(m.scoring||'anchored')==='percentile'&&L.pe2!=null;
 const sub=pct?(sa3?{em:L.pe3,seifa:L.pd3,rem:L.pr3,dv2:L.pv3}:{em:L.pe2,seifa:L.pd2,rem:L.pr2,dv2:L.pv2})
          :(sa3?{em:L.e3,seifa:L.d3,rem:L.r3,dv2:L.v3}:{em:L.e2,seifa:L.d2,rem:L.r2,dv2:L.v2});
 sub.db=sa3?L.pdb3:L.pdb2;
 return sub;}
function computeSA2(code){const L=SA2LOOK[code];if(!L)return null;
 const sub=communitySubs(code,MODEL);
 let num=0,den=0;for(const k of INDKEYS){if(MODEL.on[k]&&sub[k]!=null){num+=MODEL.pct[k]*sub[k];den+=MODEL.pct[k];}}
 if(den===0)return null;const idx=Math.round(num/den*10)/10;const tier=idx>=MODEL.thr.high?'High':idx>=MODEL.thr.med?'Medium':'Low';
 return {idx,tier,hv:L.hv,ch:L.ch,st:sa2State(code)};}
function idxColor(x){x=Math.max(0,Math.min(10,x));const s=[[0,[91,192,190]],[5,[255,209,102]],[10,[239,71,111]]];let a=s[0],b=s[2];for(let i=0;i<s.length-1;i++){if(x>=s[i][0]&&x<=s[i+1][0]){a=s[i];b=s[i+1];break;}}const t=(x-a[0])/((b[0]-a[0])||1);const c=a[1].map((v,i)=>Math.round(v+(b[1][i]-v)*t));return `rgb(${c[0]},${c[1]},${c[2]})`;}
function styleSA2(f){const r=computeSA2(f.properties.c);const gap=document.getElementById('mapGaps')&&document.getElementById('mapGaps').checked;
 if(r&&!passFilter(r))return {fillOpacity:0,opacity:0,weight:0};
 const fill=r?(mapMode==='tier'?TIERCOL[r.tier]:idxColor(r.idx)):'#dcdcdc';
 const st={fillColor:fill,color:'#8a8a8a',weight:0.25,fillOpacity:0.78};
 if(gap&&r&&r.tier==='High'&&r.hv===0){st.color='#073B4C';st.weight=1.3;st.fillOpacity=0.92;}
 return st;}
function paintMap(){if(sa2Layer)sa2Layer.setStyle(styleSA2);paintScheduled=false;updateLegend();}
function schedulePaint(){if(!map)return;if(paintScheduled)return;paintScheduled=true;requestAnimationFrame(paintMap);}
function paintMarkers(){if(!venueLayer)return;venueLayer.clearLayers();
 const tour=activeTourObj();const wrap=document.getElementById('mapTourWrap');
 if(wrap){wrap.style.display=tour?'':'none';const lbl=document.getElementById('mapTourOnlyLbl');if(lbl&&tour)lbl.textContent='only "'+tour.name+'"';}
 if(!document.getElementById('mapVenues').checked)return;
 const tourOnlyEl=document.getElementById('mapTourOnly');const tourOnly=!!(tour&&tourOnlyEl&&tourOnlyEl.checked);
 let fset;
 if(tourOnly){fset=new Set(tourVenues.map(x=>x.v).filter(Boolean));}
 else{const showAll=document.getElementById('mapVenuesAll')&&document.getElementById('mapVenuesAll').checked;fset=showAll?null:new Set(filtered());}
 V.forEach((v,i)=>{if(!v.ll)return;
   if(fset&&!fset.has(v))return;
   const m=L.circleMarker(v.ll,{radius:5,weight:1.3,color:'#073B4C',fillColor:TIERCOL[v.cTier]||'#999',fillOpacity:1});
   m.on('click',()=>openD(i));m.bindTooltip(v.name+' — '+v.cTier);m.addTo(venueLayer);});}
function setMapMode(m){mapMode=m;document.getElementById('mapmode_tier').classList.toggle('on',m==='tier');document.getElementById('mapmode_index').classList.toggle('on',m==='index');paintMap();paintMarkers();}
function updateLegend(){if(!legendCtl)return;let h='';
 if(mapMode==='tier'){h=`<b>Tier</b><br><i style="background:${TIERCOL.High}"></i>High<br><i style="background:${TIERCOL.Medium}"></i>Medium<br><i style="background:${TIERCOL.Low}"></i>Low<br><i style="background:#dcdcdc"></i>Not scored`;}
 else{h=`<b>Access Index</b><br><i style="background:${idxColor(9)}"></i>8–10<br><i style="background:${idxColor(6)}"></i>5–7<br><i style="background:${idxColor(3)}"></i>2–4<br><i style="background:${idxColor(0.5)}"></i>0–2`;}
 legendCtl.getContainer().innerHTML='<div class="maplegend">'+h+'</div>';}
function initMap(){if(map)return;
 map=L.map('map',{preferCanvas:true}).setView([-27,134],4);
 addBasemap(map,12);
 sa2Layer=L.geoJSON(SA2GEO,{style:styleSA2,onEachFeature:(f,l)=>{l.on('click',()=>{const r=computeSA2(f.properties.c);const t=r?`Index ${r.idx.toFixed(1)} · ${r.tier}<br>~${(r.ch||0).toLocaleString()} children 0–14${r.hv?'<br><b>has a venue</b>':''}`:'not scored';l.bindPopup(`<b>SA2 ${f.properties.c}</b><br>${t}`).openPopup();});}}).addTo(map);
 venueLayer=L.layerGroup().addTo(map);
 mapMode='tier';document.getElementById('mapmode_tier').classList.add('on');
 legendCtl=L.control({position:'bottomright'});legendCtl.onAdd=()=>L.DomUtil.create('div');legendCtl.addTo(map);
 updateLegend();}

// ============================================================
// EXPLORE — community map explorer
// Unit of analysis is the community, not the venue. Every community
// in Australia appears here, whether or not a venue sits in it.
// ============================================================
// Explore is built but switched off. Set EXPLORE_ON=true to bring it back:
// the nav item, the mobile tab, the burger link and its routes all follow this
// one flag. Nothing else needs changing.
const EXPLORE_ON=false;
if(!EXPLORE_ON){
 ['nav-explore','m-explore','ft-explore','wb-mapb'].forEach(id=>{const e=document.getElementById(id);if(e)e.style.display='none';});
}
let COMM={sa2:null,sa3:null,state:null},COMM_LOADING=false,COMM_ERR=null;
let CGEO='sa2',CLAYER='index',AEDCMODE='r';
let CLS={method:'q',n:5,ramp:'need',rev:false,opacity:78},CBREAKS=null;
let CF={tier:new Set(),state:new Set(),rem:new Set(),dec:new Set(),ven:new Set()};
let cGroup='',cSortKey='index',cSortDir=-1,cPage=1,cPageSize=50;

const CENSUSF=[['age','Median age','n0'],['hhinc','Median household income','money'],['prsinc','Median personal income','money'],
 ['rent','Median weekly rent','money'],['y12','Year 12 completion','pct'],['unemp','Unemployment','pct'],
 ['oneparent','One-parent families','pct'],['rental','Rented homes','pct'],['social','Social housing','pct'],
 ['indig','First Nations','pct'],['lote','Language other than English','pct']];

// hi:'good' means a HIGH value is a good thing, so the ramp is reversed by
// default and need shows hot. agg is how the measure rolls up to State level.
const CAT=[
 {g:'Access Index',items:[
  {k:'index',n:'Access Index',fmt:'n1',agg:'ch'},
  {k:'tier',n:'Priority tier',cat:true}]},
 {g:'AEDC 2024',items:[
  {k:'phy',n:'Physical health and wellbeing',aedc:true},
  {k:'soc',n:'Social competence',aedc:true},
  {k:'emo',n:'Emotional maturity',aedc:true},
  {k:'lan',n:'Language and cognitive skills',aedc:true},
  {k:'com',n:'Communication and general knowledge',aedc:true},
  {k:'dv1',n:'Vulnerable on one or more domains (DV1)',fmt:'pct',agg:'aedc_n'},
  {k:'dv2',n:'Vulnerable on two or more domains (DV2)',fmt:'pct',agg:'aedc_n'},
  {k:'ot5',n:'On track on all five domains',fmt:'pct',agg:'aedc_n',hi:'good'}],
  note:'AEDC 2024, children in their first year of full-time school. Areas with too few children are suppressed and show grey.'},
 {g:'Disadvantage',items:[{k:'decile',n:'SEIFA IRSD decile',fmt:'n0',agg:'ch',hi:'good'}],
  note:'Decile 1 is the most disadvantaged tenth of areas, decile 10 the least.'},
 {g:'Remoteness',items:[{k:'ra',n:'Remoteness class',cat:true}]},
 {g:'Children',items:[
  {k:'c04',n:'Aged 0 to 4',fmt:'n0',agg:'sum'},
  {k:'c59',n:'Aged 5 to 9',fmt:'n0',agg:'sum'},
  {k:'c1014',n:'Aged 10 to 14',fmt:'n0',agg:'sum'},
  {k:'ch',n:'Total 0 to 14',fmt:'n0',agg:'sum'},
  {k:'pop',n:'Total population',fmt:'n0',agg:'sum'},
  {k:'ch_share',n:'Children as a share of population',fmt:'pct',agg:'pop'}],
  note:'ABS estimated resident population, 30 June 2024.'},
 {g:'Community profile',items:CENSUSF.map(f=>({k:f[0],n:f[1],fmt:f[2],agg:'pop',hi:f[0]==='y12'?'good':undefined})),
  note:'ABS Census 2021.'},
 {g:'Cultural infrastructure',items:[
  {k:'venues',n:'Venues in this community',fmt:'n0',agg:'sum'},
  {k:'hasven',n:'Has a venue',cat:true}],
  note:'Venues in our register. Absence here means we do not hold one, not that none exists.'}];

function catItem(k){for(const g of CAT)for(const it of g.items)if(it.k===k)return it;return CAT[0].items[0];}
function layerItem(){return catItem(CLAYER);}
function layerField(){const it=layerItem();return it.aedc?it.k+'_'+AEDCMODE:it.k;}
function layerName(){const it=layerItem();return it.n+(it.aedc?(AEDCMODE==='v'?' — vulnerable':' — vulnerable or at risk'):'');}
function layerFmt(){const it=layerItem();return it.aedc?'pct':(it.fmt||'n1');}
function isCatLayer(){return !!layerItem().cat;}

function cfmt(v,f){if(v==null||(typeof v==='number'&&!isFinite(v)))return '—';
 if(f==='pct')return (Math.round(v*10)/10)+'%';
 if(f==='money')return '$'+Math.round(v).toLocaleString();
 if(f==='n0')return Math.round(v).toLocaleString();
 return (Math.round(v*10)/10).toLocaleString();}

// ---- scoring ----
function applyModelSub(sub){let num=0,den=0;
 for(const k of INDKEYS){if(MODEL.on[k]&&sub[k]!=null){num+=MODEL.pct[k]*sub[k];den+=MODEL.pct[k];}}
 if(den===0)return null;return Math.round(num/den*10)/10;}
function cTierOf(x){return x==null?null:(x>=MODEL.thr.high?'High':x>=MODEL.thr.med?'Medium':'Low');}

function recomputeComm(){if(!COMM.sa2)return;
 COMM.sa2.forEach(r=>{const c=computeSA2(r.code);r._idx=c?c.idx:null;r._tier=c?c.tier:null;});
 COMM.sa3.forEach(r=>{r._idx=applyModelSub({em:r.em_sub,seifa:r.d_sub,rem:r.r_sub,dv2:r.dv2_sub});r._tier=cTierOf(r._idx);});
 // State index is the child-weighted mean of the SA2 indices inside it.
 const acc={};COMM.sa2.forEach(r=>{if(r._idx==null||!r.state)return;const a=acc[r.state]||(acc[r.state]={n:0,d:0});const w=r.ch||0;a.n+=r._idx*w;a.d+=w;});
 COMM.state.forEach(r=>{const a=acc[r.code];r._idx=a&&a.d?Math.round(a.n/a.d*10)/10:null;r._tier=cTierOf(r._idx);});
 CBREAKS=null;}

// ---- build the State rows by rolling the SA2 rows up ----
const STATENAME={NSW:'New South Wales',VIC:'Victoria',QLD:'Queensland',SA:'South Australia',
 WA:'Western Australia',TAS:'Tasmania',NT:'Northern Territory',ACT:'Australian Capital Territory',OT:'Other Territories'};
function buildStateRows(rows){
 const SUMF=['c04','c59','c1014','ch','pop','venues','aedc_n'];
 const WF=[];CAT.forEach(g=>g.items.forEach(it=>{if(it.cat||it.agg==='sum'||it.k==='index')return;
   if(it.aedc){WF.push([it.k+'_v','aedc_n']);WF.push([it.k+'_r','aedc_n']);}else WF.push([it.k,it.agg||'ch']);}));
 const by={};
 rows.forEach(r=>{const s=r.state;if(!s)return;const t=by[s]||(by[s]={code:s,name:STATENAME[s]||s,state:s,_n:0});
   t._n++;SUMF.forEach(f=>{t[f]=(t[f]||0)+(+r[f]||0);});
   WF.forEach(([f,wk])=>{const v=r[f];if(v==null)return;const w=+r[wk]||0;if(!w)return;
     const a=t['_w'+f]||(t['_w'+f]={n:0,d:0});a.n+=v*w;a.d+=w;});});
 return Object.values(by).map(t=>{WF.forEach(([f])=>{const a=t['_w'+f];t[f]=a&&a.d?Math.round(a.n/a.d*100)/100:null;delete t['_w'+f];});
   t.ch_share=t.pop?Math.round(t.ch/t.pop*1000)/10:null;
   t.decile=t.decile==null?null:Math.round(t.decile);
   t.ra=null;t.sa3_code=null;return t;}).sort((a,b)=>a.name.localeCompare(b.name));}

// ---- load ----
async function loadComm(){if(COMM.sa2||COMM_LOADING)return;COMM_LOADING=true;COMM_ERR=null;
 try{
  const [a,b]=await Promise.all([sbAll('community_sa2','*'),sbAll('community_sa3','*')]);
  const num=r=>{Object.keys(r).forEach(k=>{if(k!=='code'&&k!=='name'&&k!=='state'&&k!=='ra'&&k!=='sa3_code'&&r[k]!=null&&r[k]!=='')r[k]=+r[k];});return r;};
  COMM.sa2=a.map(num);COMM.sa3=b.map(num);COMM.state=buildStateRows(COMM.sa2);
  recomputeComm();initCommFilters();renderCatalogue();setCGeoNote();
  const sk=document.getElementById('cmapSkelNote');if(sk&&GEO_READY)sk.remove();
  if(curPage==='xmap'&&GEO_READY&&!cmap)initCommMap();
 }catch(e){console.error('community data',e);COMM_ERR=e.message;}
 COMM_LOADING=false;renderComm();}
function setCGeoNote(){const n=document.getElementById('cgeoNote');if(!n)return;
 const c=commRows().length.toLocaleString();
 n.textContent=CGEO==='sa2'?c+' SA2 communities. The finest level we hold, and the level the Index is built on.'
  :CGEO==='sa3'?c+' SA3 regions. Rates come from the published SA3 figures, not averaged up from SA2s.'
  :c+' states and territories. Counts are summed; rates are averaged weighted by the children they describe.';}

function commRows(){return (COMM[CGEO]||[]);}
function commGeoLabel(){return CGEO==='sa2'?'SA2 community':CGEO==='sa3'?'SA3 region':'State or territory';}

// ---- values ----
function layerVal(r){const it=layerItem();
 if(it.k==='index')return r._idx;
 if(it.k==='tier')return r._tier;
 if(it.k==='ra')return r.ra;
 if(it.k==='hasven')return r.venues>0?'Yes':'No';
 const v=r[layerField()];return (v==null||v==='')?null:+v;}

// ---- filters ----
function cBuildMulti(id,key,vals){const el=document.getElementById(id);if(!el)return;CF[key].clear();
 el.innerHTML=`<button type="button" onclick="toggleMs('${id}',event)"><span id="${id}_lbl">All</span><span>▾</span></button><div class="panel">${vals.map(v=>`<label class="opt"><input type="checkbox" value="${esc(v)}" onchange="cMsChange('${id}','${key}')">${esc(v)}</label>`).join('')}</div>`;}
function cMsChange(id,key){const s=CF[key];s.clear();document.getElementById(id).querySelectorAll('input:checked').forEach(c=>s.add(c.value));
 document.getElementById(id+'_lbl').textContent=s.size?s.size+' selected':'All';cPage=1;renderComm();}
function initCommFilters(){
 cBuildMulti('cmTier','tier',['High','Medium','Low']);
 cBuildMulti('cmState','state',Object.keys(STATENAME).filter(s=>(COMM.sa2||[]).some(r=>r.state===s)));
 cBuildMulti('cmRem','rem',['Major Cities of Australia','Inner Regional Australia','Outer Regional Australia','Remote Australia','Very Remote Australia']);
 cBuildMulti('cmDec','dec',['1','2','3','4','5','6','7','8','9','10']);
 cBuildMulti('cmVen','ven',['Has a venue','No venue']);}
function resetCF(){const q=document.getElementById('cq');if(q)q.value='';const t=document.getElementById('cThr');if(t)t.value='';
 Object.values(CF).forEach(s=>s.clear());
 ['cmTier','cmState','cmRem','cmDec','cmVen'].forEach(id=>{const b=document.getElementById(id);if(!b)return;
  b.querySelectorAll('input:checked').forEach(c=>c.checked=false);const l=document.getElementById(id+'_lbl');if(l)l.textContent='All';});
 cPage=1;renderComm();}
function commFiltered(){const q=(document.getElementById('cq')||{}).value||'';const qq=q.trim().toLowerCase();
 const thrEl=document.getElementById('cThr');const thr=thrEl&&thrEl.value!==''?+thrEl.value:null;
 return commRows().filter(r=>{
  if(qq&&!(String(r.name||'').toLowerCase().includes(qq)||String(r.code).includes(qq)))return false;
  if(CF.tier.size&&!CF.tier.has(r._tier))return false;
  if(CF.state.size&&!CF.state.has(r.state))return false;
  if(CF.rem.size&&!CF.rem.has(r.ra))return false;
  if(CF.dec.size&&!CF.dec.has(String(r.decile)))return false;
  if(CF.ven.size){const h=(r.venues||0)>0?'Has a venue':'No venue';if(!CF.ven.has(h))return false;}
  if(thr!=null&&!isCatLayer()){const v=layerVal(r);if(v==null||v<thr)return false;}
  return true;});}
function toggleCommFilters(){const fc=document.getElementById('commFilterCard');fc.classList.toggle('opendrawer');
 fc.style.display=fc.classList.contains('opendrawer')?'':'none';}
function renderCommChips(){const el=document.getElementById('cfchips');if(!el)return;
 const q=(document.getElementById('cq')||{}).value||'';const thrEl=document.getElementById('cThr');
 const CL={tier:'Tier',state:'State',rem:'Remote',dec:'Decile',ven:'Venue'};
 let h='',n=0;
 if(q){n++;h+=`<span class="fchip2" onclick="document.getElementById('cq').value='';renderComm()"><b>“${esc(q)}”</b> ✕</span>`;}
 Object.keys(CF).forEach(k=>CF[k].forEach(v=>{n++;const s=k==='rem'?String(v).replace(' Australia','').replace(' of',''):v;
  h+=`<span class="fchip2" onclick="cRemoveVal('${k}','${esc(v)}')">${CL[k]}: <b>${esc(s)}</b> ✕</span>`;}));
 if(thrEl&&thrEl.value!==''){n++;h+=`<span class="fchip2" onclick="document.getElementById('cThr').value='';renderComm()">≥ <b>${esc(thrEl.value)}</b> ✕</span>`;}
 if(n>1)h+=`<span class="fchip2" style="border-style:dashed" onclick="resetCF()">Clear all ✕</span>`;
 el.innerHTML=h;const b=document.getElementById('cFiltersBtn');if(b)b.textContent='Filters'+(n?' ('+n+')':'');}
function cRemoveVal(key,val){const id={tier:'cmTier',state:'cmState',rem:'cmRem',dec:'cmDec',ven:'cmVen'}[key];
 const box=document.getElementById(id);if(box){box.querySelectorAll('input').forEach(c=>{if(c.value===val)c.checked=false;});cMsChange(id,key);}else renderComm();}

// ---- classification and colour ----
function quantileBreaks(vals,n){const s=vals.slice().sort((a,b)=>a-b),out=[];
 for(let i=1;i<n;i++)out.push(s[Math.floor(i*s.length/n)]);return out;}
function equalBreaks(vals,n){const mn=Math.min.apply(null,vals),mx=Math.max.apply(null,vals),out=[];
 for(let i=1;i<n;i++)out.push(mn+(mx-mn)*i/n);return out;}
// Classes are capped at the number of distinct values, so a small geography
// (States) or a tight filter still gets a coloured map rather than a blank one.
function ensureBreaks(){if(CBREAKS||isCatLayer())return CBREAKS;
 const vals=commRows().map(layerVal).filter(v=>v!=null&&isFinite(v));
 if(!vals.length){CBREAKS={b:[],min:0,max:0,counts:[],n:0};return CBREAKS;}
 const mn=Math.min.apply(null,vals),mx=Math.max.apply(null,vals);
 const n=Math.min(CLS.n,new Set(vals).size);
 if(n<2){CBREAKS={b:[],min:mn,max:mx,counts:[vals.length],n:1};return CBREAKS;}
 const b=(CLS.method==='q'?quantileBreaks:equalBreaks)(vals,n);
 const counts=new Array(n).fill(0);vals.forEach(v=>counts[classOf(v,b)]++);
 CBREAKS={b,min:mn,max:mx,counts,n};return CBREAKS;}
function classOf(v,b){let i=0;while(i<b.length&&v>=b[i])i++;return i;}
const RAMPS={need:[[91,192,190],[255,209,102],[239,71,111]],blue:[[222,238,245],[62,107,163],[7,59,76]]};
function rampAt(name,t){const s=RAMPS[name]||RAMPS.need;t=Math.max(0,Math.min(1,t));
 const seg=1/(s.length-1);let i=Math.min(s.length-2,Math.floor(t/seg));const f=(t-i*seg)/seg;
 const c=s[i].map((v,j)=>Math.round(v+(s[i+1][j]-v)*f));return `rgb(${c[0]},${c[1]},${c[2]})`;}
function defaultRev(){return layerItem().hi==='good';}
function classColour(ci,n){n=n||(CBREAKS?CBREAKS.n:CLS.n)||CLS.n;let t=n<2?0.5:ci/(n-1);
 if(CLS.rev!==defaultRev())t=1-t;return rampAt(CLS.ramp,t);}
const RACOL={'Major Cities of Australia':'#DEEEF5','Inner Regional Australia':'#9EC6DC','Outer Regional Australia':'#5B95BE','Remote Australia':'#9B5DE5','Very Remote Australia':'#5B2E8C'};
function commColour(r){const v=layerVal(r);if(v==null)return null;
 const it=layerItem();
 if(it.k==='tier')return TIERCOL[v]||null;
 if(it.k==='ra')return RACOL[v]||null;
 if(it.k==='hasven')return v==='Yes'?'#EF476F':'#DEEEF5';
 if(CLS.ramp==='tier'&&it.k==='index')return TIERCOL[cTierOf(v)]||null;
 const br=ensureBreaks();if(!br||!br.n)return null;
 return classColour(classOf(v,br.b),br.n);}

// ---- map ----
let cmap=null,cLayer=null,cVenLayer=null,cLegend=null,cPaintQ=false,CLOOK={},CPASS=null;
function parentOf(sa2code){return CGEO==='sa2'?String(sa2code):CGEO==='sa3'?String(sa2code).slice(0,5):sa2State(sa2code);}
function rebuildLookup(){CLOOK={};commRows().forEach(r=>{CLOOK[r.code]=r;});
 const f=commFiltered();CPASS=new Set(f.map(r=>r.code));}
function styleComm(f){const r=CLOOK[parentOf(f.properties.c)];
 if(!r||!CPASS.has(r.code))return {fillOpacity:0,opacity:0,weight:0};
 const col=commColour(r);
 const st={fillColor:col||'#dcdcdc',color:'#8a8a8a',weight:0.25,fillOpacity:col?CLS.opacity/100:0.35};
 const ov=document.getElementById('ovNoVenue');
 if(ov&&ov.checked&&(r.venues||0)===0){st.color='#073B4C';st.weight=1.1;}
 return st;}
function paintCommMap(){if(cLayer){rebuildLookup();cLayer.setStyle(styleComm);}cPaintQ=false;updateCommLegend();}
function scheduleCommPaint(){if(!cmap||cPaintQ)return;cPaintQ=true;requestAnimationFrame(paintCommMap);}
function paintCommMarkers(){if(!cVenLayer)return;cVenLayer.clearLayers();
 const on=document.getElementById('ovVenues');if(!on||!on.checked)return;
 V.forEach((v,i)=>{if(!v.ll)return;
  const m=L.circleMarker(v.ll,{radius:4,weight:1.2,color:'#fff',fillColor:'#073B4C',fillOpacity:1});
  m.bindTooltip(v.name);m.on('click',()=>openD(i));m.addTo(cVenLayer);});}
function commPopup(r){
 const rows=[];const push=(l,v,hi)=>rows.push(`<tr${hi?' class="hilite"':''}><td>${l}</td><td>${v}</td></tr>`);
 const it=layerItem();
 if(it.k!=='index')push(layerName(),isCatLayer()?esc(String(layerVal(r)||'—')):cfmt(layerVal(r),layerFmt()),true);
 push('Access Index',r._idx==null?'—':r._idx.toFixed(1)+' · '+r._tier,it.k==='index');
 push('Children 0–14',cfmt(r.ch,'n0'));
 if(r.decile!=null)push('Disadvantage decile',r.decile);
 if(r.dv2!=null)push('Vulnerable 2+ domains',cfmt(r.dv2,'pct'));
 push('Venues',r.venues||0);
 const meta=CGEO==='sa2'?('SA2 '+r.code+(r.ra?' · '+String(r.ra).replace(' Australia',''):'')):CGEO==='sa3'?('SA3 '+r.code):'State';
 return `<div class="commcard"><h4>${esc(r.name||r.code)}</h4><div class="cmeta">${esc(meta)}${r.state?' · '+esc(r.state):''}</div>
  <table>${rows.join('')}</table>
  ${(r.venues||0)===0?'<div style="margin-top:6px;font-size:11px;color:var(--pink);font-weight:700">No venue in our register</div>':''}</div>`;}
function attachComm(f,l){l.on('click',()=>{const r=CLOOK[parentOf(f.properties.c)];
 l.bindPopup(r?commPopup(r):'<b>Not scored</b>').openPopup();});}
function initCommMap(){if(cmap)return;
 cmap=L.map('cmap',{preferCanvas:true}).setView([-27,134],4);
 addBasemap(cmap,12);
 rebuildLookup();
 cLayer=L.geoJSON(SA2GEO,{style:styleComm,onEachFeature:attachComm}).addTo(cmap);
 cVenLayer=L.layerGroup().addTo(cmap);
 cLegend=L.control({position:'bottomright'});cLegend.onAdd=()=>L.DomUtil.create('div');cLegend.addTo(cmap);
 updateCommLegend();paintCommMarkers();}
function refreshCommGeoLayer(){if(!cmap)return;
 if(cLayer){try{cmap.removeLayer(cLayer);}catch(e){}}
 rebuildLookup();
 cLayer=L.geoJSON(SA2GEO,{style:styleComm,onEachFeature:attachComm}).addTo(cmap);
 updateCommLegend();}
function updateCommLegend(){if(!cLegend)return;const it=layerItem();let h='<b>'+esc(layerName())+'</b><br>';
 if(it.k==='tier'){h+=['High','Medium','Low'].map(t=>`<i style="background:${TIERCOL[t]}"></i>${t}`).join('<br>');}
 else if(it.k==='ra'){h+=Object.keys(RACOL).map(k=>`<i style="background:${RACOL[k]}"></i>${k.replace(' Australia','')}`).join('<br>');}
 else if(it.k==='hasven'){h+=`<i style="background:#EF476F"></i>Has a venue<br><i style="background:#DEEEF5"></i>No venue`;}
 else if(CLS.ramp==='tier'&&it.k==='index'){h+=['High','Medium','Low'].map(t=>`<i style="background:${TIERCOL[t]}"></i>${t}`).join('<br>');}
 else{const br=ensureBreaks();const f=layerFmt();
  if(!br||!br.n)h+='<span style="color:#777">no data for this measure</span>';
  else if(br.n===1)h+=`<i style="background:${classColour(0,1)}"></i>${cfmt(br.min,f)} <span style="color:#888">(${br.counts[0]})</span>`;
  else{const edges=[br.min].concat(br.b,[br.max]);const parts=[];
   for(let i=br.n-1;i>=0;i--)parts.push(`<i style="background:${classColour(i,br.n)}"></i>${cfmt(edges[i],f)} – ${cfmt(edges[i+1],f)} <span style="color:#888">(${br.counts[i]})</span>`);
   h+=parts.join('<br>');
   if(br.n<CLS.n)h+=`<br><span style="color:#888;font-size:10px">${br.n} classes — only ${br.n} distinct values</span>`;}}
 h+='<br><i style="background:#dcdcdc"></i>No data';
 cLegend.getContainer().innerHTML='<div class="maplegend">'+h+'</div>';}

// ---- Map builder controls ----
function renderCatalogue(){const el=document.getElementById('catalogue');if(!el)return;
 el.innerHTML=CAT.map((g,gi)=>{
  const open=g.items.some(it=>it.k===CLAYER);
  return `<div class="catgrp${open||gi===0?'':' collapsed'}"><div class="catgh" onclick="this.parentNode.classList.toggle('collapsed')">${esc(g.g)}<span class="cc">▾</span></div>
   <div class="catgb">${g.items.map(it=>`<a class="catopt${it.k===CLAYER?' on':''}" onclick="setLayer('${it.k}')">${esc(it.n)}</a>`).join('')}
   ${g.note?`<div class="catnote">${esc(g.note)}</div>`:''}</div></div>`;}).join('');
 const row=document.getElementById('aedcModeRow');if(row)row.style.display=layerItem().aedc?'':'none';
 const ln=document.getElementById('layerNote');
 if(ln){const it=layerItem();
  ln.textContent=it.k==='index'?'The Access Index under the model currently applied. Change the weights in the Model panel and the map follows.'
   :isCatLayer()?'A category layer, so classification does not apply.'
   :'Colouring is set in Classification below. High values are '+(it.hi==='good'?'a good sign':'a sign of need')+'.';}}
function setLayer(k){CLAYER=k;CBREAKS=null;CLS.rev=defaultRev();
 const rv=document.getElementById('clsRev');if(rv)rv.checked=CLS.rev;
 const tl=document.getElementById('cThrLbl');if(tl)tl.textContent=layerName()+' at least';
 renderCatalogue();renderComm();}
function setAedcMode(m){AEDCMODE=m;CBREAKS=null;
 document.querySelectorAll('#aedcModeRow [data-am]').forEach(b=>b.classList.toggle('on',b.dataset.am===m));renderComm();}
function setCGeo(g){CGEO=g;CBREAKS=null;cPage=1;
 document.querySelectorAll('#cgeoBtns [data-cg]').forEach(b=>b.classList.toggle('on',b.dataset.cg===g));
 setCGeoNote();refreshCommGeoLayer();renderComm();}
function setClsMethod(m){CLS.method=m;CBREAKS=null;document.querySelectorAll('#clsMethod [data-cm]').forEach(b=>b.classList.toggle('on',b.dataset.cm===m));renderComm();}
function setClsN(n){CLS.n=n;CBREAKS=null;document.querySelectorAll('#clsN [data-cn]').forEach(b=>b.classList.toggle('on',+b.dataset.cn===n));renderComm();}
function setRamp(r){CLS.ramp=r;document.querySelectorAll('#clsRamp [data-cr]').forEach(b=>b.classList.toggle('on',b.dataset.cr===r));renderComm();}
function setRev(v){CLS.rev=v;renderComm();}
function setOpacity(v){CLS.opacity=+v;const e=document.getElementById('clsOpacityVal');if(e)e.textContent=v+'%';scheduleCommPaint();}
function setCGroup(v){cGroup=v;cPage=1;renderComm();}
function toggleMapbFloat(){floatCard('mapbCard','mapbFloatBtn',380,88,400);renderCatalogue();}
function mapbDragStart(e){cardDragStart('mapbCard',e);}

// ---- KPIs ----
function renderCKpis(a){const el=document.getElementById('ckpis');if(!el)return;
 const ch=a.reduce((s,r)=>s+(+r.ch||0),0);
 const hi=a.filter(r=>r._tier==='High').length;
 const withV=a.filter(r=>(r.venues||0)>0).length;
 const idx=a.filter(r=>r._idx!=null);
 const mean=idx.length?idx.reduce((s,r)=>s+r._idx,0)/idx.length:0;
 const hiNo=a.filter(r=>r._tier==='High'&&(r.venues||0)===0).length;
 const K=(v,l,c)=>`<div class="kpi"><div class="kv"${c?` style="color:${c}"`:''}>${v}</div><div class="kl">${l}</div></div>`;
 el.innerHTML=K(a.length.toLocaleString(),commGeoLabel()+(a.length===1?'':'s'))
  +K(ch.toLocaleString(),'Children 0–14','#118AB2')
  +K(mean.toFixed(1),'Mean Access Index')
  +K(hi.toLocaleString(),'High priority','#EF476F')
  +K(withV.toLocaleString(),'With a venue')
  +K(hiNo.toLocaleString(),'High priority, no venue','#EF476F');}

// ---- list ----
const CCOLS=()=>{const c=[['name',commGeoLabel()],['code','Code'],['state','State'],['index','Index'],['tier','Tier']];
 if(!isCatLayer()&&layerItem().k!=='index')c.push(['layer',layerName()]);
 c.push(['decile','D decile'],['dv2','DV2 %'],['ch','Children 0–14'],['venues','Venues']);
 if(CGEO!=='state')c.push(['ra','Remoteness']);
 return c;};
function cSortVal(r,k){switch(k){case 'name':return String(r.name||'').toLowerCase();case 'code':return String(r.code);
 case 'state':return r.state||'';case 'index':return r._idx==null?-1:r._idx;
 case 'tier':return {High:3,Medium:2,Low:1}[r._tier]||0;case 'layer':{const v=layerVal(r);return typeof v==='number'?v:(v==null?-1:String(v));}
 case 'ra':return r.ra||'';default:return r[k]==null?-1:+r[k];}}
function setCSort(k){if(cSortKey===k)cSortDir=-cSortDir;else{cSortKey=k;cSortDir=(k==='name'||k==='code'||k==='state'||k==='ra')?1:-1;}cPage=1;renderComm();}
function setCPage(n){cPage=n;renderComm();}
function setCPageSize(v){cPageSize=+v;cPage=1;renderComm();}
function renderCommList(a){const th=document.getElementById('cthead'),tb=document.getElementById('ctbody');if(!th||!tb)return;
 const cols=CCOLS();
 th.innerHTML=cols.map(([k,l])=>`<th onclick="setCSort('${k}')" style="cursor:pointer;white-space:nowrap">${esc(l)}${cSortKey===k?(cSortDir>0?' ▲':' ▼'):''}</th>`).join('');
 const s=a.slice().sort((x,y)=>{const vx=cSortVal(x,cSortKey),vy=cSortVal(y,cSortKey);
  return (vx<vy?-1:vx>vy?1:0)*cSortDir||String(x.name).localeCompare(String(y.name));});
 const total=s.length,pages=Math.max(1,Math.ceil(total/cPageSize));if(cPage>pages)cPage=pages;
 const start=(cPage-1)*cPageSize,view=s.slice(start,start+cPageSize);
 const cell=(r,k)=>{switch(k){
  case 'name':return esc(r.name||r.code);case 'code':return esc(String(r.code));case 'state':return esc(r.state||'—');
  case 'index':return r._idx==null?'—':r._idx.toFixed(1);
  case 'tier':return r._tier?`<span class="tbadge" style="background:${TIERCOL[r._tier]}">${r._tier}</span>`:'—';
  case 'layer':{const v=layerVal(r);return typeof v==='number'?cfmt(v,layerFmt()):esc(String(v||'—'));}
  case 'decile':return r.decile==null?'—':r.decile;
  case 'dv2':return r.dv2==null?'—':cfmt(r.dv2,'pct');
  case 'ch':return (r.ch||0).toLocaleString();
  case 'venues':return r.venues||0;
  case 'ra':return esc(String(r.ra||'—').replace(' Australia',''));
  default:return '—';}};
 const numeric={index:1,decile:1,dv2:1,ch:1,venues:1,layer:1};
 let h='';
 if(cGroup){const gk=r=>cGroup==='state'?(r.state||'—'):cGroup==='tier'?(r._tier||'—'):(String(r.ra||'—').replace(' Australia',''));
  const seen={};view.forEach(r=>{const g=gk(r);if(!seen[g]){seen[g]=1;
   h+=`<tr class="grouphdr"><td colspan="${cols.length}">${esc(g)} · ${s.filter(x=>gk(x)===g).length.toLocaleString()} of ${total.toLocaleString()}</td></tr>`;}
   h+=`<tr onclick="openCommRow('${esc(String(r.code))}')" style="cursor:pointer">`+cols.map(([k])=>`<td${numeric[k]?' class="right"':''}>${cell(r,k)}</td>`).join('')+'</tr>';});}
 else view.forEach(r=>{h+=`<tr onclick="openCommRow('${esc(String(r.code))}')" style="cursor:pointer">`+cols.map(([k])=>`<td${numeric[k]?' class="right"':''}>${cell(r,k)}</td>`).join('')+'</tr>';});
 tb.innerHTML=h||`<tr><td colspan="${cols.length}" style="padding:18px;text-align:center;color:var(--slate)">No communities match these filters.</td></tr>`;
 const pg=document.getElementById('cpager');
 if(pg){const opts=[25,50,100,250].map(n=>`<option value="${n}"${n===cPageSize?' selected':''}>${n}</option>`).join('');
  let nav='';if(pages>1){nav=`<span style="margin-left:auto;display:flex;gap:6px;align-items:center">
   <button class="btn sec" style="padding:4px 10px;font-size:12px" ${cPage<=1?'disabled':''} onclick="setCPage(${cPage-1})">‹</button>
   <span style="font-size:12px">Page ${cPage} of ${pages}</span>
   <button class="btn sec" style="padding:4px 10px;font-size:12px" ${cPage>=pages?'disabled':''} onclick="setCPage(${cPage+1})">›</button></span>`;}
  pg.innerHTML=`<label>Show <select onchange="setCPageSize(this.value)">${opts}</select> per page</label> <span>${total?`Showing <b>${start+1}–${Math.min(start+cPageSize,total)}</b> of <b>${total.toLocaleString()}</b>`:'None'}</span>${nav}`;}}
function openCommRow(code){const r=CLOOK[code]||commRows().find(x=>String(x.code)===String(code));if(!r)return;
 openCommModal(r);}
function openCommModal(r){
 const sec=(t,rows)=>rows.length?`<div style="margin-top:12px"><div style="font-family:'Charlie Kingdom';font-size:14px;color:var(--navy);margin-bottom:4px">${t}</div><table style="width:100%;border-collapse:collapse">${rows.join('')}</table></div>`:'';
 const tr=(l,v)=>`<tr><td style="padding:3px 0;font-size:12.5px;color:var(--slate)">${esc(l)}</td><td style="padding:3px 0;text-align:right;font-weight:700;font-size:12.5px;color:var(--navy)">${v}</td></tr>`;
 const aedc=[];['phy','soc','emo','lan','com'].forEach(k=>{const it=catItem(k);const v=r[k+'_'+AEDCMODE];if(v!=null)aedc.push(tr(it.n,cfmt(v,'pct')));});
 ['dv1','dv2','ot5'].forEach(k=>{if(r[k]!=null)aedc.push(tr(catItem(k).n,cfmt(r[k],'pct')));});
 const kids=[['c04','Aged 0 to 4'],['c59','Aged 5 to 9'],['c1014','Aged 10 to 14'],['ch','Total 0 to 14'],['pop','Total population']]
   .filter(f=>r[f[0]]!=null).map(f=>tr(f[1],cfmt(r[f[0]],'n0')));
 if(r.ch_share!=null)kids.push(tr('Children as a share of population',cfmt(r.ch_share,'pct')));
 const prof=CENSUSF.filter(f=>r[f[0]]!=null).map(f=>tr(f[1],cfmt(r[f[0]],f[2])));
 const head=[tr('Access Index',r._idx==null?'—':`${r._idx.toFixed(1)} <span class="tbadge" style="background:${TIERCOL[r._tier]}">${r._tier}</span>`)];
 if(r.decile!=null)head.push(tr('SEIFA IRSD decile',r.decile));
 if(r.ra)head.push(tr('Remoteness',r.ra));
 head.push(tr('Venues in our register',r.venues||0));
 const meta=CGEO==='sa2'?'SA2 '+r.code:CGEO==='sa3'?'SA3 '+r.code:'State or territory';
 const html=`<div class="dhead"><span class="x" onclick="closeD()">×</span><h2>${esc(r.name||r.code)}</h2>
   <div style="font-size:12px;color:var(--slate)">${esc(meta)}${r.state?' · '+esc(r.state):''}</div></div>
   ${sec('',head)}${sec('AEDC 2024',aedc)}${sec('Children and population',kids)}${sec('Community profile, Census 2021',prof)}
   ${r.aedc_n!=null?`<div class="muted" style="margin-top:12px;font-size:11px">AEDC percentages are based on ${Math.round(r.aedc_n).toLocaleString()} children with valid scores. Areas with too few children are suppressed by the AEDC and show no figure.</div>`:''}`;
 document.getElementById('drawer').innerHTML=html;
 document.getElementById('drawer').classList.add('open');document.getElementById('ov').classList.add('open');}

// ---- charts ----
function drawCommCharts(a){const tiers=['High','Medium','Low'];
 const tc=tiers.map(t=>a.filter(r=>r._tier===t).length);
 const it=layerItem();
 document.getElementById('cHistTitle').textContent=isCatLayer()?'Access Index distribution':layerName();
 const hv=(isCatLayer()?a.map(r=>r._idx):a.map(layerVal)).filter(v=>v!=null&&isFinite(v));
 let labels=[],counts=[],cols=[];
 if(hv.length){const mn=Math.min.apply(null,hv),mx=Math.max.apply(null,hv),nb=10,w=(mx-mn)/nb||1;
  for(let i=0;i<nb;i++){const lo=mn+i*w;labels.push(cfmt(lo,isCatLayer()?'n1':layerFmt()));
   counts.push(hv.filter(v=>v>=lo&&(i===nb-1?v<=lo+w:v<lo+w)).length);
   cols.push(isCatLayer()?TIERCOL[cTierOf(lo+w/2)]:(CLS.ramp==='tier'&&it.k==='index'?TIERCOL[cTierOf(lo+w/2)]:rampAt(CLS.ramp,CLS.rev!==defaultRev()?1-i/(nb-1):i/(nb-1))));}}
 mk('cxHist','bar',{labels,datasets:[{data:counts,backgroundColor:cols,borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});
 const tot=tc.reduce((x,y)=>x+y,0)||1;
 mk('cxTier','doughnut',{labels:tiers,datasets:[{data:tc,backgroundColor:[TIERCOL.High,TIERCOL.Medium,TIERCOL.Low],borderColor:'#073B4C',borderWidth:1.5}]},
  {plugins:{legend:{position:'right',labels:{generateLabels(c){return c.data.labels.map((l,i)=>({text:l+'  '+Math.round(c.data.datasets[0].data[i]/tot*100)+'%',fillStyle:c.data.datasets[0].backgroundColor[i],strokeStyle:'#073B4C',lineWidth:1.5,index:i}));}}},
   tooltip:{callbacks:{label:cx=>cx.label+': '+cx.parsed.toLocaleString()+' ('+Math.round(cx.parsed/tot*100)+'%)'}}}},[pctPlugin]);
 const stC={};a.forEach(r=>{if(r.state)stC[r.state]=(stC[r.state]||0)+1;});
 const sts=Object.keys(stC).sort((x,y)=>stC[y]-stC[x]||x.localeCompare(y));
 mk('cxState','bar',{labels:sts,datasets:[{data:sts.map(s=>stC[s]),backgroundColor:'#EF476F',borderColor:'#073B4C',borderWidth:1}]},{layout:{padding:{top:18}},plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}},[barValuePlugin]);
 const rlab=Object.keys(RACOL);
 mk('cxRem','bar',{labels:['Major\nCities','Inner\nReg','Outer\nReg','Remote','Very\nRemote'],datasets:[{data:rlab.map(x=>a.filter(r=>r.ra===x).length),backgroundColor:rlab.map(x=>RACOL[x]),borderColor:'#073B4C',borderWidth:1}]},{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true}}});
 mk('cxChild','bar',{labels:tiers,datasets:[{data:tiers.map(t=>a.filter(r=>r._tier===t).reduce((s,r)=>s+(+r.ch||0),0)),backgroundColor:[TIERCOL.High,TIERCOL.Medium,TIERCOL.Low],borderColor:'#073B4C',borderWidth:1}]},
  {layout:{padding:{top:18}},plugins:{legend:{display:false}},scales:{y:{beginAtZero:true,ticks:{callback:v=>Number(v).toLocaleString()}}}},[barValuePlugin]);
 mk('cxCover','bar',{labels:tiers,datasets:[
   {label:'Has a venue',data:tiers.map(t=>a.filter(r=>r._tier===t&&(r.venues||0)>0).length),backgroundColor:'#073B4C',borderColor:'#073B4C',borderWidth:1},
   {label:'No venue',data:tiers.map(t=>a.filter(r=>r._tier===t&&(r.venues||0)===0).length),backgroundColor:'#DEEEF5',borderColor:'#073B4C',borderWidth:1}]},
  {plugins:{legend:{position:'bottom'}},scales:{x:{stacked:true},y:{stacked:true,beginAtZero:true,ticks:{callback:v=>Number(v).toLocaleString()}}}});}

// ---- the Explore render loop ----
function isCommPage(p){return p==='xmap'||p==='xlist'||p==='xchart';}
function renderComm(){if(!isCommPage(curPage))return;
 const host=document.getElementById('cmapNote');
 if(COMM_ERR){if(host)host.innerHTML='<span style="color:var(--pink)">Community data could not be loaded — run explore-data.sql in Supabase, then reload. ('+esc(COMM_ERR)+')</span>';return;}
 if(!COMM.sa2){if(host)host.textContent='Loading communities…';return;}
 const a=commFiltered();
 renderCKpis(a);renderCommChips();
 const gb=document.getElementById('cGroupBy');if(gb&&gb.value!==cGroup)gb.value=cGroup;
 if(curPage==='xmap'){if(!cmap){if(GEO_READY)initCommMap();}else scheduleCommPaint();
  if(host)host.innerHTML='Showing <b>'+a.length.toLocaleString()+'</b> of '+commRows().length.toLocaleString()+' '+esc(commGeoLabel().toLowerCase())+'s, coloured by <b>'+esc(layerName())+'</b>. Click any area for its profile. Grey means no data for this measure.';}
 if(curPage==='xlist')renderCommList(a);
 if(curPage==='xchart'){document.getElementById('cchartHead').textContent='Analysis of '+a.length.toLocaleString()+' '+commGeoLabel().toLowerCase()+(a.length===1?'':'s');drawCommCharts(a);}}

// ---------- live data from Supabase ----------
const SBH={apikey:SB_KEY,Authorization:'Bearer '+SB_KEY};
async function sbOne(path){const r=await fetch(SB_URL+'/rest/v1/'+path,{headers:SBH});if(!r.ok)throw new Error('REST '+path+' → '+r.status+' '+(await r.text()).slice(0,120));return r.json();}
async function sbAll(table,select){let out=[],from=0,step=1000;for(;;){const r=await fetch(`${SB_URL}/rest/v1/${table}?select=${select}`,{headers:Object.assign({Range:`${from}-${from+step-1}`},SBH)});if(!r.ok)throw new Error(table+' → '+r.status+' '+(await r.text()).slice(0,120));const j=await r.json();out=out.concat(j);if(j.length<step)break;from+=step;}return out;}
function setProgress(p){const b=document.getElementById('loadbar');if(!b)return;b.style.width=Math.max(0,Math.min(100,p))+'%';
 if(p>=100)setTimeout(()=>{b.style.opacity='0';setTimeout(()=>{b.style.width='0';b.style.opacity='1';},450);},350);}
function hideSkeleton(){const k=document.getElementById('skelWrap');if(k)k.style.display='none';}
function showLoadError(msg){hideSkeleton();setProgress(100);
 const host=document.querySelector('.maincol');if(!host)return;
 const el=document.createElement('div');el.className='loaderr';
 el.innerHTML=`<div style="font-family:'Charlie Kingdom';font-size:20px;color:var(--pink);margin-bottom:6px">Couldn't load the data</div>
  <div style="font-size:13px;color:var(--slate);line-height:1.55">${esc(msg)}</div>
  <div style="display:flex;gap:8px;margin-top:14px;flex-wrap:wrap"><button class="btn" onclick="location.reload()">Try again</button><button class="btn sec" onclick="signOut()">Sign out</button></div>`;
 host.insertBefore(el,host.firstChild);}
let GEO_READY=false;
async function loadGeometry(){
 try{
  const r=await fetch(SB_URL+'/storage/v1/object/authenticated/geo/sa2_boundaries.geojson',{headers:{Authorization:'Bearer '+authToken(),apikey:SB_KEY}});
  SA2GEO=r.ok?await r.json():await fetch(SB_URL+'/storage/v1/object/public/geo/sa2_boundaries.geojson').then(r2=>{if(!r2.ok)throw new Error('geojson → '+r2.status);return r2.json();});
  GEO_READY=true;
  const note=document.getElementById('mapSkelNote');if(note)note.remove();
  const cnote=document.getElementById('cmapSkelNote');if(cnote)cnote.remove();
  if(isCommPage(curPage)&&COMM.sa2){if(!cmap)initCommMap();else refreshCommGeoLayer();
   setTimeout(()=>{if(cmap){cmap.invalidateSize();paintCommMap();paintCommMarkers();}},60);}
  if(map&&sa2Layer){try{map.removeLayer(sa2Layer);}catch(e){}sa2Layer=null;}
  if(curPage==='map'){if(!map)initMap();else{sa2Layer=L.geoJSON(SA2GEO,{style:styleSA2,onEachFeature:(f,l)=>{l.on('click',()=>{const rr=computeSA2(f.properties.c);const t=rr?`Index ${rr.idx.toFixed(1)} · ${rr.tier}<br>~${(rr.ch||0).toLocaleString()} children 0–14${rr.hv?'<br><b>has a venue</b>':''}`:'not scored';l.bindPopup(`<b>SA2 ${f.properties.c}</b><br>${t}`).openPopup();});}}).addTo(map);paintMap();paintMarkers();}}
 }catch(e){console.warn('geometry failed:',e);const note=document.getElementById('mapSkelNote');if(note)note.innerHTML='<span style="color:var(--pink)">Map boundaries could not be loaded — venue pins still work.</span>';}}
async function boot(){
 try{
  setProgress(12);
  const [venues,scores,cfg]=await Promise.all([
    sbAll('venue_full','*'),
    sbAll('sa2_scores','sa2_code,sa2_name,e2,d2,r2,e3,d3,r3,v2,v3,ch,hv,irsd,pe2,pd2,pr2,pv2,pe3,pd3,pr3,pv3,db2,pdb2,db3,pdb3').catch(()=>sbAll('sa2_scores','sa2_code,sa2_name,e2,d2,r2,e3,d3,r3,v2,v3,ch,hv,irsd,pe2,pd2,pr2,pv2,pe3,pd3,pr3,pv3').catch(()=>sbAll('sa2_scores','sa2_code,sa2_name,e2,d2,r2,e3,d3,r3,v2,v3,ch,hv'))),
    sbOne('app_config?select=key,value')
  ]);
  setProgress(62);
  V=venues; V.forEach((v,i)=>v._i=i); DATA.venues=V;
  SA2LOOK={}; const nn=x=>x==null?null:+x; scores.forEach(s=>{SA2LOOK[s.sa2_code]={nm:s.sa2_name||null,e2:+s.e2,d2:+s.d2,r2:+s.r2,e3:+s.e3,d3:+s.d3,r3:+s.r3,v2:nn(s.v2),v3:nn(s.v3),ch:nn(s.ch),hv:+s.hv,irsd:nn(s.irsd),pe2:nn(s.pe2),pd2:nn(s.pd2),pr2:nn(s.pr2),pv2:nn(s.pv2),pe3:nn(s.pe3),pd3:nn(s.pd3),pr3:nn(s.pr3),pv3:nn(s.pv3),db2:nn(s.db2),pdb2:nn(s.pdb2),db3:nn(s.db3),pdb3:nn(s.pdb3)};});
  const cf={}; (cfg||[]).forEach(r=>cf[r.key]=r.value); if(cf.aus_locator)AUS=cf.aus_locator; if(cf.params){P=cf.params; if(P.medThr!=null){MODEL.thr.med=+P.medThr; const e=document.getElementById('tMed'); if(e)e.value=P.medThr;}}
  DATA.params=P;
  hideSkeleton();
  buildInd();updateSubnote();setScoringButtons();recompute();initFilters();restoreFilters();render();renderAuth();
  setProgress(78);
  loadGeometry();
  try{MODELS=(await sbAll('models','id,name,description,config,is_preset,created_at,starred,sort_order')).map(m=>({id:m.id,name:m.name,description:m.description,config:m.config,date:fmtDate(m.created_at),starred:!!m.starred,ord:m.sort_order==null?9999:+m.sort_order}));sortModels();renderModels();}
  catch(mErr){
   try{MODELS=(await sbAll('models','id,name,description,config,is_preset,created_at')).map(m=>({id:m.id,name:m.name,description:m.description,config:m.config,date:fmtDate(m.created_at),starred:false,ord:9999}));
    MODELS.sort((a,b)=>(''+a.name).localeCompare(b.name));renderModels();
    if(EDIT)toast('Models loaded without stars/ordering — run model-order.sql in Supabase to enable them.',null,true);}
   catch(m2){console.warn('models not loaded (create the table with models.sql):',m2);}}
  setProgress(90);
  try{const vc=await sbAll('venue_catchments','venue_id,sa2_code');CATCH={};vc.forEach(r=>{(CATCH[r.venue_id]=CATCH[r.venue_id]||[]).push(String(r.sa2_code));});recompute();}
  catch(cErr){console.warn('catchments not loaded (run venue-catchments.sql to enable):',cErr);}
  await loadTours();loadAllTourVenues();restoreState();
  setProgress(100);
 }catch(e){
  console.error(e);
  showLoadError(e.message+' — check that the tables are loaded and the read policies from schema.sql / auth.sql are applied.');
 }
}
initAuth();
</script></body></html>"""
HTML=HTML.replace("__FONT__",font_b64).replace("__LOGOSVG__",logo_svg_b64).replace("__INTER__",inter_b64).replace("__POA__",poa_json).replace("__SBURL__",SB_URL).replace("__SBKEY__",SB_KEY)
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(HTML,encoding="utf-8")
print("built",OUT,len(HTML),"bytes")
