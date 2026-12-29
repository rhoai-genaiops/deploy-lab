import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
def dump(pg,tag):
    pg.mouse.move(5,5); pg.screenshot(path=f'ch9/dbg-{tag}.png', full_page=False)
    m=pg.locator('main').inner_text(); i=m.find('Review'); print(f'===== {tag}\n', m[i+6:i+2500])
    print([(x.get_attribute('id'),x.get_attribute('type'),x.get_attribute('aria-label')) for x in pg.locator('main input, main textarea').all()][:30])
def open_wiz(pg):
    pg.goto(RHOAI+'ai-hub/models/catalog'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('Other Models',exact=True).first.click(); pg.wait_for_timeout(3000)
    pg.locator('main').get_by_text('TinyLlama-1.1B-Chat-v1.0',exact=True).first.click(); pg.wait_for_timeout(4000)
    pg.get_by_role('button',name='Deploy model').first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Select a project').click(); pg.wait_for_timeout(1000)
    o=pg.get_by_role('option',name='user1-canopy'); (o if o.count() else pg.get_by_role('menuitem',name='user1-canopy')).first.click(); pg.wait_for_timeout(2500)
if __name__=='__main__':
  with sync_playwright() as p:
    b,c,pg=start(p,h=1100); open_wiz(pg); dump(pg,'s1')
    for t in ['s2','s3','s4']:
        nx=pg.get_by_role('button',name='Next',exact=True)
        print('next enabled', nx.is_enabled())
        if not nx.is_enabled(): break
        nx.click(); pg.wait_for_timeout(3000); dump(pg,t)
    b.close()
