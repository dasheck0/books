import {test} from 'node:test'
import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {mkdtempSync, rmSync, cpSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {DatabaseSync} from 'node:sqlite'
const tmp=mkdtempSync(join(tmpdir(),'memory-test-'))
process.env.KG_DATA=join(tmp,'data')
const {build,impact,extract}=await import('./graph.ts')
const view=()=>impact('nord','n18','ready.v1')
const run=(msgs:unknown[])=>{
  const c=spawnSync(process.execPath,['server.ts','nord','n18'],{
    input:msgs.map(x=>JSON.stringify(x)).join('\n')+'\n',encoding:'utf8'})
  assert.equal(c.status,0,c.stderr)
  return c.stdout.trim().split('\n').map(l=>JSON.parse(l))
}
const rpc=(method:string,id?:number,params:object={})=>({jsonrpc:'2.0',method,id,params})
const init=[rpc('initialize',1,{protocolVersion:'2025-11-25',capabilities:{},clientInfo:{name:'demo',version:'1'}}),rpc('notifications/initialized')]
const call=(args:object)=>rpc('tools/call',3,{name:'impact',arguments:args})
try {
await test('partial registry, then complete declaration',()=>{
  build('nord','n17')
  assert.equal(impact('nord','n17','ready.v1').state,'partial')
  assert.equal(view().state,'stale')
  assert.equal(build('nord','n18').edges,7)
  assert.equal(build('nord','n18').status,'unchanged')
  assert.deepEqual(view().readers?.map(x=>[x.reader,x.test]),[['printer','slip.test'],['screen','display.test']])
  assert.equal(view().state,'listed')
  assert.equal(impact('nord','n18','unknown').state,'unknown')
  assert.throws(()=>build('nord','n17'),/out of order/)
})
await test('one approved rule per matching profile, two local decisions with same ID',()=>{
  build('park','p4');build('atelier','a3')
  const park=JSON.stringify(impact('park','p4','entry.v2'))
  assert.match(park,/R7.v2/);assert.match(park,/ADR-8/);assert.match(park,/Zeitfenster/)
  assert.doesNotMatch(park,/printer|Abholcode|R9|R7.v1/)
  assert.match(JSON.stringify(view()),/R7.v2/)
  assert.match(JSON.stringify(impact('atelier','a3','quote')),/R2.v1/)
  assert.throws(()=>extract('../','p4'))
  assert.throws(()=>impact('nord','p4','entry.v2'))
})
await test('code semantics, independently of the graph',()=>{
  const wire=(value:unknown)=>JSON.parse(JSON.stringify({code:value})).code
  const screen=(value:unknown)=>String(value).padStart(4,'0')
  const slip=(value:unknown)=>String(value)
  assert.equal(screen(wire(Number('0427'))),'0427')
  assert.equal(slip(wire(Number('0427'))),'427')
  assert.equal(slip(wire('0427')),'0427')
  assert.equal(slip(wire(Number('7241'))),'7241')
})
await test('stdio negotiation, tools/list, tools/call, scope binding and error cases',()=>{
  const a=run([...init,rpc('tools/list',2),call({contract:'ready.v1'}),call({contract:'ready.v1',project:'park'}),call({contract:'entry.v2'}),rpc('other',6)])
  assert.equal(a.length,6);assert.equal(a[0].result.protocolVersion,'2025-11-25')
  assert.equal(a[1].result.tools.length,1);assert.equal(a[1].result.tools[0].name,'impact')
  assert.equal(a[2].result.content[0].text,JSON.stringify(view()))
  assert.equal(a[3].error.code,-32602);assert.equal(JSON.parse(a[4].result.content[0].text).state,'unknown')
  assert.equal(a[5].error.code,-32601)
})
await test('a failed transaction leaves the previous graph intact',()=>{
  const path=join(tmp,'data','nord.sqlite')
  const sql=new DatabaseSync(path)
  sql.exec("CREATE TRIGGER reject_update BEFORE INSERT ON node BEGIN SELECT RAISE(ABORT,'demo'); END")
  assert.throws(()=>build('nord','n19'),/demo/)
  sql.exec('DROP TRIGGER reject_update');sql.close()
  assert.equal(view().state,'listed')
})
await test('replacement removes edges, pinned reader cannot silently change snapshots',()=>{
  build('nord','n19')
  assert.equal(view().state,'stale')
  const updated=JSON.stringify(impact('nord','n19','ready.v1'))
  assert.doesNotMatch(updated,/printer|slip.test/);assert.match(updated,/mailer/)
  assert.equal(run([...init,call({contract:'ready.v1'})])[1].result.isError,true)
})
await test('a policy edit invalidates cached snapshots, ambiguous release is rejected',()=>{
  const dest=join(tmp,'copy');mkdirSync(dest)
  for(const name of ['fixtures','graph.ts','cli.ts','package.json'])cpSync(name,join(dest,name),{recursive:true})
  const cli=(...args:string[])=>spawnSync(process.execPath,['cli.ts',...args],{cwd:dest,encoding:'utf8',env:{...process.env,KG_DATA:join(tmp,'isolated')}})
  assert.equal(cli('build','nord','n18').status,0)
  const file=join(dest,'fixtures/rules.json'),r=JSON.parse(readFileSync(file,'utf8'))
  assert.equal(cli('build','atelier','a3').status,0)
  const original=readFileSync(file,'utf8')
  r[1].text+=' Edited.'
  writeFileSync(file,JSON.stringify(r))
  assert.match(cli('impact','nord','n18','ready.v1').stdout,/stale/)
  assert.match(cli('impact','atelier','a3','quote').stdout,/stale/)
  writeFileSync(file,original)
  assert.match(cli('impact','nord','n18','ready.v1').stdout,/listed/)
  r[1].text=JSON.parse(original)[1].text
  r[3].status='approved';writeFileSync(file,JSON.stringify(r))
  assert.match(cli('impact','nord','n18','ready.v1').stdout,/stale/)
  assert.match(cli('build','nord','n18').stderr,/ambiguous policy/)
})
} finally {rmSync(tmp,{recursive:true,force:true})}
