import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_timeout(6000); dismiss(pg)
    nav=pg.locator('nav').first
    nav.get_by_text('AI hub',exact=True).first.click(); pg.wait_for_timeout(600)
    nav.get_by_role('link',name='Models').first.click(); pg.wait_for_timeout(7000)
    print(pg.url)
    pg.locator('main').get_by_text('Other Models',exact=True).first.click(); pg.wait_for_timeout(4000)
    srch=pg.locator('main input[type=search], main input[placeholder*="earch"]').first; print('ph', srch.get_attribute('placeholder'))
    pg.screenshot(path='ch9/dbg-cat2.png')
    t=pg.locator('main').inner_text(); i=t.find('TinyLlama'); print('TINY at', i, t[max(0,i-200):i+300] if i>=0 else t[-800:])
    b.close()
