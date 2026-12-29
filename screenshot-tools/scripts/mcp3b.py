import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Y="""config:
  port: 8080
  path: /mcp
  env:
    - name: CALENDAR_API_BASE_URL
      value: http://canopy-mcp-calendar-api:8000
    - name: MCP_TRANSPORT
      value: both
"""
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'ai-hub/mcp-servers/catalog/241?q=Redwood'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.get_by_role('button',name='Deploy MCP server').click(); pg.wait_for_timeout(4000)
    d=pg.locator('[role=dialog]').last
    nm=pg.locator('#mcp-deploy-name'); nm.fill('canopy-calendar-mcp-server')
    d.get_by_text('Select a project').click(); pg.wait_for_timeout(1200)
    opt=pg.get_by_role('option',name='user1-canopy')
    if not opt.count(): opt=pg.get_by_role('menuitem',name='user1-canopy')
    opt.first.click(); pg.wait_for_timeout(1000)
    ok=pg.evaluate("(y)=>{const m=window.monaco; if(m&&m.editor.getModels().length){m.editor.getModels()[0].setValue(y);return true} return false}", Y)
    print('monaco api', ok)
    if not ok:
        ed=d.locator('.monaco-editor .view-lines').first; ed.click(); pg.keyboard.press('Meta+A'); pg.keyboard.press('Delete')
        for i,l in enumerate(Y.rstrip('\n').split('\n')):
            if i: pg.keyboard.press('Enter'); pg.keyboard.press('Shift+Home'); pg.keyboard.press('Shift+Home'); pg.keyboard.press('Backspace')
            pg.keyboard.insert_text(l)
    pg.wait_for_timeout(1000)
    txt=pg.evaluate("()=>{const m=window.monaco; if(m&&m.editor.getModels().length) return m.editor.getModels()[0].getValue(); return document.querySelector('.view-lines')?.innerText}")
    print('EDITOR:\n'+str(txt))
    dep=d.get_by_role('button',name='Deploy',exact=True)
    proj=d.get_by_role('button').filter(has_text='user1-canopy').first
    yl=d.get_by_text('YAML configuration',exact=True).first; edb=d.locator('.monaco-editor').first
    class Ed:
        def bounding_box(s):
            a=yl.bounding_box(); z=edb.bounding_box() or a; return {'x':z['x'],'y':z['y'],'width':z['width'],'height':150}
    pg.mouse.move(5,5); boxes(pg,[nm,proj,Ed(),dep]); shot(pg,'ch8/mcp-deploy.png')
    print('enabled', dep.is_enabled())
    import sys
    if 'value: both' not in str(txt) or '      value: both' not in str(txt): print('YAML BAD, abort'); b.close(); sys.exit(1)
    b.close(); sys.exit(0)
    dep.click(); pg.wait_for_timeout(8000); print(pg.url); pg.screenshot(path='ch8/dbg-afterdep.png')
    b.close()
