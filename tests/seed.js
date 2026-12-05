// Synthetic community data with hand-checkable numbers.
// Two NSW SA2s in one SA3, one VIC SA2, all with distinct profiles.
const SA2=[
 {code:'101021007',name:'Alpha',state:'NSW',sa3_code:'10102',em_sub:2,d_sub:9,r_sub:2.5,dv2_sub:3,decile:2,
  ra:'Inner Regional Australia',ch:1000,c04:300,c59:350,c1014:350,pop:5000,ch_share:20,
  aedc_n:100,phy_v:10,phy_r:20,soc_v:8,soc_r:18,emo_v:12,emo_r:25,lan_v:6,lan_r:14,com_v:7,com_r:15,
  dv1:30,dv2:15,ot5:50,age:38,hhinc:1500,prsinc:700,rent:300,y12:55,unemp:5,oneparent:16,rental:30,social:4,indig:5,lote:10,venues:1},
 {code:'101021008',name:'Beta',state:'NSW',sa3_code:'10102',em_sub:8,d_sub:10,r_sub:10,dv2_sub:7,decile:1,
  ra:'Very Remote Australia',ch:3000,c04:900,c59:1100,c1014:1000,pop:10000,ch_share:30,
  aedc_n:400,phy_v:30,phy_r:45,soc_v:28,soc_r:40,emo_v:32,emo_r:50,lan_v:26,lan_r:38,com_v:27,com_r:39,
  dv1:60,dv2:40,ot5:20,age:30,hhinc:900,prsinc:400,rent:180,y12:35,unemp:12,oneparent:28,rental:55,social:20,indig:45,lote:8,venues:0},
 {code:'201011001',name:'Gamma',state:'VIC',sa3_code:'20101',em_sub:1,d_sub:2,r_sub:0,dv2_sub:1,decile:9,
  ra:'Major Cities of Australia',ch:2000,c04:600,c59:700,c1014:700,pop:20000,ch_share:10,
  aedc_n:500,phy_v:4,phy_r:9,soc_v:3,soc_r:8,emo_v:5,emo_r:11,lan_v:2,lan_r:6,com_v:3,com_r:7,
  dv1:12,dv2:5,ot5:70,age:35,hhinc:2200,prsinc:1100,rent:450,y12:80,unemp:3,oneparent:9,rental:40,social:2,indig:1,lote:35,venues:2}];
const SA3=[
 {code:'10102',name:'Queanbeyan',state:'NSW',sa3_code:'10102',em_sub:6,d_sub:9.5,r_sub:7.5,dv2_sub:5,decile:2,
  ra:'Outer Regional Australia',ch:4000,c04:1200,c59:1450,c1014:1350,pop:15000,ch_share:26.7,
  aedc_n:500,phy_v:26,phy_r:40,soc_v:24,soc_r:36,emo_v:28,emo_r:45,lan_v:22,lan_r:33,com_v:23,com_r:34,
  dv1:54,dv2:35,ot5:26,age:32,hhinc:1050,prsinc:480,rent:210,y12:40,unemp:10,oneparent:25,rental:49,social:16,indig:35,lote:8,venues:1},
 {code:'20101',name:'Melbourne City',state:'VIC',sa3_code:'20101',em_sub:1,d_sub:2,r_sub:0,dv2_sub:1,decile:9,
  ra:'Major Cities of Australia',ch:2000,c04:600,c59:700,c1014:700,pop:20000,ch_share:10,
  aedc_n:500,phy_v:4,phy_r:9,soc_v:3,soc_r:8,emo_v:5,emo_r:11,lan_v:2,lan_r:6,com_v:3,com_r:7,
  dv1:12,dv2:5,ot5:70,age:35,hhinc:2200,prsinc:1100,rent:450,y12:80,unemp:3,oneparent:9,rental:40,social:2,indig:1,lote:35,venues:2}];
const LOOK={};
SA2.forEach(r=>{const p=SA3.find(s=>s.code===r.sa3_code);
 LOOK[r.code]={e2:r.em_sub,d2:r.d_sub,r2:r.r_sub,v2:r.dv2_sub,
  e3:p.em_sub,d3:p.d_sub,r3:p.r_sub,v3:p.dv2_sub,ch:r.ch,hv:r.venues>0?1:0};});
const GEO={type:'FeatureCollection',features:SA2.map(r=>({type:'Feature',properties:{c:r.code},geometry:{type:'Polygon',coordinates:[[[0,0],[1,0],[1,1],[0,0]]]}}))};
module.exports={SA2,SA3,LOOK,GEO};
