/* Full normal-budget campaign acceptance. No forced victories or economic/stat edits.
   Browser virtual frames accelerate the real application requestAnimationFrame loop. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const URL=process.env.BASE_URL||'http://127.0.0.1:18868/';
const OUT=process.env.OUT_DIR||fs.mkdtempSync(path.join(os.tmpdir(),'beijing1449-'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{
 const browser=await chromium.launch({headless:true,...(process.env.CHROME_PATH?{executablePath:process.env.CHROME_PATH}:{})});const context=await browser.newContext({viewport:{width:1440,height:1100}});
 await context.addInitScript(()=>{localStorage.setItem('atb-kingdomrush-frontiers-v1',JSON.stringify({stars:{},muted:true,difficulty:'normal'}));window.__now=1;performance.now=()=>window.__now;requestAnimationFrame=callback=>{window.__nextFrame=callback;return 1};});
 const page=await context.newPage();const errors=[],bad=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text())});page.on('response',r=>{if(r.status()>=400)bad.push([r.status(),r.url()])});
 await page.goto(URL);await page.locator('#start-button').click();const results=[];
 async function snapshot(){return page.evaluate(()=>{const g=krApp.game;return {status:g.status,time:g.time,gold:g.gold,lives:g.lives,kills:g.kills,wave:g.wave,cooldowns:{...g.cooldowns},hero:{...g.hero},enemies:g.enemies.filter(e=>!e.dead&&e.x>35&&e.x<765&&e.y>80&&e.y<555).sort((a,b)=>b.distance/b.path.length-a.distance/a.path.length).map(e=>({x:e.x,y:e.y,hp:e.hp})),towers:g.towers.map(t=>({...t,nextCost:t.level<3?g.stats(t.type,t.level+1).cost:null})),costs:Object.fromEntries(Object.keys(KR.TYPES).map(t=>[t,g.stats(t).cost]))}})}
 async function target(id,p){await page.locator('#'+id).click();const box=await page.locator('#battle').boundingBox();await page.locator('#battle').click({position:{x:p.x*box.width/800,y:p.y*box.height/600}})}
 for(let levelIndex=0;levelIndex<3;levelIndex++){
  if(levelIndex){await page.locator('#next-stage-button').click();}
  const {order,scores}=await page.evaluate(()=>{const g=krApp.game;const samples=g.paths.flatMap(r=>r[0].points.filter((p,i)=>i%4===0));const score=h=>samples.reduce((s,p)=>s+Math.max(0,1-Math.hypot(p[0]-h.x,(p[1]-h.y)/.7)/120),0);return {order:[...g.holders].sort((a,b)=>score(b)-score(a)).map(h=>h.index),scores:Object.fromEntries(g.holders.map(h=>[h.index,score(h)]))}});
  async function act(){
   let g=await snapshot();if(g.status!=='playing')return;
   for(const t of g.towers.filter(t=>t.level<3).sort((a,b)=>scores[b.index]-scores[a.index]))if(g.gold>=t.nextCost){await page.locator('#site-select').selectOption(String(t.index));await page.locator('[data-upgrade=""]').click();break;}
   g=await snapshot();const n=order.find(i=>!g.towers.some(t=>t.index===i));
   if(n!==undefined){const type=g.towers.length%3===0?'mage':'archer';if(g.gold>=g.costs[type]){await page.locator('#site-select').selectOption(String(n));await page.locator(`[data-build="${type}"]`).click();}}
   g=await snapshot();const p=g.enemies[0];if(p){if(g.cooldowns.reinforce===0)await target('reinforce-button',p);if(g.cooldowns.fire===0&&(g.enemies.length>=4||p.hp>400))await target('fire-button',p);if(g.hero.hp>0&&Math.hypot(g.hero.tx-p.x,g.hero.ty-p.y)>80)await target('hero-button',p);}
  }
  for(let i=0;i<6;i++)await act();await page.locator('#wave-button').click();let lastWave=0;
  for(let step=0;step<600;step++){
   await act();await page.evaluate(()=>{for(let i=0;i<120;i++){window.__now+=1000/60;window.__nextFrame(window.__now);}});const s=await snapshot();
   if(s.wave!==lastWave){lastWave=s.wave;if(s.wave===4)await page.screenshot({path:path.join(OUT,`battle-stage-${levelIndex+1}.png`),fullPage:true});console.log(`Stage ${levelIndex+1} wave ${s.wave}: time=${s.time.toFixed(1)} kills=${s.kills} lives=${s.lives}`);}
   if(s.status!=='playing')break;
  }
  const s=await snapshot();assert.equal(s.status,'won',JSON.stringify({levelIndex,...s}));assert.equal(s.lives,20);assert.equal(s.kills,[84,308,363][levelIndex]);assert.equal(s.wave,[6,8,10][levelIndex]);await page.locator('#result-dialog[open]').waitFor();assert.equal(await page.locator('#history-summary li').count(),3);await page.screenshot({path:path.join(OUT,`victory-stage-${levelIndex+1}.png`),fullPage:true});results.push({levelIndex,status:s.status,lives:s.lives,kills:s.kills,waves:s.wave,simulatedSeconds:s.time,gold:s.gold});
  if(levelIndex===2){await page.locator('#next-stage-button').click();assert.equal(await page.locator('#campaign-dialog').evaluate(e=>e.open),true);assert.equal(await page.locator('#campaign-grid button').count(),3);assert.equal(await page.evaluate(()=>krApp.loadLevel(3,true)),false);}
 }
 await page.setViewportSize({width:390,height:844});assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);await page.screenshot({path:path.join(OUT,'mobile-campaign.png')});assert.deepEqual(errors,[]);assert.deepEqual(bad,[]);
 fs.writeFileSync(path.join(OUT,'full-playthrough.json'),JSON.stringify({baseURL:URL,method:'real UI construction/upgrade/targeting and actual app frame loop; normal budget; all enemies spawned/killed; no forced end state',results,errors,bad},null,2));console.log('PASS all three full normal-budget battles; 755 actual kills; no missing resources; output '+OUT);await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
