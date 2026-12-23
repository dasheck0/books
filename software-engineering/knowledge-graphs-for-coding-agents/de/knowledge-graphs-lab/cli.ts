import {build,impact} from './graph.ts'
const [cmd,project,rev,contract] = process.argv.slice(2)
try {
  if(cmd==='demo'){
    for(const [p,r,c] of [['nord','n18','ready.v1'],['park','p4','entry.v2'],['atelier','a3','quote']]){
      console.log(build(p,r))
      console.log(JSON.stringify(impact(p,r,c),null,2))
    }
  } else if(cmd==='build') console.log(build(project,rev))
  else if(cmd==='impact') console.log(JSON.stringify(impact(project,rev,contract),null,2))
  else throw Error('Use demo | build PROJECT REVISION | impact PROJECT REVISION CONTRACT')
} catch(err) {console.error(err instanceof Error?err.message:'Error');process.exitCode=1}
