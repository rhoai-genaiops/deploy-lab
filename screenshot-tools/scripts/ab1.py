import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(5000)
    print(pg.locator('main').get_by_text('Viewing version').first.inner_text())
    al=pg.get_by_text('Aliases:',exact=True).first
    btn=al.locator('xpath=following::button[1]'); print('btn', btn.get_attribute('aria-label'), btn.inner_text())
    btn.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last; print(dlg.inner_text()[:300])
    inp=dlg.locator('input').first; inp.fill('champion'); inp.press('Enter'); pg.wait_for_timeout(1000)
    sv=dlg.get_by_role('button',name='Save aliases')
    boxes(pg,[Wide(inp,500),sv]); shot(pg,'ch6/dbg-champ-dlg.png')
    sv.click(); pg.wait_for_timeout(4000)
    al=pg.get_by_text('Aliases:',exact=True).first
    ch=pg.locator('main').get_by_text('champion').first
    a=al.bounding_box(); cbx=ch.bounding_box()
    class Both:
        def bounding_box(s): return {'x':a['x'],'y':min(a['y'],cbx['y']),'width':cbx['x']+cbx['width']+40-a['x'],'height':max(a['height'],cbx['height'])}
    nav=pg.locator('nav').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Prompts').first,200),Both()],pad=6); shot(pg,'ch6/champ-prompt.png')
    b.close()
