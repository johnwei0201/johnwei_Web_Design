"""把 web_design/ 裡的網頁設計作品（只要手機版 M，不要 PC 版）轉成網站用的 webp，
並更新 src/data/webdesign.js。

用法：python scripts/build_webdesign.py
順序照下方 ORDER；要改播放順序，改 ORDER 的排列即可。
"""
import os, shutil
from PIL import Image

SRC = 'web_design'
OUT = 'public/images/webdesign'
DATA = 'src/data/webdesign.js'
MAX_W = 768      # 統一寬度（手機版設計稿的寬）
QUALITY = 82

# 播放順序（路徑相對於 web_design/）。PC 版不放。
ORDER = [
    '綠洲改版/綠洲_M/綠洲改版_首頁.jpg',
    '綠洲改版/綠洲_M/綠洲改版_MENU_M.jpg',
    '綠洲改版/綠洲_M/綠洲改版_特別的禮物.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-01.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-02.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-03.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-04.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-05.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-06.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-07.jpg',
    '綠洲改版/綠洲_M/綠洲改版_世界副本-01.jpg',
    '綠洲改版/綠洲_M/綠洲改版_世界副本-02.jpg',
    '綠洲改版/綠洲_M/綠洲改版__世界副本-03.jpg',
    '綠洲預先登錄/綠洲預先登錄頁_1.jpg',
    '綠洲預先登錄/綠洲預先登錄頁_2.jpg',
    '綠洲預先登錄/綠洲預先登錄頁_3.jpg',
    '預登網頁_M.jpg',
    '亞特蘭提斯介紹頁.jpg',
    '特別禮物介紹頁.jpg',
    '職業優化介紹頁.jpg',
]


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    items = []
    for i, rel in enumerate(ORDER, 1):
        im = Image.open(os.path.join(SRC, rel)).convert('RGB')
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        name = f'{i:02d}.webp'
        im.save(os.path.join(OUT, name), quality=QUALITY)
        title = os.path.splitext(os.path.basename(rel))[0]  # 標題＝原始檔名（不含副檔名）
        items.append((f'images/webdesign/{name}', im.width, im.height, title))
    rows = ',\n'.join(f"  {{ src: '{s}', w: {w}, h: {h}, title: '{t}' }}" for s, w, h, t in items)
    with open(DATA, 'w', encoding='utf8') as f:
        f.write('// 由 scripts/build_webdesign.py 產生，請勿手動修改\n')
        f.write(f'export const webdesign = [\n{rows},\n]\n')
    print(f'{len(items)} 張')


if __name__ == '__main__':
    main()
