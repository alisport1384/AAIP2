from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path(__file__).resolve().parents[1]/'experiments/huggingface_deployment';events=[]
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=['--no-sandbox']);page=browser.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e:events.append(str(e)))
 page.goto('https://alierfun-aaip2-chat.static.hf.space',wait_until='networkidle',timeout=60000);print('TITLE',page.title(),flush=True);print('HEALTH',page.locator('#health').inner_text(timeout=30000),flush=True);page.screenshot(path=str(out/'desktop-ui.png'),full_page=True)
 page.locator('#message').fill('What is the capital of Finland? Answer in one sentence with a citation.');page.locator('#send').click();page.wait_for_function("document.querySelector('#send').disabled === false",timeout=180000);print('ANSWER',page.locator('.message.assistant').last.inner_text(),flush=True);page.screenshot(path=str(out/'chat-tested.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(out/'mobile-ui.png'),full_page=True);overflow=page.evaluate('document.documentElement.scrollWidth > innerWidth');print('MOBILE_OVERFLOW',overflow);print('ERRORS',events)
 (out/'browser-test.json').write_text(json.dumps({'url':page.url,'title':page.title(),'javascript_errors':events,'mobile_horizontal_overflow':overflow,'answer_panel':page.locator('.message.assistant').last.inner_text()},ensure_ascii=False,indent=2));browser.close()
