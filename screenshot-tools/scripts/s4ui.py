import sys, subprocess, base64, os; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
env=dict(os.environ, KUBECONFIG='/tmp/sj-user1.kubeconfig')
g=lambda k: base64.b64decode(subprocess.check_output(['oc','get','secret','s4-credentials','-n','user1-toolings','-o',f'jsonpath={{.data.{k}}}'],env=env)).decode()
U=f"https://s4-user1-toolings.{D}"
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1500,'height':850},device_scale_factor=2,color_scheme='light',ignore_https_errors=True); pg=c.new_page()
    pg.goto(U+'/browse/test-results'); pg.wait_for_load_state('load'); pg.wait_for_timeout(4000)
    pg.screenshot(path='/tmp/shots/sj/w-s4a.png')
    ins=pg.locator('input'); print(ins.count(), [i.get_attribute('type') for i in ins.all()])
    if pg.locator('input[type=password]').count():
        pg.locator('input:not([type=password])').first.fill(g('UI_USERNAME')); pg.locator('input[type=password]').fill(g('UI_PASSWORD')); pg.keyboard.press('Enter'); pg.wait_for_timeout(5000)
        pg.goto(U+'/browse/test-results'); pg.wait_for_timeout(5000)
    pg.get_by_text('latest',exact=True).first.click(); pg.wait_for_timeout(4000); pg.mouse.move(5,5)
    nav=Wide(pg.get_by_role('link',name='Storage Browser').first,200)
    bc=pg.locator('nav[aria-label*="readcrumb" i], .pf-v6-c-breadcrumb').first
    a=pg.locator('tr').filter(has_text='guidellm_benchmark_summary').last; z=pg.locator('tr').filter(has_text='chat_results.yaml').last
    class Rows:
        def bounding_box(s):
            x=a.bounding_box(); y=z.bounding_box(); return {'x':x['x'],'y':x['y'],'width':x['width'],'height':y['y']+y['height']-x['y']}
    rows=Rows()
    boxes(pg,[nav,bc,rows]); shot(pg,'/tmp/shots/sj/ch4/guidellm-results.png')
    b.close()
