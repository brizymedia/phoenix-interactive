# -*- coding: utf-8 -*-
"""
피닉스인터랙티브 기존 홈페이지(www.sound.kr)에서 받아 둔 사진(_raw/img/)을 assets/img/p/<코드>.webp 로 줄여 넣는다.
로고는 원본 일러스트(_raw/original.ai → _raw/logo_v.png · logo_h.png)에서 만든다.

  python tools/import_photos.py

_raw/ 는 레포에 올리지 않는다(.gitignore).
뺀 것: 기존 사이트 대문의 영화 「쇼생크 탈출」 장면 5장(저작권), 청와대 행사의 방송 화면 갈무리(YTN 로고), 남의 스톡 그림.
"""
import os, subprocess
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, '_raw')
SRC = os.path.join(RAW, 'img')
OUT = os.path.join(ROOT, 'assets', 'img', 'p')
os.makedirs(OUT, exist_ok=True)

# 코드: (원본 파일, 긴 변 최대 px)
PICKS = {
    # 행사 갤러리 (기존 GALLERY 게시판 6건 중 사진을 쓸 수 있는 5건)
    'hd1': ('gallery7_00.jpg', 1600), 'hd2': ('gallery7_02.jpg', 1600), 'hd3': ('gallery7_03.jpg', 1600), 'hd4': ('gallery7_04.jpg', 1600),
    'jn1': ('gallery6_02.jpg', 1600), 'jn2': ('gallery6_03.jpg', 1400), 'jn3': ('gallery6_00.jpg', 1200), 'jn4': ('gallery6_01.jpg', 1100),
    'tf1': ('gallery5_00.jpg', 1600), 'tf2': ('gallery5_01.jpg', 1600), 'tf3': ('gallery5_02.jpg', 1600), 'tf4': ('gallery5_03.jpg', 1600), 'tf5': ('gallery5_04.jpg', 1600), 'tf6': ('gallery5_05.jpg', 1600),
    'gx1': ('gallery4_00.jpg', 1600), 'gx2': ('gallery4_01.jpg', 1600), 'gx3': ('gallery4_02.jpg', 1600), 'gx4': ('gallery4_03.jpg', 1600), 'gx5': ('gallery4_04.jpg', 1600),
    'sj1': ('gallery3_00.jpg', 1600), 'sj2': ('gallery3_02.jpg', 1600), 'sj3': ('gallery3_03.jpg', 1600), 'sj4': ('gallery3_04.jpg', 1600),
    # 장비 15종 (대문 EQUIPMENT)
    **{f'eq{i:02d}': (f'main_main-fp-tiles-10icon2-{i:02d}.jpg', 600) for i in range(1, 16)},
    # 조명 · 영상 · 무대
    'ls1': ('main_main-fp-tiles-8icon1-01.jpg', 1000), 'ls2': ('main_main-fp-tiles-8icon1-02.jpg', 1000), 'ls3': ('main_main-fp-tiles-8icon1-03.jpg', 1000),
    'lamp': ('main_main-fp-tiles-8icon1.jpg', 1920), 'desk': ('main_main-fp-about1.jpg', 1920), 'desk2': ('main_main-fp-tiles-10icon1.jpg', 1920),
    # 섭외 (CASTING 게시판)
    'c1': ('cast_0.jpg', 700), 'c2': ('cast_1.jpg', 700), 'c3': ('cast_2.jpg', 900), 'c4': ('cast_3.jpg', 800), 'c5': ('cast_4.png', 800),
}

for code, (fn, mx) in PICKS.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, fn))).convert('RGB')
    im.thumbnail((mx, mx), Image.LANCZOS)
    im.save(os.path.join(OUT, code + '.webp'), 'WEBP', quality=80, method=6)
    print(code, im.size)

# 로고 (투명 PNG → webp · png)
IMG = os.path.join(ROOT, 'assets', 'img')
for n, w in (('logo_h', 720), ('logo_v', 520)):
    im = Image.open(os.path.join(RAW, n + '.png')).convert('RGBA')
    im = im.crop(im.getbbox())
    im.thumbnail((w, w), Image.LANCZOS)
    im.save(os.path.join(IMG, n.replace('_', '-') + '.png'), optimize=True)
    im.save(os.path.join(IMG, n.replace('_', '-') + '.webp'), 'WEBP', quality=90)
    print(n, im.size)
# 마크만(새 + 원) — 가로형 로고의 왼쪽
h = Image.open(os.path.join(RAW, 'logo_h.png')).convert('RGBA'); h = h.crop(h.getbbox())
mark = h.crop((0, 0, int(h.width * 0.395), h.height)); mark = mark.crop(mark.getbbox())
sq = max(mark.size); can = Image.new('RGBA', (sq, sq), (0, 0, 0, 0)); can.paste(mark, ((sq - mark.width) // 2, (sq - mark.height) // 2))
can.resize((256, 256), Image.LANCZOS).save(os.path.join(IMG, 'logo-mark.png'), optimize=True)
fav = Image.new('RGBA', (sq + sq // 5, sq + sq // 5), (15, 6, 66, 255)); fav.paste(mark, ((fav.width - mark.width) // 2, (fav.height - mark.height) // 2), mark)
fav.resize((192, 192), Image.LANCZOS).save(os.path.join(IMG, 'favicon.png'), optimize=True)
print('mark ok')

# 대문 영상 (기존 대문 영상 — 콘솔 위 「Sounds good!」) 가볍게 다시 굽기
FF = os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Links\ffmpeg.exe')
VD = os.path.join(ROOT, 'assets', 'video'); os.makedirs(VD, exist_ok=True)
if os.path.exists(FF):
    subprocess.run([FF, '-v', 'error', '-y', '-i', os.path.join(SRC, 'main_main.mp4'), '-an', '-vf', 'scale=1280:-2', '-c:v', 'libx264', '-crf', '27', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(VD, 'hero.mp4')], check=True)
    subprocess.run([FF, '-v', 'error', '-y', '-ss', '4', '-i', os.path.join(SRC, 'main_main.mp4'), '-frames:v', '1', '-vf', 'scale=1280:-2', '-q:v', '4', os.path.join(VD, 'hero.jpg')], check=True)
    print('video', os.path.getsize(os.path.join(VD, 'hero.mp4')))
