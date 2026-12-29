from lib import *
G=f"https://canopy-grafana-route-user1-toolings.{D}"
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(G+'/connections/datasources?theme=light'); pg.wait_for_timeout(5000)
    row=pg.get_by_role('link',name='UWM Prometheus').first
    card=pg.locator('li, [class*=card]').filter(has_text='UWM Prometheus').last
    boxes(pg,[card, pg.get_by_role('link',name='Data sources').first]); shot(pg,'ch6/grafana-data-source1.png')
    row.click(); pg.wait_for_timeout(4000)
    pg.get_by_role('button',name='Save & test').click(); pg.wait_for_timeout(5000)
    pg.mouse.wheel(0,20000); pg.wait_for_timeout(1500)
    ok=pg.get_by_text('Successfully queried the Prometheus API').first
    print('ok',ok.count())
    alert=pg.locator('[data-testid="data-testid Alert success"], [role=status], [class*=alert]').filter(has_text='Successfully').first
    boxes(pg,[alert if alert.count() else ok, pg.get_by_role('button',name='Save & test')]); shot(pg,'ch6/grafana-data-source2.png')
    pg.goto(G+'/dashboards?theme=light'); pg.wait_for_timeout(5000)
    print(pg.locator('main, body').first.inner_text()[:1200])
    pg.screenshot(path='ch6/dbg-dash.png')
