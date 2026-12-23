from pathlib import Path
import json, time, os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).parent
out=ROOT/'reports';out.mkdir(exist_ok=True)
events=[];requests=[]
with sync_playwright() as p:
 browser=p.chromium.launch_persistent_context(str(Path.home()/'.cache/aaip2-chromium-profile'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'],viewport={'width':1440,'height':1000})
 page=browser.new_page()
 page.on('pageerror',lambda e: events.append(str(e)))
 page.on('console',lambda m: print('BROWSER',m.type,m.text[:600],flush=True) if (m.type=='error' or m.text.startswith('LOAD_STAGE')) else None)
 page.on('response',lambda r: requests.append({'url':r.url.split('?')[0], 'status':r.status}) if '/api/' in r.url else None)
 page.goto('https://aaip2-research.mkm-agent.workers.dev',wait_until='networkidle',timeout=60000)
 print('INITIAL',page.title(),page.locator('#health').inner_text(),flush=True)
 page.screenshot(path=str(out/'cloudflare-desktop.png'),full_page=True)
 page.locator('#open-model').click()
 page.locator('#model-source').select_option('network')
 print('CACHE_DEFAULT',page.locator('#persist-cache').is_checked(),flush=True)
 page.locator('#persist-cache').check()
 page.evaluate("""() => {let prev='';setInterval(()=>{const text=document.querySelector('#load-status').textContent;if(text!==prev){console.log('LOAD_STAGE '+text+' '+JSON.stringify(window.aaip2Diagnostics));prev=text;}},3000)}""")
 page.locator('#load').click()
 page.wait_for_function("window.aaip2Diagnostics?.ready || document.querySelector('#load-error').textContent.length>0",timeout=240000)
 print('LOAD',page.locator('#load-status').inner_text(),page.locator('#load-error').inner_text(),flush=True)
 state=page.evaluate('window.aaip2Diagnostics');print('STATE',json.dumps(state),flush=True)
 if state.get('ready'):
  page.locator('#message').fill(os.getenv('TEST_QUERY','What is the capital of Finland? Answer in one sentence with a citation.'))
  page.locator('#send').click()
  page.wait_for_function("document.querySelector('#send').disabled === false",timeout=240000)
  print('CHAT',page.locator('.message.assistant').last.inner_text(),flush=True)
  state=page.evaluate('window.aaip2Diagnostics')
 page.screenshot(path=str(out/'cloudflare-chat.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844})
 page.screenshot(path=str(out/'cloudflare-mobile.png'),full_page=True)
 result={'state':state,'page_errors':events,'api_requests':requests,'mobile_horizontal_overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth'),'load_error':page.locator('#load-error').inner_text()}
 (out/'browser-live.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print('FINAL',json.dumps(result,ensure_ascii=False)[:6000],flush=True)
 browser.close()
 assert result['state'].get('ready') and result['state'].get('coreRuns',0)>=1 and result['state'].get('criticRuns',0)>=1, 'Real core/critic execution not verified'
 assert not events, 'Browser page error'
 assert not result['mobile_horizontal_overflow'], 'Mobile overflow'
