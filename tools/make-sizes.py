"""Tạo các cỡ thu nhỏ của hình minh họa vào assets/sizes/ (trình duyệt tự chọn qua srcset, nét không bị răng cưa).
Chạy lại mỗi khi thay hero-vector, card-*, banner-*, mate-* hoặc q*-*:  python3 tools/make-sizes.py   (cần Pillow)"""
from pathlib import Path
from PIL import Image
A = Path(__file__).resolve().parent.parent / 'assets'
(A / 'sizes').mkdir(exist_ok=True)
JOBS = {'hero-vector': (800, 1200, 1600, 2200)}
for c in ('KT', 'DH', 'TP', 'GN', 'GM', 'TL'):
    JOBS[f'card-{c}'] = (240, 400, 800)
    JOBS[f'banner-{c}'] = (900, 1300, 1800, 2400)
    JOBS[f'mate-{c}'] = (500, 900)   # hình đã tách nền cho thẻ "Đồng đội ăn ý"
    for g in 'fm':   # trang kết quả theo nhân vật đã chọn: -f (Nữ) / -m (Nam)
        JOBS[f'card-{c}-{g}'] = (240, 400, 800); JOBS[f'banner-{c}-{g}'] = (900, 1300, 1800, 2400)
for i in range(1, 7):
    for g in 'fm': JOBS[f'q{i}-{g}'] = (300, 560, 900)
for name, widths in JOBS.items():
    im = Image.open(A / f'{name}.webp')
    im = im.convert('RGBa') if im.mode == 'RGBA' else im.convert('RGB')   # RGBa: thu nhỏ không bị viền tối quanh nền trong suốt
    for w in widths:
        if w >= im.width: continue
        o = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
        (o.convert('RGBA') if o.mode == 'RGBa' else o).save(A / 'sizes' / f'{name}-{w}.webp', quality=90, method=6)
