const fs=require('fs'),{JSDOM}=require('jsdom'),vm=require('vm');
const HTML=fs.readFileSync(require('path').join(__dirname,'..','dist','index.html'),'utf8');
let js=HTML.match(/<script>([\s\S]*)<\/script>\s*<\/body>/)[1].replace(/\ninitAuth\(\);\s*$/,'\n');
js=js.replace('const sbc=','let sbc='); // tests swap in a fake Supabase client
if(process.env.EXPLORE_ON==='1')js=js.replace('const EXPLORE_ON=false;','const EXPLORE_ON=true;');

function makeL(){
 const layer=()=>({addTo(){return this;},setStyle(){},clearLayers(){},on(){return this;},
   bindPopup(){return this;},bindTooltip(){return this;},openPopup(){return this;},addLayer(){},removeLayer(){}});
 const L={
  map:()=>({setView(){return this;},invalidateSize(){},removeLayer(){},addLayer(){},on(){return this;},fitBounds(){}}),
  tileLayer:()=>layer(),
  geoJSON:(gj,opt)=>{const l=layer();l._gj=gj;l._opt=opt;
    if(opt&&opt.onEachFeature&&gj&&gj.features)gj.features.forEach(f=>opt.onEachFeature(f,layer()));
    return l;},
  layerGroup:()=>layer(),
  circleMarker:()=>layer(),
  control:()=>{const c={_el:{innerHTML:''},onAdd:null,addTo(){return this;},getContainer(){return this._el;}};return c;},
  DomUtil:{create:()=>({innerHTML:''})}
 };
 return L;
}

function boot(opts={}){
 const dom=new JSDOM(HTML,{runScripts:'outside-only',pretendToBeVisual:true,url:'https://x.test/'});
 const ctx=dom.getInternalVMContext();
 const w=dom.window;
 w.L=makeL();
 w.Chart=function(){this.destroy=()=>{};};
 w.Chart.register=()=>{};
 w.fetch=async()=>({ok:true,json:async()=>[],text:async()=>''});
 w.requestAnimationFrame=cb=>cb();
 w.matchMedia=w.matchMedia||(()=>({matches:false,addListener(){},removeListener(){}}));
 vm.runInContext(js,ctx);
 w.__run=(code)=>vm.runInContext(code,ctx);
 return w;
}
module.exports={boot,HTML,js};
