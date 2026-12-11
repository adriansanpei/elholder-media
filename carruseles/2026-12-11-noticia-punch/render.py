import os
from playwright.sync_api import sync_playwright
H='file://'+os.path.abspath('src/slide.html')
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={'width':1080,'height':1350})
    for i in (1,2,3,4):
        pg.goto(H+f'#{i}'); pg.reload(); pg.wait_for_timeout(500)
        pg.screenshot(path=f'slide-{i}.jpg',type='jpeg',quality=92)
    b.close()
from PIL import Image
s=Image.new('RGB',(2160,675));[s.paste(Image.open(f'slide-{i}.jpg').resize((540,675)),((i-1)*540,0)) for i in (1,2,3,4)];s.save('preview.jpg',quality=88)
