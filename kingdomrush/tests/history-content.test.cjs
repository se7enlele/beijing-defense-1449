const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const web=path.join(__dirname,'../web');
const ctx={window:{}};
vm.runInNewContext(fs.readFileSync(path.join(web,'history_data.js'),'utf8'),ctx);
test('all eighteen history questions retain unique IDs and valid source references',()=>{
  const questions=Object.values(ctx.window.HISTORY_STAGES).flatMap(s=>s.questions);
  assert.equal(questions.length,18);
  assert.equal(new Set(questions.map(q=>q.id)).size,18);
  for(const q of questions){
    assert.equal(q.options.length,3);
    assert.ok(Number.isInteger(q.answer)&&q.answer>=0&&q.answer<q.options.length);
    assert.ok(q.sourceIds.length);
    for(const id of q.sourceIds)assert.match(ctx.window.HISTORY_SOURCES[id]?.url||'',/^https:\/\//);
  }
});
test('wave-six notices match the eight- and ten-wave stages',()=>{
  const data={window:{}};
  vm.runInNewContext(fs.readFileSync(path.join(web,'data.js'),'utf8'),data);
  const levels=data.KR_DATA.levels;
  for(const index of [1,2]){
    const remaining=levels[index].waves.length-6;
    assert.match(ctx.window.HISTORY_STAGES[index].waveNews[5],new RegExp('还剩 '+remaining+' 波'));
  }
});
