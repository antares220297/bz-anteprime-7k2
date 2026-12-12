from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1440,'height':900}); pg=c.new_page()
    pg.goto('http://127.0.0.1:8767/mega.html', wait_until='networkidle'); pg.wait_for_timeout(1000)
    pg.evaluate("document.querySelectorAll('[id*=privacy-banner],#shopify-pc__banner').forEach(e=>e.remove())")
    st=lambda: pg.evaluate("()=>({psHidden:document.getElementById('ps').hidden,val:document.getElementById('ps-input').value,active:document.activeElement.id||document.activeElement.className,panelOpen:document.querySelector('.main-nav details.bz-menu-group').open,state:document.querySelector('.ps-panel').dataset.state})")
    # A: mouse click then type
    pg.locator('.main-nav summary.bz-menu-top').nth(0).click(); pg.wait_for_timeout(300)
    pg.locator('.main-nav .bz-menu-search input').first.click(); pg.wait_for_timeout(300)
    print('A after click', st())
    pg.keyboard.type('quarzo'); pg.wait_for_timeout(1800)
    print('A after type', st())
    pg.screenshot(path='test-sheet.png')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    print('A after esc', st())
    # B: keyboard path: open panel, tab to field, type a letter
    pg.locator('.main-nav summary.bz-menu-top').nth(0).focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(300)
    pg.keyboard.press('Tab'); pg.wait_for_timeout(100)
    print('B focus', pg.evaluate("document.activeElement.tagName+' '+(document.activeElement.name||document.activeElement.className)"))
    pg.keyboard.type('pe'); pg.wait_for_timeout(1500)
    print('B after type', st())
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    # C: Enter submit when sheet missing -> check form action
    print('form', pg.evaluate("(()=>{const f=document.querySelector('.main-nav .bz-menu-search form');return f.action+' '+f.method})()"))
    # D: Esc closes panel
    pg.locator('.main-nav summary.bz-menu-top').nth(1).click(); pg.wait_for_timeout(300)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    print('D open after esc', pg.evaluate("document.querySelectorAll('.main-nav details[open]').length"))
    # E: resize to 1024 and 1200 widths: panel clamp
    for W in (1024,1100):
        pg.set_viewport_size({'width':W,'height':768}); pg.wait_for_timeout(300)
        for idx in (0,1):
            pg.locator('.main-nav summary.bz-menu-top').nth(idx).click(); pg.wait_for_timeout(400)
            print(W,idx,pg.evaluate("(()=>{const s=document.querySelector('.main-nav details[open] .bz-menu-sub');const r=s.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),Math.round(r.width),innerWidth,Math.round(innerHeight-r.bottom)]})()"))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    b.close()
