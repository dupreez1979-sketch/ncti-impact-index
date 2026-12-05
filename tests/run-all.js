// Runs every suite. Explore suites run with the flag on as well, because Explore ships switched off.
const {spawnSync}=require('child_process');const fs=require('fs');const path=require('path');
const dir=__dirname;
const suites=fs.readdirSync(dir).filter(f=>f.endsWith('.test.js')).sort();
let bad=0;
for(const s of suites){
  const runs=[{env:{}}];if(s==='explore.test.js'||s==='regress.test.js')runs[0]=({env:{EXPLORE_ON:'1'}});
  for(const r of runs){
    const p=spawnSync('node',[path.join(dir,s)],{env:Object.assign({},process.env,r.env),encoding:'utf8'});
    const m=(p.stdout||'').match(/(\d+) passed, (\d+) failed/);
    const line=m?m[0]:'(no summary) '+(p.stderr||'').split('\n')[0];
    console.log((p.status===0?'PASS ':'FAIL ')+s.padEnd(22)+line);
    if(p.status!==0){bad++;console.log((p.stdout||'').split('FAILURES:')[1]||p.stderr);}
  }
}
process.exit(bad?1:0);
