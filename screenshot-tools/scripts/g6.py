from lib import *
G=f"https://canopy-grafana-route-user1-toolings.{D}"
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(G+'/d/canopy-ui-metrics-user1-toolings/canopy-ui-metrics-dashboard?from=now-3h&to=now&var-DS_PROMETHEUS=2982772c-e2b1-41a2-ac5d-988f18c2f5b4&theme=light'); pg.wait_for_timeout(12000); pg.mouse.move(5,600)
    pg.screenshot(path='ch6/dbg-ui-rhoai.png')
    pg.mouse.move(900,600); pg.mouse.wheel(0,700); pg.wait_for_timeout(5000); pg.mouse.move(5,600); pg.screenshot(path='ch6/dbg-ui-rhoai2.png')
    b.close()
