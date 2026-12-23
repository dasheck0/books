import {extract} from './graph.ts'
import {readFileSync,writeFileSync} from 'node:fs'
const root=new URL('./',import.meta.url)
const read=(path:string)=>readFileSync(new URL(path,root),'utf8')
const graphs=[['nord','n17'],['nord','n18'],['nord','n19'],['park','p4'],['atelier','a3']]
 .map(([project,revision])=>({project,revision,...extract(project,revision)}))
const html=read('explorer.template.html')
 .replace('__LICENSE__',()=>read('LICENSE').replaceAll('&','&amp;').replaceAll('<','&lt;'))
 .replace('__GRAPHS__',()=>JSON.stringify(graphs).replaceAll('<','\\u003c'))
writeFileSync(new URL('../knowledge-graphs-lab.html',root),html)
