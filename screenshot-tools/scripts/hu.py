import sys,yaml; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
def upgrade(release, text, shotpath=None, box=(), dry=False):
    """Set YAML view to `text`, optionally box lines starting with keys in `box` (key, nlines), click Upgrade."""
    with sync_playwright() as p:
        b,c,pg=start(p,1500,950)
        pg.goto(CONSOLE+f'helm-releases/ns/user1-canopy/{release}/upgrade'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
        y=pg.locator('#form-radiobutton-editorType-yaml-field')
        if y.count() and y.is_enabled(): y.check(); pg.wait_for_timeout(2000)
        pg.evaluate("v=>window.monaco.editor.getModels()[0].setValue(v)",text); pg.wait_for_timeout(1500)
        if shotpath:
            lines=pg.locator('.view-lines .view-line'); n=lines.count()
            tops=[(lines.nth(i).bounding_box()['y'],lines.nth(i)) for i in range(n)]; tops.sort(key=lambda t:t[0])
            class R:
                def __init__(s,l,k): s.l=l; s.k=k
                def bounding_box(s):
                    f=s.l.bounding_box(); return {'x':f['x'],'y':f['y'],'width':640,'height':f['height']*s.k}
            locs=[]
            for key,k in box:
                for _,l in tops:
                    if l.inner_text().replace('\u00a0',' ').startswith(key): locs.append(R(l,k)); break
                else: print('box key not found',key)
            up=pg.get_by_role('button',name='Upgrade',exact=True)
            pg.mouse.move(5,5); boxes(pg,locs+[up]); shot(pg,shotpath)
        if not dry:
            pg.get_by_role('button',name='Upgrade',exact=True).click(); pg.wait_for_timeout(8000); print(release,'->',pg.url)
        b.close()
if __name__=='__main__':
    upgrade(sys.argv[1], open(sys.argv[2]).read())
