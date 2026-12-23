"""Real device-file test. All remote model/weight requests are blocked."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).parent;OUT=ROOT/'reports';OUT.mkdir(exist_ok=True)
blocked=[];errors=[];posts=[]
with sync_playwright() as p:
 browser=p.chromium.launch_persistent_context(str(Path.home()/'.cache/aaip2-local-files-test'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'],viewport={'width':1440,'height':1000})
 page=browser.new_page()
 def intercept(route):
  url=route.request.url
  if any(host in url for host in ['huggingface.co','hf.co','xethub.hf.co']) or '.gguf' in url:
   blocked.append(url);route.abort()
  else:route.continue_()
 page.route('**/*',intercept)
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:posts.append({'url':r.url,'content_type':r.headers.get('content-type'),'bytes':len(r.post_data_buffer or b'')}) if r.method=='POST' else None)
 page.on('console',lambda m:print('CONSOLE',m.type,m.text[:200],flush=True) if m.type=='error' else None)
 page.goto('https://aaip2-research.mkm-agent.workers.dev',wait_until='networkidle')
 page.locator('#open-model').click()
 assert page.locator('#model-source').input_value()=='local'
 page.locator('#load').click();page.wait_for_function("document.querySelector('#load-error').textContent.length>0")
 print('MISSING_FILES_HANDLED',page.locator('#load-error').inner_text(),flush=True)
 assert not blocked
 page.locator('#local-core').set_input_files('/home/user/AAIP2-final/AAIP2-Qwen3-Core-Q4_K_M.gguf')
 page.locator('#local-critic').set_input_files('/home/user/AAIP2-final/AAIP2-Critic-r4.gguf')
 page.locator('#load').click();page.wait_for_function("window.aaip2Diagnostics.ready || document.querySelector('#load-error').textContent.length>0",timeout=180000)
 assert page.evaluate('window.aaip2Diagnostics.ready'),page.locator('#load-error').inner_text()
 print('LOCAL_MODEL_LOADED',page.evaluate('window.aaip2Diagnostics'),flush=True)
 page.locator('#message').fill('What is the capital of Finland? Give a short cited answer.')
 page.locator('#send').click();page.wait_for_function("document.querySelector('#send').disabled === false",timeout=240000)
 state=page.evaluate('window.aaip2Diagnostics')
 assert not page.locator('#model-dialog').evaluate('(e)=>e.open')
 assert state['searchEvents'] and any(e['status']=='ok' for e in state['searchEvents'])
 assert 'آماده' in page.locator('#core-status').inner_text()
 page.screenshot(path=str(OUT/'clarity-desktop.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(OUT/'clarity-mobile.png'),full_page=True)
 result={'state':state,'remote_model_requests_blocked':blocked,'post_requests':posts,'page_errors':errors,'mobile_horizontal_overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth'),'weight_uploads':False,'validation_note':'Core size/GGUF header checked; critic size/header and full SHA256 checked; no full core SHA computed in browser.'}
 (OUT/'clarity-browser.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print('RESULT',json.dumps(result,ensure_ascii=False)[:5000],flush=True)
 assert state['storageMode']=='local-files-no-network' and state['coreRuns']>=1 and state['criticRuns']>=1
 assert not blocked and not errors and not result['mobile_horizontal_overflow']
 assert all(x['content_type'].startswith('application/json') and x['bytes']<4000 for x in posts)
 page.set_viewport_size({'width':844,'height':390})
 result['short_viewport_composer_visible']=page.locator('#message').evaluate('(e)=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}')
 assert result['short_viewport_composer_visible']
 page.locator('#open-model').click();page.locator('#unload').click()
 assert 'غیرفعال' in page.locator('#core-status').inner_text()
 result['unload_status_verified']=True
 (OUT/'clarity-browser.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 browser.close()
