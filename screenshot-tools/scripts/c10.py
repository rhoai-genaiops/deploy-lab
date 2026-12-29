import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'k8s/cluster/projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000)
    try: pg.get_by_role('button',name='Skip tour').click(timeout=5000); pg.wait_for_timeout(1500)
    except Exception as e: print('no tour')
    pg.screenshot(path='/tmp/shots/sj/w-console2.png')
    nav=pg.locator('nav').first
    for g in ['Ecosystem','Workloads','Home']:
        try: nav.get_by_text(g,exact=True).first.click(); pg.wait_for_timeout(700)
        except Exception as e: print('x',g)
    print(nav.inner_text().replace('\n',' | ')[:900])
    pg.screenshot(path='/tmp/shots/sj/w-console-nav.png'); save(c); b.close()
