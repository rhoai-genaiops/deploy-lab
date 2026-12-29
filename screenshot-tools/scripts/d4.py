import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'projects/user1-canopy?section=workbenches'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(5000); dismiss(pg)
    row=pg.locator('tr').filter(has_text='user1-canopy').first
    print(row.inner_text().replace('\n',' | ')[:200])
    link=row.get_by_role('link',name='user1-canopy').first if row.get_by_role('link',name='user1-canopy').count() else row.get_by_text('user1-canopy',exact=True).first
    st=row.get_by_text('Ready',exact=True).first
    boxes(pg,[link]+([st] if st.count() else []))
    shot(pg,'/tmp/shots/sj/ch3/open-workbench.png')
    b.close()
