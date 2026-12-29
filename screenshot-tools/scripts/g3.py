from lib import *
G=f"https://canopy-grafana-route-user1-toolings.{D}"
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(G+'/dashboards?theme=light'); pg.wait_for_timeout(4000)
    pg.get_by_role('button',name='Expand folder User1-Toolings Canopy Dashboards').first.click() if pg.get_by_role('button',name='Expand folder User1-Toolings Canopy Dashboards').count() else pg.locator('[aria-label*="Expand folder"]').first.click()
    pg.wait_for_timeout(3000)
    print([l.inner_text() for l in pg.locator('main a, [role=row] a').all()])
    boxes(pg,[pg.get_by_role('link',name='Dashboards').first, pg.get_by_text('User1-Toolings Canopy Dashboards',exact=True).first])
    shot(pg,'ch6/metrics1.png')
    l=pg.get_by_role('link').filter(has_text='Backend').first
    print('backend link', l.inner_text()); l.click(); pg.wait_for_timeout(8000)
    print(pg.url)
    pg.screenshot(path='ch6/dbg-be.png')
