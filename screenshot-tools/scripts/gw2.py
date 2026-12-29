import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k2.py').read().split('with sync_playwright')[0])
SRV="""servers:
  - name: calendar
    prefix: calendar_
    service: canopy-calendar-mcp-server
    port: 8080
    path: /mcp
  - name: weather
    prefix: weather_
    service: mcp-weather
    namespace: ai501
    port: 80
    path: /mcp
"""
with sync_playwright() as p:
    b,c,pg=start(p)
    catalog(pg,'Mcp Gateway','ch8/dbg-gwcat.png')
    v=pg.evaluate("(srv)=>{const m=window.monaco.editor.getModels()[0]; let t=m.getValue(); const i=t.indexOf('\\nservers:'); t=t.slice(0,i+1)+srv; m.setValue(t); return t}", SRV)
    print(v[-400:])
    pg.get_by_role('button',name='Create',exact=True).last.click(); pg.wait_for_timeout(8000); print(pg.url)
    b.close()
