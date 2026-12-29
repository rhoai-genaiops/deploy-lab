import sys; sys.path.insert(0,'/tmp/shots/sj'); from s4c import *
with sync_playwright() as p:
    b,pg=s4login(p,1000)
    pg.get_by_role('link',name='Storage Management').first.click(); pg.wait_for_timeout(4000)
    pg.get_by_role('button',name='Notifications: documents').click(); pg.wait_for_timeout(2000)
    d=pg.locator('[role=dialog]').last
    d.get_by_role('button',name=re.compile('Add Notification',re.I)).first.click(); pg.wait_for_timeout(1500)
    u=d.locator('#notification-endpoint'); u.fill('http://el-canopy-doc-ingestion-event-listener.user1-toolings.svc.cluster.local:8080')
    d.locator('#event-object-removed').uncheck(); pg.wait_for_timeout(500)
    add=d.get_by_role('button',name='Add Notification',exact=True).last
    add.scroll_into_view_if_needed(); pg.mouse.move(5,5)
    boxes(pg,[u, Wide(d.locator('#event-object-created'),200), add]); shot(pg,'/tmp/shots/sj/ch5/s4-webhook-2.png')
    add.click(); pg.wait_for_timeout(2500); print(d.inner_text()[:400])
    b.close()
