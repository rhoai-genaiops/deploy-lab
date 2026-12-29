import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(5000)
    print(pg.locator('main').get_by_text('Viewing version').first.inner_text())
    v4=pg.locator('main').get_by_text('Version 4',exact=True).first
    row=v4.locator('xpath=ancestor::*[self::li or self::tr or @role="row" or contains(@class,"item")][1]')
    nav=pg.locator('nav').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Prompts').first,200), row if row.count() else v4]); shot(pg,'ch6/mlflow-gepa.png')
    # Experiments
    nav.get_by_text('Develop & train',exact=True).first.click(); pg.wait_for_timeout(600)
    nav.get_by_role('link',name='Experiments').first.click(); pg.wait_for_timeout(6000)
    print(pg.url)
    pg.goto(pg.url.split('?')[0].replace('user1-canopy','user1-toolings')+('?'+pg.url.split('?')[1].replace('user1-canopy','user1-toolings') if '?' in pg.url else '')); pg.wait_for_timeout(6000)
    print(pg.url); pg.screenshot(path='ch6/dbg-exp-t.png')
    print(pg.locator('main').inner_text()[:500])
    b.close()
