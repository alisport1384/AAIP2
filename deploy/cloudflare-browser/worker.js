// Search gateway only: model inference never runs inside this Worker.
// No API keys, prompts or search results are logged by application code.
const EDGE = 'https://edgesearch-test-23568913.qwen-rag.workers.dev';
const localRate = new Map();
export function normalize(rows, provider) {
  return (Array.isArray(rows) ? rows : []).slice(0, 5).flatMap(row => {
    let url; try { url = new URL(row.url); } catch { return []; }
    if (!['https:', 'http:'].includes(url.protocol)) return [];
    const snippet = String(row.content || row.snippet || (row.snippets || []).join(' ')).slice(0, 650);
    if (!snippet.trim()) return [];
    return [{title: String(row.title || 'Source').slice(0, 180), url: url.href, snippet, provider}];
  }).map((row, i) => ({...row, id: i + 1}));
}
export async function search(query, env, fetcher=fetch, onEvent=async()=>{}) {
  let sources=[], attempts=[];
  const emit=(provider,status,count)=>onEvent({type:'search',provider,status,...(count==null?{}:{count})});
  await emit('EdgeSearch','running');
  try {
    const r=await fetcher(EDGE+'/api/v1/search?q='+encodeURIComponent(query),{signal:AbortSignal.timeout(22000)});
    if(!r.ok) throw Error('edge_unavailable');
    sources=normalize((await r.json()).results,'EdgeSearch');
    attempts.push({provider:'EdgeSearch',status:sources.length?'ok':'empty'});
  } catch {attempts.push({provider:'EdgeSearch',status:'unavailable'});}
  await emit('EdgeSearch',attempts.at(-1).status,sources.length);
  if(!sources.length){
    if(!env.TAVILY_API_KEY) attempts.push({provider:'Tavily',status:'not_configured'});
    else if(!env.USAGE) attempts.push({provider:'Tavily',status:'quota_storage_missing'});
    else {
      // KV daily protection is best-effort (eventual consistency), not an atomic
      // spending guarantee. Bound paid usage at the provider account as well.
      const day=new Date().toISOString().slice(0,10), key='tavily:'+day;
      const used=Number(await env.USAGE.get(key)||0);
      if(used>=30) attempts.push({provider:'Tavily',status:'daily_limit'});
      else {
        await env.USAGE.put(key,String(used+1),{expirationTtl:172800});
        await emit('Tavily','running');
        try {
          const r=await fetcher('https://api.tavily.com/search',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({api_key:env.TAVILY_API_KEY,query,max_results:4,search_depth:'basic',include_answer:false}),signal:AbortSignal.timeout(22000)});
          if(!r.ok)throw Error('tavily_unavailable');
          sources=normalize((await r.json()).results,'Tavily');
          attempts.push({provider:'Tavily',status:sources.length?'ok':'empty'});
        } catch {attempts.push({provider:'Tavily',status:'unavailable'});}
      }
    }
  }
  if(attempts.some(x=>x.provider==='Tavily'))await emit('Tavily',attempts.at(-1).status,sources.length);
  return {query,sources,attempts};
}
function json(data,status=200){return Response.json(data,{status,headers:{'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});}
export default {
 async fetch(request,env,ctx){
  const url=new URL(request.url);
  if(url.pathname==='/api/health')return json({ready:true,inference:'browser-only',core:'AAIP2-Qwen3-Q4_K_M',critic:'r4 browser adapter',search_order:['EdgeSearch','Tavily'],tavily_configured:!!env.TAVILY_API_KEY,quota_storage:!!env.USAGE});
  if(url.pathname!=='/api/search')return json({error:'Not found'},404);
  if(request.method!=='POST')return json({error:'POST required'},405);
  const origin=request.headers.get('Origin');
  if(origin && origin!==url.origin)return json({error:'Origin not permitted'},403);
  if(!request.headers.get('Content-Type')?.startsWith('application/json'))return json({error:'JSON required'},415);
  if(Number(request.headers.get('Content-Length')||0)>6000)return json({error:'Request too large'},413);
  // Additional per-isolate limit. Not relied on as an account-wide quota.
  const ip=request.headers.get('CF-Connecting-IP')||'unknown';const now=Date.now();
  const prev=localRate.get(ip)||{n:0,time:now};if(now-prev.time>60000){prev.n=0;prev.time=now;}
  if(++prev.n>10)return json({error:'لطفاً یک دقیقه صبر کن؛ تعداد درخواست زیاد است.'},429);
  if(localRate.size>1000)localRate.clear();localRate.set(ip,prev);
  try {
   const raw=await request.text();if(raw.length>4000)return json({error:'Request too large'},413);
   const body=JSON.parse(raw);if(typeof body.query!=='string'||!body.query.trim()||body.query.length>1500)return json({error:'پرسش باید بین ۱ تا ۱۵۰۰ نویسه باشد.'},400);
   const query=body.query.trim().slice(0,300);
   if(body.stream===true){
    const {readable,writable}=new TransformStream();const writer=writable.getWriter();const encoder=new TextEncoder();
    const send=event=>writer.write(encoder.encode(JSON.stringify(event)+'\n'));
    const job=(async()=>{try{const result=await search(query,env,fetch,send);await send({type:'result',...result});}
      catch{try{await send({type:'error',error:'جست‌وجو قطع شد؛ دوباره تلاش کن.'});}catch{}}
      finally{try{await writer.close();}catch{}}})();
    ctx?.waitUntil(job);
    return new Response(readable,{headers:{'Content-Type':'application/x-ndjson; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
   }
   return json(await search(query,env));
  } catch{return json({error:'جست‌وجو در دسترس نیست؛ دوباره تلاش کن.'},503);}
 }
};
