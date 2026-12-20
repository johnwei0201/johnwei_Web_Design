"""把 web_design/ 裡的網頁設計作品轉成網站用的 webp，並更新 src/data/webdesign.js。
手機版看 ORDER（M 版直式畫面），桌機版看 PC_ORDER（PC 版橫式畫面）。

用法：python scripts/build_webdesign.py
順序照下方 ORDER／PC_ORDER；要改播放順序，改它們的排列即可。
"""
import os, shutil
from PIL import Image

SRC = 'web_design'
OUT = 'public/images/webdesign'
DATA = 'src/data/webdesign.js'
MAX_W = 768      # 手機版統一寬度（手機版設計稿的寬）
PC_MAX_W = 1600  # 桌機版統一寬度
QUALITY = 82

# 手機版播放順序（路徑相對於 web_design/）
ORDER = [
    '綠洲改版/綠洲_M/綠洲改版_特別的禮物.jpg',
    '綠洲改版/綠洲_M/綠洲改版_首頁.jpg',
    '綠洲改版/綠洲_M/綠洲改版_MENU_M.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-01.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-02.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-03.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-04.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-05.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-06.jpg',
    '綠洲改版/綠洲_M/綠洲改版_改版介紹-07.jpg',
    '綠洲改版/綠洲_M/綠洲改版_世界副本-01.jpg',
    '綠洲改版/綠洲_M/綠洲改版_世界副本-02.jpg',
    '綠洲改版/綠洲_M/綠洲改版_世界副本-03.jpg',
    '綠洲預先登錄/綠洲預先登錄頁_1.jpg',
    '綠洲預先登錄/綠洲預先登錄頁_2.jpg',
    '綠洲預先登錄/綠洲預先登錄頁_3.jpg',
    '預登網頁_M.jpg',
    '亞特蘭提斯介紹頁.jpg',
    '特別禮物介紹頁.jpg',
    '職業優化介紹頁.jpg',
]

# 桌機版播放順序：綠洲改版的 PC 版
PC_ORDER = [
    '綠洲改版/綠洲_PC/綠洲改版_特別的禮物.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_首頁.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-01.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-02.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-03.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-04.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-05.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-06.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_改版介紹-07.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_世界副本-01.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_世界副本-02.jpg',
    '綠洲改版/綠洲_PC/綠洲改版_世界副本-03.jpg',
    '綠洲預先登錄/綠洲預先登錄頁.jpg',
    '預登網頁_PC.jpg',
]


def convert(order, out, max_w):
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    items = []
    for i, rel in enumerate(order, 1):
        im = Image.open(os.path.join(SRC, rel)).convert('RGB')
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        name = f'{i:02d}.webp'
        im.save(os.path.join(out, name), quality=QUALITY)
        title = os.path.splitext(os.path.basename(rel))[0]  # 標題＝原始檔名（不含副檔名）
        items.append((f"{out.replace('public/', '')}/{name}", im.width, im.height, title))
    return ',\n'.join(f"  {{ src: '{s}', w: {w}, h: {h}, title: '{t}' }}" for s, w, h, t in items), len(items)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    m_rows, m_n = convert(ORDER, f'{OUT}/m', MAX_W)
    pc_rows, pc_n = convert(PC_ORDER, f'{OUT}/pc', PC_MAX_W)
    with open(DATA, 'w', encoding='utf8') as f:
        f.write('// 由 scripts/build_webdesign.py 產生，請勿手動修改\n')
        f.write('// 手機版（M 版直式畫面）\n')
        f.write(f'export const webdesign = [\n{m_rows},\n]\n')
        f.write('// 桌機版（PC 版橫式畫面）\n')
        f.write(f'export const webdesignPC = [\n{pc_rows},\n]\n')
    print(f'手機版 {m_n} 張，桌機版 {pc_n} 張')


if __name__ == '__main__':
    main()
