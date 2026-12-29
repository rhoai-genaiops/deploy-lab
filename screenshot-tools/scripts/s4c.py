import re, sys, subprocess, base64, os; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
env=dict(os.environ, KUBECONFIG='/tmp/sj-user1.kubeconfig')
g=lambda k: base64.b64decode(subprocess.check_output(['oc','get','secret','s4-credentials','-n','user1-toolings','-o',f'jsonpath={{.data.{k}}}'],env=env)).decode()
U=f"https://s4-user1-toolings.{D}"
def s4login(p,H=850):
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1500,'height':H},device_scale_factor=2,color_scheme='light',ignore_https_errors=True,locale='en-US'); pg=c.new_page()
    pg.goto(U); pg.wait_for_load_state('load'); pg.wait_for_timeout(3000)
    pg.locator('input:not([type=password])').first.fill('user1'); pg.locator('input[type=password]').fill(g('UI_PASSWORD')); pg.keyboard.press('Enter'); pg.wait_for_timeout(4000)
    acc=pg.get_by_role('button',name='Accept')
    if acc.count(): acc.first.click(); pg.wait_for_timeout(800)
    return b,pg
if __name__=='__main__':
  with sync_playwright() as p:
    b,pg=s4login(p)
    pg.get_by_role('link',name='Storage Management').first.click(); pg.wait_for_timeout(4000)
    acc=pg.get_by_role('button',name='Accept')
    if acc.count(): acc.first.click(); pg.wait_for_timeout(800)
    pg.mouse.move(5,5); pg.screenshot(path='/tmp/shots/sj/w-s4m.png'); print(pg.url)
    row=pg.locator('tr').filter(has_text='documents').first
    print([ (bt.get_attribute('aria-label'), bt.inner_text()) for bt in row.locator('button').all()])
    b.close()
