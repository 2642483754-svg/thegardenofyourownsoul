from pathlib import Path
from playwright.sync_api import sync_playwright
import json, tempfile, os, base64
from io import BytesIO
from PIL import Image
root=Path(__file__).resolve().parents[1]
qs=json.loads((root/'data/questions.json').read_text())
artifacts=root/'tests/artifacts';artifacts.mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 restricted=os.environ.get('GARDEN_RESTRICTED_BROWSER')=='1'
 if restricted: page.set_content((root/'dist/index.html').read_text())
 else: page.goto('http://127.0.0.1:5173/')
 page.get_by_role('button',name='展开地图').click();page.get_by_role('button',name='踏上旅程').click()
 page.get_by_role('button',name='继续前行').click();page.wait_for_selector('#next');assert page.locator('#next').is_disabled();page.locator('.choice').first.click();page.screenshot(path=str(artifacts/'quiz.png'));
 if not restricted: page.reload();assert page.locator('input[name=choice]').first.is_checked()
 assert page.locator('#progressCount').inner_text()=='0 / 45';page.locator('#next').click()
 for i,q in enumerate(qs[1:],1):
  if i%5==0:page.get_by_role('button',name='继续前行').click()
  page.wait_for_url('**/quiz/'+q['id']+'/**');page.wait_for_selector('#next')
  if q['explore']:
   before=page.locator('#progressCount').inner_text();page.locator('.choice').first.click();page.locator('#next').click();page.wait_for_url('**/quiz/'+q['id']+'/scored');assert page.locator('#progressCount').inner_text()==before
   if q['id']=='Q07':
    page.locator('.choice').first.click();page.get_by_role('button',name='上一题').click();page.wait_for_url('**/explore');page.locator('.choice').nth(1).click();page.locator('#next').click();page.wait_for_url('**/scored');assert page.locator('#next').is_disabled()
  page.locator('.choice').first.click();page.locator('#next').click()
 page.wait_for_url('**/epilogue');page.get_by_role('button',name='让花园生长').click();page.wait_for_url('**/result');page.wait_for_timeout(900);assert page.locator('.trait-card').count()==5;assert page.locator('#garden image').count()==5;page.screenshot(path=str(artifacts/'result.png'),full_page=True)
 page.get_by_role('button',name='查看完整人格档案').click();assert page.locator('.profile-item').count()==15;page.get_by_role('button',name='返回花园').click();page.locator('#plantCount').fill('15');assert page.locator('#garden image').count()==15;page.get_by_role('button',name='恢复默认').click();page.get_by_role('button',name='生成旅行纪念票').click();page.wait_for_selector('#ticketPreview img');page.screenshot(path=str(artifacts/'ticket.png'),full_page=True)
 if restricted:
  uri=page.locator('#ticketPreview img').get_attribute('src');assert Image.open(BytesIO(base64.b64decode(uri.split(',')[1]))).size==(1080,1620)
 else:
  with page.expect_download() as d:page.locator('#saveTicket').click()
  with tempfile.TemporaryDirectory() as td:
   png=Path(td)/'ticket.png';d.value.save_as(png);assert Image.open(png).size==(1080,1620)
 for w in [320,390,768,1440]:
  page.set_viewport_size({'width':w,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.get_by_role('button',name='返回花园').click();page.get_by_role('button',name='重新开始').click();page.locator('#cancelReset').click();assert page.locator('.trait-card').count()==5;page.get_by_role('button',name='重新开始').click();page.locator('#doReset').click();page.wait_for_url('**/prologue');page.evaluate("location.hash='/result'");page.wait_for_url('**/quiz/Q01/scored');assert page.locator('#next').is_disabled();assert not errors,errors
 print('PASS: 51 steps, exploration edit, 15 traits, garden count, PNG 1080×1620, responsive, reset, route guard, no page errors; '+('in-memory restricted browser; refresh/download not tested' if restricted else 'refresh and download verified'))
 b.close()
