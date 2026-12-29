from lib import *
G=f"https://canopy-grafana-route-user1-toolings.{D}"
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(G); pg.wait_for_timeout(3000)
    pg.get_by_text('Log in with OpenShift').click(); pg.wait_for_load_state('load'); pg.wait_for_timeout(3000)
    print('url',pg.url[:120])
    if 'oauth-openshift' in pg.url and pg.locator('#inputUsername').count()==0:
        for l in pg.locator('a').all():
            t=l.inner_text().lower()
            if 'htpasswd' in t and 'admin' not in t: l.click(); break
        pg.wait_for_load_state('load')
    if pg.locator('#inputUsername').count():
        pg.fill('#inputUsername','user1'); pg.fill('#inputPassword',open('/tmp/sj-u1pw').read()); pg.click('button[type=submit]')
        pg.wait_for_load_state('load'); pg.wait_for_timeout(4000)
    print('url',pg.url[:120])
    btn=pg.get_by_role('button',name='Allow selected permissions')
    if btn.count():
        pg.screenshot(path='ch6/dbg-perm.png'); btn.click(); pg.wait_for_load_state('load'); pg.wait_for_timeout(6000)
    print('url',pg.url[:120])
    save(c)
    pg.goto(G+'/connections/datasources'); pg.wait_for_timeout(5000)
    pg.screenshot(path='ch6/dbg-ds.png')
    print(pg.locator('body').inner_text()[:1500])
