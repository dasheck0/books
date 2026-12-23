// Run with Node.js 22.13+ from any working directory. No packages required.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {DatabaseSync} = require('node:sqlite');
const read = file => fs.readFileSync(path.join(__dirname, file), 'utf8');
const source = read('zero-knowledge-proofs-model.js');
const lab = read('../zero-knowledge-proofs-lab.html');
const text = read('zero-knowledge-proofs.txt');
assert.equal(lab.split('<script id="model">')[1].split('</script>')[0].trim(), source.trim());
assert.doesNotMatch(lab, /https?:|\bsrc\s*=|fetch\(|WebSocket|XMLHttpRequest/i);
assert.ok(lab.includes("connect-src 'none'"));
const m = vm.runInNewContext(source + '\nmodel');
const {edges, palettes} = m;
for (const edge of edges.slice(0,4)) {
  const observations = new Set();
  for (const palette of palettes) {
    const open = m.prepare(false, 'AC', palette);
    const result = open(edge);
    assert.ok(!result.match);
    observations.add(result.colors.join(''));
    assert.equal(open('AB'),null);
  }
  assert.equal(observations.size,6);
}
for (const duplicate of edges) {
  for (const palette of palettes) {
    const conflicts = edges.filter(edge => m.prepare(true,duplicate,palette)(edge).match);
    assert.equal(conflicts.join(),duplicate);
  }
}
assert.equal((m.unseen(10)*100).toFixed(2),'16.15');
assert.equal((m.unseen(20)*100).toFixed(2),'2.61');
assert.ok(m.unseen(25)>.01 && m.unseen(26)<.01);
assert.ok(m.unseen(37)>.001 && m.unseen(38)<.001);
const pairs = [3,5,7,9].flatMap((a,i,v) => v.slice(i+1).map(b => a+b));
assert.equal(pairs.filter(x=>x===8).length,1);
assert.equal(pairs.filter(x=>x===12).length,2);
assert.equal(4*9%17,2);
assert.equal(24*9%17,12);
assert.equal(9*8%17,4);
const mod = n => ((n%17)+17)%17;
const F = t => mod((t-1)*(t-2)*9);
const V = t => mod(t*(t-1)*(t-2)*(t-3));
assert.deepEqual([0,1,2,3,4,5].map(F),[1,0,0,1,3,6]);
for(let t=0;t<17;t++) assert.equal(mod(F(t)*(F(t)-1)),mod(13*V(t)));
assert.equal(new Set(Array.from({length:17},(_,r)=>mod(F(4)+r*V(4)))).size,17);
assert.equal(7+5,9+2+1);
const rows = [];
function submit(person,scope,choice,list='W7') {
  const msg = m.issue(person,scope,choice,list,rows.length);
  assert.ok(!Object.values(msg).includes(person));
  const result = m.decide(rows,msg);
  rows.push(result);
  return result;
}
const a = submit('Ada','Winter','Samstag');
const b = submit('Ada','Winter','Samstag');
assert.ok(a.valid && b.valid && a.counted && !b.counted);
assert.equal(a.proof,'P-73');
assert.equal(b.proof,'P-91');
assert.equal(a.mark,'K4F');
assert.equal(b.mark,a.mark);
assert.equal(submit('Ada','Winter','Sonntag').reason,'used');
assert.equal(submit('Ada','Sommer','Sonntag').mark,'R8T');
assert.equal(submit('Ben','Winter','Sonntag','W6').reason,'old');
assert.equal(submit('Ben','Winter','Sonntag').mark,'Q2M');
assert.equal(rows.filter(row=>row.counted).length,3);
const db = new DatabaseSync(':memory:');
db.exec('CREATE TABLE ballots (scope TEXT NOT NULL, nullifier TEXT NOT NULL, choice TEXT NOT NULL, UNIQUE (scope, nullifier))');
const sql = text.match(/INSERT INTO ballots[^;]+;/)[0];
const insert = db.prepare(sql);
for(const row of rows.filter(row=>row.list==='W7')){
  const result = insert.all({'$1':row.scope,'$2':row.mark,'$3':row.choice});
  assert.equal(result.length,Number(row.counted));
  if (row.counted) assert.equal(result[0].choice,row.choice);
}
assert.equal(db.prepare('SELECT count(*) AS n FROM ballots').get().n,3);
db.close();
console.log('PASS · offline source, envelopes, probabilities, arithmetic, votes and SQLite example');
