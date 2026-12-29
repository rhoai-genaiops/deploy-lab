import sys; sys.path.insert(0,'/tmp/shots/sj'); from s4c import *
with sync_playwright() as p:
    b,pg=s4login(p)
    pg.goto(U+'/browse/documents'); pg.wait_for_timeout(4000)
    acc=pg.get_by_role('button',name='Accept')
    if acc.count(): acc.first.click(); pg.wait_for_timeout(800)
    pg.locator('button').filter(has_text='Upload Single File').first.click(); pg.wait_for_timeout(1500)
    pg.locator('input[type=file]').first.set_input_files('/tmp/shots/sj/rdu/data-science-syllabus-240-ects.pdf'); pg.wait_for_timeout(1500)
    pg.locator('[role=dialog]').last.get_by_role('button',name='Upload',exact=True).click(); pg.wait_for_timeout(5000)
    print(pg.locator('tbody').last.inner_text()[:300])
    b.close()
