// Opt-in integration test: real Tavily network call, simulated Edge outage.
import {search} from '../worker.js';
import {writeFileSync} from 'node:fs';
const store=new Map();let edgeIntercepted=false;
const result=await search('Helsinki Finland official capital',{TAVILY_API_KEY:process.env.TAVILY_API_KEY,USAGE:{get:async k=>store.get(k),put:async(k,v)=>store.set(k,v)}},async (url,options)=>{if(url.startsWith('https://edgesearch-test-')){edgeIntercepted=true;throw Error('Simulated Edge outage');}return fetch(url,options)});
if(result.attempts[1]?.status!=='ok')throw Error('Real Tavily fallback failed');
const evidence={edge_outage_simulated:edgeIntercepted,tavily_request_real:true,code_path:'worker.js search()',result};
writeFileSync('reports/real-tavily-fallback.json',JSON.stringify(evidence,null,2));
console.log('REAL_TAVILY_FALLBACK_PASS sources='+result.sources.length);
