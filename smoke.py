from playwright.sync_api import sync_playwright
from pathlib import Path
import json
BASE='http://127.0.0.1:8765/'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(BASE); page.locator('#name').fill('Test explorer');page.get_by_text('Come into the village').click();page.get_by_text('Skip',exact=True).click();page.wait_for_timeout(400)
 page.screenshot(path='/mnt/data/village-preview.png');page.get_by_text('Guided adventure',exact=True).click();page.wait_for_timeout(300);page.screenshot(path='/mnt/data/orchard-preview.png');
 page.get_by_text('Ready',exact=True).click();assert 'Add 3' in page.locator('.dialogue p').inner_text()
 for n in [3,5,4]:
  for _ in range(n):page.locator('.apple').first.click()
  page.get_by_text('Ready',exact=True).click()
 page.get_by_text('Next discovery').click()
 for name,letter in [('moon','M'),('sun','S'),('mitten','M'),('sock','S')]:
  page.locator(f'[data-action="picture:{name}"]').click();page.locator(f'[data-action="sort:{letter}"]').click()
 page.get_by_text('Next discovery').click();page.get_by_text('Water',exact=True).click();assert 'First put' in page.locator('.dialogue p').inner_text()
 for x in ['Plant seed','Water','Sunlight']:page.get_by_text(x,exact=True).click()
 page.get_by_text('Finished',exact=True).wait_for(timeout=7000);page.get_by_text('Finished',exact=True).click();page.get_by_text('Next discovery').click();page.screenshot(path='/mnt/data/story-preview.png')
 page.get_by_text('Page ›',exact=True).click();page.get_by_text('Page ›',exact=True).click();page.get_by_text('Finish story',exact=True).click();page.locator('[data-action="answer:apple"]').click();page.get_by_text('To the gathering').click();page.get_by_text('Keep exploring').click()
 page.reload();assert page.locator('.progress').inner_text()=='4/4';page.get_by_text('Grown-ups',exact=True).click();assert '4 of 4' in page.locator('.screen').inner_text();
 # verify offline app shell after activation
 page.evaluate('navigator.serviceWorker.ready');page.wait_for_timeout(400);page.context.set_offline(True);page.reload();assert page.get_by_text('Gathering',exact=True).is_visible();page.context.set_offline(False)
 # desktop layout and drag
 desktop=b.new_page(viewport={'width':1280,'height':800});desktop.on('pageerror',lambda e:errors.append(str(e)));desktop.goto(BASE);desktop.locator('#name').fill('Desktop');desktop.get_by_text('Come into the village').click();desktop.get_by_text('Skip',exact=True).click();desktop.get_by_text('Guided adventure',exact=True).click();desktop.wait_for_timeout(200);box=desktop.locator('.apple').first.bounding_box();target=desktop.locator('.basket').bounding_box();desktop.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2);desktop.mouse.down();desktop.mouse.move(target['x']+target['width']/2,target['y']+target['height']/2,steps=10);desktop.mouse.up();assert desktop.locator('.basket .inside img').count()==1;desktop.screenshot(path='/mnt/data/desktop-preview.png');assert not errors,errors
 print('PASS: mobile viewport full guided flow, correction feedback, progress persistence, offline reload, desktop pointer drag, zero uncaught page errors.');b.close()
