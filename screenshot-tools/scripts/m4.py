import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'maas/keys-and-subs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    t=pg.get_by_role('tab',name='My subscriptions'); t.click(); pg.wait_for_timeout(3000)
    ex=pg.locator('main tbody button[aria-label*="xpand"], main tbody td button').first
    ex.click(); pg.wait_for_timeout(1500)
    print(pg.locator('main').inner_text()[:1200])
    pg.mouse.move(5,5)
    boxes(pg,[t, pg.locator('main table').first])
    shot(pg,O+'maas-subscription.png')
    pg.get_by_role('tab',name='API keys').click(); pg.wait_for_timeout(2000)
    pg.get_by_role('button',name='Create API key').click(); pg.wait_for_timeout(2500)
    dlg=pg.locator('[role=dialog]').last
    print('DIALOG', dlg.inner_text()[:1500])
    print(dlg.evaluate("d=>[...d.querySelectorAll('input,select,textarea,button')].map(e=>e.tagName+'#'+e.id+' '+(e.getAttribute('aria-label')||'')+' '+(e.innerText||'').slice(0,30))"))
    pg.screenshot(path=O+'dbg-create.png')
    b.close()
