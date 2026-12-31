import {test} from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync,rmSync,chmodSync,existsSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {spawnSync} from 'node:child_process';
import {Store} from './store.ts';

test('scopes, multiple keys, restart, stale updates and deletion',()=>{
 const dir=mkdtempSync(join(tmpdir(),'shield-test-'));chmodSync(dir,0o700);
 try{
 let s=new Store(join(dir,'db'));const a=s.put('project-a','writing','tone','plain',null);
 s.put('project-b','writing','tone','formal',null);s.put('project-a','writing','length','short',null);
 assert.throws(()=>s.put('project-a','writing','tone','wrong',null));
 const b=s.put('project-a','writing','tone','friendly',a.revision);
 assert.throws(()=>s.delete('project-a','writing','tone',a.revision));s.close();
 s=new Store(join(dir,'db'));assert.equal(s.list('project-a','writing').length,2);
 assert.equal(s.list('project-b','writing')[0].value,'formal');assert.equal(s.list('project-c','writing').length,0);
 s.delete('project-a','writing','tone',b.revision);assert.equal(s.list('project-a','writing').length,1);s.close();
 }finally{rmSync(dir,{recursive:true,force:true});}
});
test('public recall never opens store; noninteractive writes fail',()=>{
 const dir=mkdtempSync(join(tmpdir(),'shield-cli-'));chmodSync(dir,0o700);
 const env={...process.env,SHIELD_HOME:join(dir,'private')};
 try{
 const run=(args:string[])=>spawnSync(process.execPath,['harness/cli.ts',...args],{env,encoding:'utf8'});
 assert.equal(run(['recall','--namespace','personal','--topic','recipes']).status,1);
 assert.equal(run(['suggest','--destination','public','--text','synthetic']).status,1);
 const r=run(['recall','--destination','public']);assert.equal(r.status,0);assert.equal(existsSync(env.SHIELD_HOME),false);
 const w=run(['remember','--namespace','personal','--topic','recipes','--key','units','--value','metric']);assert.equal(w.status,1);
 const l=run(['list','--namespace','personal','--topic','recipes']);assert.deepEqual(JSON.parse(l.stdout),{preferences:[]});
 }finally{rmSync(dir,{recursive:true,force:true});}
});
