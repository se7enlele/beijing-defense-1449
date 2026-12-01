const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');const crypto=require('node:crypto');const vm=require('node:vm');
const ROOT=path.resolve(__dirname,'../..'),WEB=path.join(ROOT,'kingdomrush/web');const scope={};vm.createContext(scope);for(const f of ['sprites.js','sounds.js'])vm.runInContext(fs.readFileSync(path.join(WEB,f),'utf8'),scope);
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
test('release sprites are real single-frame PNGs with valid dimensions and foot anchors',()=>{
 assert.equal(Object.keys(scope.KR_SPRITES).length,30);
 for(const [name,s] of Object.entries(scope.KR_SPRITES)){const b=fs.readFileSync(path.join(WEB,'assets',s.file));assert.equal(b.subarray(1,4).toString(),'PNG',name);assert.equal(b.readUInt32BE(16),s.width,name);assert.equal(b.readUInt32BE(20),s.height,name);assert.equal(s.frames,1,name);assert.equal(s.anchorX,.5,name);assert.equal(s.anchorY,1,name);assert.ok(Number.isFinite(s.drawWidth||s.width)&&Number.isFinite(s.drawHeight||s.height),name);}
});
test('all nine reachable sound IDs resolve to nonempty licensed audio files',()=>{
 assert.equal(Object.keys(scope.KR_SOUNDS).length,9);const provenance=JSON.parse(fs.readFileSync(path.join(WEB,'assets/provenance.json')));
 for(const [id,file] of Object.entries(scope.KR_SOUNDS)){const b=fs.readFileSync(path.join(WEB,'assets',file));assert.ok(b.length>500,id);const p=provenance.find(p=>p.file===file);assert.equal(p.license,'CC0-1.0');assert.equal(hash(b),p.sha256);for(const source of p.sources)assert.ok(fs.existsSync(path.join(ROOT,source)),source);}
});
test('retained battlefield images exactly match the three approved new maps',()=>{
 const expected={'2347.png':'c21e812cfa75c8074933e0d2e4165eb8e64c906bcfaa5cc3ae4f2b8321c56615','2344.png':'13816fb8d082a91c25718e7764e7295921750b59038b62b0da68f38bcd4fc41c','2341.png':'5a707e8e7cbc8f21e084585d2e0f65a1177e776456dd398cf1877d692cb753d6'};
 for(const [name,sha] of Object.entries(expected))assert.equal(hash(fs.readFileSync(path.join(WEB,'assets/images',name))),sha);
});
test('current source tree contains no inventoried legacy media or extracted duplicate directories',()=>{
 const legacy=new Set(JSON.parse(fs.readFileSync(path.join(ROOT,'docs/legacy-media-fingerprints.json'))).sha256);assert.equal(fs.existsSync(path.join(ROOT,'kingdomrush/assets')),false);assert.equal(fs.existsSync(path.join(ROOT,'kingdomrush/analysis')),false);
 function walk(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(dir,e.name)):[path.join(dir,e.name)])}
 for(const file of [...walk(path.join(WEB,'assets')),...walk(path.join(ROOT,'art-source'))]){assert.equal(file.endsWith('.bak'),false,file);assert.equal(legacy.has(hash(fs.readFileSync(file))),false,file);}
});
