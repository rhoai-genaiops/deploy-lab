from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/ns/user1-test/core~v1~Pod'); pg.wait_for_timeout(8000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Pods').first.is_visible(): nav.get_by_text('Workloads',exact=True).first.click(); pg.wait_for_timeout(800)
    row=pg.locator('[role=row], tr').filter(has_text='canopy-ui-').first
    kb=row.locator('button[aria-label*="ctions"], button[data-test-id="kebab-button"]').last
    if not kb.count(): kb=row.locator('button').last
    kb.click(); pg.wait_for_timeout(1200)
    dl=pg.get_by_role('menuitem',name='Delete Pod').first
    proj=pg.get_by_text('Project: user1-test').first
    pg.mouse.move(5,400)
    boxes(pg,[Wide(nav.get_by_role('link',name='Pods').first,200),proj,row.locator('a').first,dl]); shot(pg,'ch6/delete-pod-for-feedback.png')
    b.close()
