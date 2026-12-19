"""把「漂浮天城」資料夾的素材做成首頁主視覺的分層圖（背景 / 中景 / 前景）。

位置以原本的 public/images/hero-knight.jpg（792x410）為準，
色彩也比對原圖調整，讓分層後看起來跟原圖一致。
用法：python scripts/build_hero_layers.py
"""
import cv2
import numpy as np

SRC = '漂浮天城'
OUT = 'public/images/hero-layers'
K = 2.5                      # 輸出放大倍率（原圖 792x410 → 1980x1025，比原圖清楚）
W, H = round(792 * K), round(410 * K)

# 騎士在原圖的位置（以頭頂、劍尖、披風末端等特徵點對位求得）
KNIGHT_M = np.float32([[0.4356, 0.0459, 81.0259], [0.0050, 0.3778, 59.1378]])


def read(path):
    return cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_UNCHANGED)


def write(path, img, q=88):
    ok, buf = cv2.imencode('.webp', img, [cv2.IMWRITE_WEBP_QUALITY, q])
    buf.tofile(path)


def match_color(rgb, alpha, ref, ref_mask):
    """把 rgb（alpha>0 的部分）的色彩分佈調成跟 ref（ref_mask 範圍）一樣（Lab 平均 / 標準差）"""
    src = cv2.cvtColor(rgb, cv2.COLOR_BGR2LAB).astype(np.float32)
    dst = cv2.cvtColor(ref, cv2.COLOR_BGR2LAB).astype(np.float32)
    sm, dm = alpha > 200, ref_mask
    out = src.copy()
    for c in range(3):
        s_mu, s_sd = src[..., c][sm].mean(), src[..., c][sm].std() + 1e-6
        d_mu, d_sd = dst[..., c][dm].mean(), dst[..., c][dm].std() + 1e-6
        out[..., c] = (src[..., c] - s_mu) * (d_sd / s_sd) + d_mu
    return cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)


def main(flip_city=False, suffix='', city=(None, 0, 0)):
    """city = (縮放（以原圖 792 寬為單位）, x, y)；縮放為 None 時寬度填滿、貼齊下緣"""
    import os
    os.makedirs(OUT, exist_ok=True)
    comp = cv2.resize(cv2.imread('public/images/hero-knight.jpg'), (W, H), interpolation=cv2.INTER_CUBIC)

    # 前景：騎士
    kn = read(f'{SRC}/騎士背影.png')
    M = KNIGHT_M.copy(); M *= K
    kn = cv2.warpAffine(kn, M, (W, H), flags=cv2.INTER_AREA, borderValue=(0, 0, 0, 0))
    ka = kn[..., 3]
    kmask = ka > 230
    kn[..., :3] = match_color(kn[..., :3], ka, comp, kmask)
    write(f'{OUT}/front{suffix}.webp', kn)

    # 中景：漂浮天城（寬度填滿、貼齊下緣）
    ct = read(f'{SRC}/漂浮天城與夢幻浮島.png')
    if flip_city:
        ct = np.ascontiguousarray(ct[:, ::-1])
    cs, cx, cy = city
    if cs is None:
        cs = 792 / ct.shape[1]
        cx, cy = 0, 410 - ct.shape[0] * cs
    Mc = np.float32([[cs * K, 0, cx * K], [0, cs * K, cy * K]])
    mid = cv2.warpAffine(ct, Mc, (W, H), flags=cv2.INTER_AREA, borderValue=(0, 0, 0, 0))
    ma = mid[..., 3]
    bg_mask = ~cv2.dilate(kmask.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool)
    mid[..., :3] = match_color(mid[..., :3], ma, comp, bg_mask)
    write(f'{OUT}/mid{suffix}.webp', mid)

    # 背景：原圖把騎士補掉後大幅模糊，當作遠方的天空
    hole = cv2.dilate(kmask.astype(np.uint8) * 255, np.ones((31, 31), np.uint8))
    small = cv2.resize(comp, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
    hs = cv2.resize(hole, (small.shape[1], small.shape[0]))
    back = cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA)
    back = cv2.GaussianBlur(back, (0, 0), 6)
    back = cv2.resize(back, (W, H), interpolation=cv2.INTER_CUBIC)
    # 模糊後對比會變低，色彩分佈再調回跟原圖一樣
    full = np.full((H, W), 255, np.uint8)
    back = match_color(back, full, comp, bg_mask)
    write(f'{OUT}/back{suffix}.webp', back, 80)

    def over(base, layer):
        a = layer[..., 3:4].astype(np.float32) / 255
        return (base * (1 - a) + layer[..., :3] * a).astype(np.uint8)

    # 整體色調校正：疊好後跟原圖比，把同一個 Lab 校正套到每一層，讓合成結果的色彩跟原圖一致
    prev = over(over(back, mid), kn)
    P = cv2.cvtColor(prev, cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1, 3)
    R = cv2.cvtColor(comp, cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1, 3)
    gain = R.std(0) / (P.std(0) + 1e-6)
    offs = R.mean(0) - P.mean(0) * gain

    def fix(img):
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32) * gain + offs
        return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    back = fix(back)
    mid[..., :3] = fix(mid[..., :3])
    kn[..., :3] = fix(kn[..., :3])
    write(f'{OUT}/back{suffix}.webp', back, 80)
    write(f'{OUT}/mid{suffix}.webp', mid)
    write(f'{OUT}/front{suffix}.webp', kn)
    return over(over(back, mid), kn)


