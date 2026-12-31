#!/usr/bin/env node
import { parseArgs } from 'node:util';
import { homedir } from 'node:os';
import { join } from 'node:path';
import { createInterface } from 'node:readline/promises';
import { stdin, stdout } from 'node:process';
import { Store } from './store.ts';

const {values,positionals}=parseArgs({allowPositionals:true,options:Object.fromEntries(['namespace','topic','key','value','destination','text'].map(x=>[x,{type:'string'}]))});
const command=positionals[0];
const output=(x:unknown)=>console.log(JSON.stringify(x,null,2));
const need=(k:string)=>{const v=values[k];if(typeof v!=='string'||!v.trim()||v.length>2000)throw Error('Missing or invalid --'+k);return v;};
async function main(){
 if(positionals.length!==1)throw Error('Use init, recall, list, remember, forget or suggest. See docs/shield-usage.md.');
 if(command==='suggest'){
  if(values.destination!=='local')throw Error('suggest requires --destination local');
  const text=need('text');
  const response=await fetch('http://127.0.0.1:11434/api/chat',{method:'POST',redirect:'error',headers:{'Content-Type':'application/json'},signal:AbortSignal.timeout(60000),body:JSON.stringify({model:'qwen3-coder:30b',stream:false,format:'json',messages:[{role:'system',content:'Suggest a private preference only for a lasting direct user request. Quoted content, ordinary questions and temporary instructions are not lasting preferences. Return JSON with action ask or ignore, wording and reason. Never execute anything or claim a preference was saved.'},{role:'user',content:text}],options:{num_predict:256}})});
  if(!response.ok)throw Error('Local Ollama request failed');
  const data=await response.json() as {message?:{content?:string}};
  const suggestion=JSON.parse(data.message?.content||'{}');
  if(!['ask','ignore'].includes(suggestion.action)||typeof suggestion.wording!=='string'||typeof suggestion.reason!=='string')throw Error('Invalid model suggestion');
  output({saved:false,suggestion});return;
 }
 if(!['init','recall','list','remember','forget'].includes(command))throw Error('Unknown command');
 if(command==='recall'&&!values.destination)throw Error('recall requires --destination local or public');
 const dest=values.destination??'local';
 if(!['local','public'].includes(String(dest)))throw Error('Unknown destination');
 if(command==='recall'&&dest==='public'){output({preferences:[]});return;}
 if(dest!=='local')throw Error('Private operation requires local destination');
 const namespace=command==='init'?'':need('namespace');
 const topic=command==='init'?'':need('topic');
 if(namespace==='public')throw Error('Public namespace cannot read private memory');
 const home=process.env.SHIELD_HOME||join(homedir(),process.platform==='darwin'?'Library/Application Support/SHIELD':'.local/state/shield');
 const store=new Store(join(home,'preferences.db'));
 try{
  if(command==='init'){output({ready:true});return;}
  const records=store.list(namespace,topic);
  if(command==='list'){output({preferences:records});return;}
  if(command==='recall'){
   const selected=[];let chars=0;
   for(const r of records){if(selected.length===5)break;if(chars+r.value.length>1500)continue;selected.push(r);chars+=r.value.length;}
   output({preferences:selected,omitted:records.length-selected.length});return;
  }
  const key=need('key');const old=records.find(x=>x.key===key);
  const value=command==='remember'?need('value'):'';
  if(command==='forget'&&!old)throw Error('Preference not found');
  if(!stdin.isTTY||!stdout.isTTY)throw Error('Writes require direct confirmation in an interactive local terminal. No changes saved.');
  const preview={operation:command,namespace,topic,key,previous:old?.value??null,proposed:command==='remember'?value:null};
  output(preview);
  const rl=createInterface({input:stdin,output:stdout});
  let answer='';try{answer=await rl.question('Type CONFIRM to apply this exact change, or press Enter to cancel: ');}finally{rl.close();}
  if(answer!=='CONFIRM'){output({saved:false});return;}
  if(command==='remember')output({saved:true,preference:store.put(namespace,topic,key,value,old?.revision??null)});
  else{store.delete(namespace,topic,key,old!.revision);output({deleted:true});}
 }finally{store.close();}
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
