import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from fb3 import open_list
with sync_playwright() as p:
    b,c,pg=start(p,w=2000,h=900); open_list(pg)
    hdr=pg.locator('main [role=columnheader], main th').filter(has_text='ab_preference').first
    print('hdr', hdr.count())
    hb=hdr.bounding_box(); rows=pg.locator('main [role=row]').all()
    last=rows[2].bounding_box()
    class Col:
        def bounding_box(s): return {'x':hb['x'],'y':hb['y'],'width':hb['width'],'height':last['y']+last['height']-hb['y']}
    boxes(pg,[Col()]); shot(pg,'ch6/ab_preference.png')
    b.close()