if __name__ == '__main__':
    # 主要版本：城堡在左、浮島在右（跟原圖的配置一樣）
    a = main(True, '', (0.62, -85, -37))
    # 比較用版本：素材原本的方向，城堡在騎士後方
    b = main(False, '-alt', (0.66, -120, -30))
    S = 'C:/Users/user/AppData/Local/Temp/claude/s/887755238546/scratchpad/'
    comp = cv2.resize(cv2.imread('public/images/hero-knight.jpg'), (W, H))
    sheet = np.vstack([comp, a, b])
    cv2.imwrite(S + 'layers_compare.jpg', cv2.resize(sheet, None, fx=0.4, fy=0.4))
    print('ok', W, H)


def build_knight_only():
    """原圖分成兩層：騎士（直接從原圖切出來，位置、顏色完全一樣）＋ 補掉騎士的背景"""
    comp = cv2.imread('public/images/hero-knight.jpg')
    Hc, Wc = comp.shape[:2]
    # 用對位好的騎士素材當提示，在原圖上自動切出騎士（GrabCut）
    kn = read(f'{OUT}/front.webp')
    a = cv2.resize(kn[..., 3], (Wc, Hc), interpolation=cv2.INTER_AREA)
    m = np.full((Hc, Wc), cv2.GC_BGD, np.uint8)
    m[cv2.dilate((a > 20).astype(np.uint8), np.ones((61, 61), np.uint8)) > 0] = cv2.GC_PR_BGD
    m[a > 40] = cv2.GC_PR_FGD
    m[cv2.erode((a > 250).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0] = cv2.GC_FGD
    bgm, fgm = np.zeros((1, 65)), np.zeros((1, 65))
    cv2.grabCut(comp, m, None, bgm, fgm, 6, cv2.GC_INIT_WITH_MASK)
    fg = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8) * 255
    # 劍身很細，GrabCut 抓不到 → 用素材的劍補上
    sword = ((a > 100).astype(np.uint8) * 255)
    sword[:, 300:] = 0
    fg = cv2.bitwise_or(fg, sword)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    # 只留最大的一塊（去掉零星雜點）
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
    fg = ((lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])) * 255).astype(np.uint8)
    alpha = cv2.GaussianBlur(fg, (0, 0), 0.8)

    k = 2
    # 前景：換成「騎士背影」素材（高解析），放到原本騎士的位置，色彩調成跟原圖的騎士一樣
    src = read(f'{SRC}/騎士背影.png')
    M = KNIGHT_M.copy(); M *= k
    nk = cv2.warpAffine(src, M, (Wc * k, Hc * k), flags=cv2.INTER_AREA, borderValue=(0, 0, 0, 0))
    ref = cv2.resize(comp, (Wc * k, Hc * k), interpolation=cv2.INTER_CUBIC)
    refm = cv2.resize(fg, (Wc * k, Hc * k)) > 128
    nk[..., :3] = match_color(nk[..., :3], nk[..., 3], ref, refm)
    write(f'{OUT}/knight.webp', nk, 92)

    # 背景：把騎士的範圍補成周圍的景（騎士往下移 3% 時露出的地方）
    hole = cv2.dilate(fg, np.ones((7, 7), np.uint8))
    bg = cv2.inpaint(comp, hole, 9, cv2.INPAINT_TELEA)
    # 補好的地方太平滑 → 借旁邊雲層的細節紋理疊上去，看起來比較自然
    f = comp.astype(np.float32)
    detail = f - cv2.GaussianBlur(f, (0, 0), 3)
    tex = np.zeros_like(detail)
    for dx in (150, -150, 260):
        sh = np.roll(detail, dx, axis=1)
        ok = np.roll(hole, dx, axis=1) == 0
        use = (tex == 0).all(2) & ok
        tex[use] = sh[use]
    hm = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 3)[..., None]
    bg = np.clip(bg.astype(np.float32) + tex * hm * 0.9, 0, 255).astype(np.uint8)
    bg = cv2.resize(bg, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    # 下方多延伸 9%（鏡射再柔化）：背景往上移 8% 時，下緣不會露出空白，也不用放大變形
    ext = round(bg.shape[0] * 0.09)
    pad = cv2.GaussianBlur(bg[-ext:][::-1], (0, 0), 4)
    bg = np.vstack([bg, pad])
    write(f'{OUT}/bg-noknight.webp', bg, 92)
