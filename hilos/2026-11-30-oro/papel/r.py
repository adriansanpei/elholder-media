from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]);pg=b.new_page(viewport={'width':1600,'height':900})
    pg.goto('file:///home/claude/elholder-media/hilos/2026-11-30-oro/papel/papel.html');pg.wait_for_timeout(400)
    pg.screenshot(path='../img-papel.jpg',type='jpeg',quality=93);b.close()
