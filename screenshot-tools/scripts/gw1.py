import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k2.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
    b,c,pg=start(p)
    catalog(pg,'Mcp Gateway','ch8/dbg-gwcat.png')
    v=pg.evaluate("()=>{const m=window.monaco; return m? m.editor.getModels().map(x=>x.getValue()).join('\\n=====\\n') : 'NO MONACO'}")
    print(v[:3000]); b.close()
