import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
U=CONSOLE+'helm-releases/ns/user1-canopy/canopy-ui/upgrade?actionOrigin=topology'
grp=lambda l: l.locator('xpath=ancestor::div[contains(@class,"form-group") or contains(@class,"pf-v6-c-form__group")][1]')
with sync_playwright() as p:
    b,c,pg=start(p,1500,1150); pg.goto(U); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    fv=pg.locator('#form-radiobutton-editorType-form-field'); fv.check(); pg.wait_for_timeout(2000)
    sch=pg.get_by_role('button',name='Canopy UI Helm Chart Values Schema')
    if sch.get_attribute('aria-expanded')!='true': sch.click(); pg.wait_for_timeout(1000)
    be=pg.locator('#root_BACKEND_ENDPOINT'); be.fill('http://canopy-backend:8000'); pg.locator('h1').first.click()
    pg.mouse.move(5,5)

    img=pg.get_by_role('button',name='image',exact=True)
    if img.get_attribute('aria-expanded')!='true': img.click(); pg.wait_for_timeout(800)
    tag=pg.locator('#root_image_tag'); print('old tag', tag.input_value()); tag.fill('0.13')
    pg.locator('#root_LLM_ENDPOINT').fill('https://llama32-ai501.<CLUSTER_DOMAIN>')
    img.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(600)
    up=pg.get_by_role('button',name='Upgrade',exact=True)
    pg.mouse.move(5,5)
    boxes(pg,[img, grp(tag), up])
    shot(pg,'/tmp/shots/sj/ch3/update-canopy-ui-3.png')
    print('not submitted')
    b.close()
