const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['Pixel 7']});const p=await c.newPage();
await p.addInitScript(()=>{window.SIKEPO_FORCE_HOUR=11;window.SIKEPO_FORCE_CUACA='CERAH'});
await p.goto('https://kotasikepo.com/',{waitUntil:'networkidle'});await p.waitForTimeout(3000);await p.getByText('Lihat-lihat dulu').click().catch(()=>{});
await p.evaluate(()=>{document.querySelectorAll('body *').forEach(e=>{if(e.tagName!=='CANVAS'&&!e.querySelector('canvas'))e.style.visibility='hidden'})});
for(const [n,c,v,z] of [['a',14,5,2.2],['b',-2,3,2.4],['c',19,3,2.4],['d',6,4,1.2]]){await p.evaluate(([c,v,z])=>{const x=120+c*34+v*-44,y=-20+c*17+v*22;PETA.cam(x,y-10,z)},[c,v,z]);await p.waitForTimeout(1500);await p.screenshot({path:(process.argv[2]||'.')+'/bg_'+n+'.png'});}
await b.close();})();
