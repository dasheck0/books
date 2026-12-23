import {DatabaseSync} from 'node:sqlite'
import {readFileSync, mkdirSync} from 'node:fs'
import {join, dirname} from 'node:path'
import {createHash} from 'node:crypto'
import {fileURLToPath} from 'node:url'

const root = dirname(fileURLToPath(import.meta.url))
const data = process.env.KG_DATA || join(root, '.data')
const catalog: Record<string,string[]> = {nord:['n17','n18','n19'],park:['p4'],atelier:['a3']}
export type Source = {
  project:string, revision:string, sequence:number, contract:string, producer:string,
  profile:'event'|'local', registryComplete:boolean, readers:{id:string,test:string}[],
  decision:{id:string,text:string}
}
type Rule = {id:string,version:number,profile:string,status:string,text:string}
type Edge = {src:string,rel:string,dst:string,ref:string}
export function checkScope(project:string,revision:string) {
  if (!Object.hasOwn(catalog,project) || !catalog[project].includes(revision)) throw Error('scope')
}
function inputs(project:string,revision:string) {
  checkScope(project,revision)
  const file = project+'/'+revision+'.json'
  const source = readFileSync(join(root,'fixtures',file),'utf8')
  const rules = readFileSync(join(root,'fixtures/rules.json'),'utf8')
  const fingerprint = createHash('sha256').update(JSON.stringify(['extractor-1',source,rules])).digest('hex')
  return {file,fingerprint,doc:JSON.parse(source) as Source, rules:JSON.parse(rules) as Rule[]}
}
function valid(value:unknown): asserts value is string {
  if(typeof value !== 'string'||!/^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,47}$/.test(value)) throw Error('identifier')
}
function prose(value:unknown) {
  if(typeof value!=='string'||!value.trim()||value.length>360) throw Error('text')
}
export function extract(project:string,revision:string) {
  const {file,fingerprint,doc:d,rules} = inputs(project,revision)
  if (d.project!==project || d.revision!==revision || !Number.isSafeInteger(d.sequence) ||
      d.sequence<1 || !['event','local'].includes(d.profile) || typeof d.registryComplete!=='boolean' ||
      !Array.isArray(d.readers) || d.readers.length>100) throw Error('manifest')
  const nodes:{id:string,kind:string,body:string}[] = []
  const edges:Edge[] = []
  function node(id:string,kind:string,body='') {
    valid(id)
    if(nodes.some(n=>n.id===id)) throw Error('duplicate node')
    nodes.push({id,kind,body})
  }
  function edge(src:string,rel:string,dst:string,ptr:string) { edges.push({src,rel,dst,ref:file+'#/'+ptr}) }
  node(d.contract,'contract')
  node(d.producer,'writer')
  edge(d.producer,'PRODUCES',d.contract,'producer')
  for(const [i,r] of d.readers.entries()) {
    node(r.id,'reader')
    node(r.test,'test')
    edge(r.id,'READS',d.contract,'readers/'+i)
    edge(r.id,'CHECKED_BY',r.test,'readers/'+i+'/test')
  }
  prose(d.decision.text)
  node(d.decision.id,'decision',d.decision.text)
  edge(d.decision.id,'EXPLAINS',d.contract,'decision')
  const matches = rules.filter(r=>r.status==='approved' && r.profile===d.profile)
  if(matches.length!==1) throw Error('ambiguous policy')
  const rule=matches[0]
  valid(rule.id)
  prose(rule.text)
  if(!Number.isSafeInteger(rule.version)||rule.version<1) throw Error('version')
  const key=rule.id+'.v'+rule.version
  node(key,'rule',rule.text)
  edges.push({src:key,rel:'APPLIES_TO',dst:d.contract,ref:'rules.json#/'+rules.indexOf(rule)+' + '+file+'#/profile'})
  return {nodes,edges,fingerprint,sequence:d.sequence,complete:d.registryComplete,profile:d.profile}
}
const database=(p:string)=>join(data,p+'.sqlite')
export function build(project:string,revision:string) {
  const g=extract(project,revision)
  mkdirSync(data,{recursive:true})
  const db=new DatabaseSync(database(project))
  try {
    db.exec(`PRAGMA foreign_keys=ON;
      PRAGMA busy_timeout=2000;
      BEGIN IMMEDIATE;
      CREATE TABLE IF NOT EXISTS head(project TEXT PRIMARY KEY, rev TEXT, seq INTEGER,
        digest TEXT, complete INTEGER, profile TEXT);
      CREATE TABLE IF NOT EXISTS node(id TEXT PRIMARY KEY, kind TEXT, body TEXT);
      CREATE TABLE IF NOT EXISTS edge(src TEXT REFERENCES node(id),rel TEXT,
        dst TEXT REFERENCES node(id), ref TEXT, PRIMARY KEY(src,rel,dst));
      CREATE INDEX IF NOT EXISTS incoming ON edge(dst,rel,src)`)
    const old=db.prepare('SELECT * FROM head').get()
    if(old && (old.project!==project || Number(old.seq)>g.sequence ||
      (Number(old.seq)===g.sequence && old.rev!==revision))) throw Error('out of order')
    const unchanged=old?.digest===g.fingerprint
    if(!unchanged) {
      db.exec('DELETE FROM edge; DELETE FROM node; DELETE FROM head;')
      const n=db.prepare('INSERT INTO node VALUES(?,?,?)')
      const e=db.prepare('INSERT INTO edge VALUES(?,?,?,?)')
      for(const row of g.nodes) n.run(row.id,row.kind,row.body)
      for(const row of g.edges) e.run(row.src,row.rel,row.dst,row.ref)
      db.prepare('INSERT INTO head VALUES(?,?,?,?,?,?)').run(project,revision,g.sequence,g.fingerprint,+g.complete,g.profile)
    }
    db.exec('COMMIT')
    return {project,revision,status:unchanged?'unchanged':'published',nodes:g.nodes.length,edges:g.edges.length}
  } catch(e) {if(db.isTransaction)db.exec('ROLLBACK');throw e}
  finally {db.close()}
}
export const impactSQL=`SELECT e.src AS reader, t.dst AS test,
       e.ref AS origin, t.ref AS testOrigin
FROM edge e
LEFT JOIN edge t
  ON t.src=e.src AND t.rel='CHECKED_BY'
WHERE e.rel='READS' AND e.dst=?
ORDER BY e.src, t.dst`
export function impact(project:string,revision:string,contract:string) {
  checkScope(project,revision)
  valid(contract)
  const db=new DatabaseSync(database(project),{readOnly:true})
  try {
    db.exec('BEGIN')
    const h=db.prepare('SELECT * FROM head').get()
    if (!h || h.project!==project || h.rev!==revision || inputs(project,revision).fingerprint!==h.digest)
      return {project,revision,state:'stale'}
    if(!db.prepare("SELECT id FROM node WHERE kind='contract' AND id=?").get(contract))
      return {project,revision,state:'unknown'}
    const readers=db.prepare(impactSQL).all(contract)
    const context=db.prepare(`SELECT n.id,n.kind,n.body,e.ref FROM edge e
      JOIN node n ON n.id=e.src WHERE e.dst=? AND e.rel IN ('PRODUCES','APPLIES_TO','EXPLAINS')
      ORDER BY n.kind`).all(contract)
    return {project,revision,contract,state:h.complete?'listed':'partial',profile:h.profile,
      digest:h.digest,readerCount:readers.length,readers:readers.slice(0,12),truncated:readers.length>12,context}
  } finally {db.close()}
}
