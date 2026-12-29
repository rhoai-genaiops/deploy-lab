from lib import *
G=f"https://canopy-grafana-route-user1-toolings.{D}"
def dash(pg,name):
    pg.goto(G+'/dashboards?theme=light'); pg.wait_for_timeout(4000)
    e=pg.locator('[aria-label*="Expand folder"]').first
    if e.count(): e.click(); pg.wait_for_timeout(2500)
    pg.get_by_role('link',name=name).first.click(); pg.wait_for_timeout(4000)
    pg.goto(pg.url.replace('from=now-6h','from=now-3h')+('&theme=light' if 'theme=' not in pg.url else '')); pg.wait_for_timeout(10000)
with sync_playwright() as p:
    b,c,pg=start(p)
    for name,top,low in [('vLLM AI501 Metrics Dashboard','metrics2.1','metrics2.2'),('Canopy UI Metrics Dashboard','metrics1.2','metrics3'),('Canopy Backend Metrics Dashboard','metrics3.1','metrics3.2')]:
        dash(pg,name); pg.mouse.move(5,600)
        shot(pg,f'ch6/{top}.png')
        pg.mouse.move(900,600); pg.mouse.wheel(0,700); pg.wait_for_timeout(5000); pg.mouse.move(5,600)
        shot(pg,f'ch6/{low}.png')
        print(name, pg.url)
    b.close()
