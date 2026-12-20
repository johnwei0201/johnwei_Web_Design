"""
把 banner_xxx 資料夾裡的作品轉成網頁用的圖片，並更新 src/data/works.js。

用法（在專案根目錄執行）：
    python scripts/build_banners.py            # 更新全部系列
    python scripts/build_banners.py lineage-m  # 只更新天堂M

需要 Pillow：pip install pillow
"""
import os, re, sys, shutil
from PIL import Image

# 系列 id → 原始資料夾
SERIES = {
    'lineage-m': 'banner_天M',
    'lineage-r': 'banner_天R',
    'prasia': 'banner_波拉西亞',
    'other': 'banner_other',
}
MAX_SIZE = 1100   # 最長邊（px）
QUALITY = 84
EXTS = ('.jpg', '.jpeg', '.png', '.webp')
DATA = 'src/data/works.js'


# 指定播放順序（填檔名裡的編號）；沒列到的照編號排在後面
ORDER = {
    # 波拉西亞：正方形的（12～19）先播，再播橫式的（8～11、20～26）
    'prasia': [12, 13, 14, 15, 16, 17, 18, 19, 8, 9, 10, 11, 20, 21, 22, 23, 24, 25, 26],
    # 天堂R：「全職業平衡優化」（14）排第一，其餘照編號
    'lineage-r': [14],
}


def num(name):
    m = re.findall(r'(\d+)', name)
    return int(m[-1]) if m else 0


def build(sid, folder):
    out_dir = f'public/images/works/{sid}'
    shutil.rmtree(out_dir, ignore_errors=True)   # 清掉舊檔，避免刪除的圖殘留
    os.makedirs(out_dir)
    files = sorted((f for f in os.listdir(folder) if f.lower().endswith(EXTS)), key=lambda f: (num(f), f))
    order = ORDER.get(sid)
    if order:
        rank = {n: i for i, n in enumerate(order)}
        files.sort(key=lambda f: (rank.get(num(f), len(order)), num(f)))
    paths = []
    for i, f in enumerate(files, 1):
        im = Image.open(os.path.join(folder, f)).convert('RGB')
        im.thumbnail((MAX_SIZE, MAX_SIZE), Image.LANCZOS)
        name = f'{i:02d}.webp'
        im.save(os.path.join(out_dir, name), quality=QUALITY)
        paths.append(f'images/works/{sid}/{name}')
    return paths


def update_data(sid, paths):
    s = open(DATA, encoding='utf8').read()
    start = s.index(f"id: '{sid}'")
    a = s.index('images: [', start)
    b = s.index(']', a) + 1
    body = ',\n'.join(f"      '{p}'" for p in paths)
    s = s[:a] + f'images: [\n{body},\n    ]' + s[b:]
    open(DATA, 'w', encoding='utf8').write(s)


if __name__ == '__main__':
    targets = sys.argv[1:] or list(SERIES)
    for sid in targets:
        folder = SERIES[sid]
        if not os.path.isdir(folder):
            print(f'略過 {sid}：找不到 {folder}')
            continue
        paths = build(sid, folder)
        update_data(sid, paths)
        print(f'{sid}: {len(paths)} 張')
