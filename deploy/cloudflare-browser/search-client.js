// Incremental search telemetry. Provider names come from the gateway, not a timer.
export async function readSearch(response,onEvent=()=>{}){
 if(!response.ok){let message='خطای درگاه جست‌وجو';try{message=(await response.json()).error||message;}catch{}throw Error(message);}
 if(!(response.headers.get('content-type')||'').includes('application/x-ndjson'))return response.json();
 const reader=response.body.getReader(),decoder=new TextDecoder();let pending='',result=null;
 const line=text=>{if(!text.trim())return;const event=JSON.parse(text);if(event.type==='search')onEvent(event);else if(event.type==='result')result=event;else if(event.type==='error')throw Error(event.error||'جست‌وجو ناموفق بود');};
 while(true){const {value,done}=await reader.read();if(done)break;pending+=decoder.decode(value,{stream:true});let pos;while((pos=pending.indexOf('\n'))>=0){line(pending.slice(0,pos));pending=pending.slice(pos+1);}}
 pending+=decoder.decode();if(pending.trim())line(pending);if(!result)throw Error('نتیجهٔ نهایی جست‌وجو دریافت نشد.');return result;
}
