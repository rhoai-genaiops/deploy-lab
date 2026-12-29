import sys; sys.path.insert(0,'/tmp/shots/sj'); from s4c import *
with sync_playwright() as p:
    b,pg=s4login(p)
    pg.get_by_role('link',name='Storage Management').first.click(); pg.wait_for_timeout(4000)
    bell=pg.get_by_role('button',name='Notifications: documents')
    pg.mouse.move(5,5); boxes(pg,[Wide(pg.get_by_role('link',name='Storage Management').first,200),bell]); shot(pg,'/tmp/shots/sj/ch5/s4-webhook-1.png')
    bell.click(); pg.wait_for_timeout(2000)
    d=pg.locator('[role=dialog]').last; print(d.inner_text()[:400])
    ad=d.get_by_role('button',name=re.compile('Add Notification',re.I)).first; ad.click(); pg.wait_for_timeout(1500)
    d=pg.locator('[role=dialog]').last; print('---',d.inner_text()[:600])
    print([(i.get_attribute('id'),i.get_attribute('type'),i.get_attribute('placeholder'),i.get_attribute('aria-label')) for i in d.locator('input,textarea,select').all()])
    pg.screenshot(path='/tmp/shots/sj/w-s4n.png')
    b.close()
