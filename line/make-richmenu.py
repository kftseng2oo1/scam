# 報平安官方帳號 圖文選單圖片 2500x1686（2 列 × 3 格）
from PIL import Image, ImageDraw, ImageFont
import math, sys
W, H, COLS, ROWS = 2500, 1686, 3, 2
BG, INK, SUB = '#FFF8F2', '#1F1B16', '#6B6157'
RED, GREEN, AMBER, BLUE = '#C62828', '#06A84A', '#E09400', '#2F6FB5'
bold = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 120, index=2)
sub  = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 58, index=2)
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)

def magnifier(cx, cy, c):
    d.rounded_rectangle([cx-120, cy-95, cx+70, cy+40], radius=34, fill=c)          # 訊息泡泡
    d.polygon([(cx-90, cy+30), (cx-105, cy+85), (cx-45, cy+38)], fill=c)
    for k in range(3): d.ellipse([cx-85+k*55-14, cy-42, cx-85+k*55+14, cy-14], fill='white')
    d.ellipse([cx+20, cy-5, cx+130, cy+105], outline=INK, width=22, fill='#FFF3D6')  # 放大鏡
    d.line([cx+115, cy+92, cx+160, cy+137], fill=INK, width=30)
def phone(cx, cy, c):
    d.rounded_rectangle([cx-70, cy-120, cx+70, cy+120], radius=28, fill=c)
    d.rounded_rectangle([cx-52, cy-90, cx+52, cy+70], radius=8, fill='white')
    d.ellipse([cx-14, cy+82, cx+14, cy+110], fill='white')
    d.text((cx, cy-10), '?', font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 120, index=2), fill=c, anchor='mm')
def call165(cx, cy, c):
    d.ellipse([cx-125, cy-125, cx+125, cy+125], fill=c)
    d.text((cx, cy-4), '165', font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 104, index=2), fill='white', anchor='mm')
def wave(cx, cy, c):
    d.ellipse([cx-125, cy-125, cx+125, cy+125], fill=c)
    d.line([cx-62, cy+4, cx-14, cy+52, cx+70, cy-48], fill='white', width=34, joint='curve')
def siren(cx, cy, c):
    # 警示燈：藍紅燈罩＋底座＋光芒
    d.rounded_rectangle([cx-120, cy+60, cx+120, cy+110], radius=14, fill=INK)
    d.pieslice([cx-95, cy-110, cx+95, cy+80], 180, 360, fill=c)
    d.rectangle([cx-95, cy-16, cx+95, cy+62], fill=c)
    d.rectangle([cx, cy-16, cx+95, cy+62], fill='#C62828')
    d.pieslice([cx-95, cy-110, cx+95, cy+80], 270, 360, fill='#C62828')
    d.rounded_rectangle([cx-60, cy-60, cx-30, cy+30], radius=14, fill='#FFFFFF')
    for a, L in [(-150, 60), (-120, 70), (-60, 70), (-30, 60)]:
        r0, r1 = 130, 130 + L; t = math.radians(a)
        d.line([cx + r0*math.cos(t), cy - 15 + r0*math.sin(t), cx + r1*math.cos(t), cy - 15 + r1*math.sin(t)], fill=AMBER, width=18)
def status(cx, cy, c):
    d.rounded_rectangle([cx-105, cy-125, cx+105, cy+125], radius=24, fill=c)
    d.rounded_rectangle([cx-45, cy-142, cx+45, cy-100], radius=12, fill=INK)
    for k in range(3):
        y = cy-55+k*62
        d.ellipse([cx-70, y-16, cx-38, y+16], fill='white')
        d.rounded_rectangle([cx-20, y-12, cx+75, y+12], radius=12, fill='white')
def share(cx, cy, c):
    # 兩個人＋愛心：推薦給親友
    for dx, col in [(-62, c), (62, '#E0483A')]:
        d.ellipse([cx+dx-42, cy-118, cx+dx+42, cy-34], fill=col)
        d.pieslice([cx+dx-78, cy-30, cx+dx+78, cy+126], 180, 360, fill=col)
        d.rectangle([cx+dx-78, cy+47, cx+dx+78, cy+80], fill=col)
    hx, hy, r = cx, cy+100, 34
    d.ellipse([hx-2*r, hy-r, hx, hy+r], fill='#FFFFFF'); d.ellipse([hx, hy-r, hx+2*r, hy+r], fill='#FFFFFF')
    d.polygon([(hx-2*r+4, hy+10), (hx+2*r-4, hy+10), (hx, hy+2.2*r)], fill='#FFFFFF')
    r -= 12
    d.ellipse([hx-2*r, hy-r, hx, hy+r], fill='#E0483A'); d.ellipse([hx, hy-r, hx+2*r, hy+r], fill='#E0483A')
    d.polygon([(hx-2*r+3, hy+6), (hx+2*r-3, hy+6), (hx, hy+2.3*r)], fill='#E0483A')
def shield(cx, cy, c):
    pts = [(cx, cy-135), (cx+115, cy-90), (cx+115, cy+5)]
    for k in range(0, 101, 5):
        t = k/100; pts.append((cx+115*(1-t), cy+5+(130*math.sin(t*math.pi/2))))
    pts += [(cx-115*(1-t), cy+5+130*math.sin(t*math.pi/2)) for t in [k/100 for k in range(100, -1, -5)]]
    pts += [(cx-115, cy-90)]
    d.polygon(pts, fill=c)
    d.line([cx-50, cy, cx-12, cy+40, cx+58, cy-40], fill='white', width=28, joint='curve')

def letter(cx, cy, c):
    # 看得懂：戴老花眼鏡的信封（和 App icon 一致）
    d.rounded_rectangle([cx-150, cy-112, cx+150, cy+112], radius=32, fill=c)
    d.polygon([(cx-118, cy-92), (cx+118, cy-92), (cx, cy-6)], fill='#3E8F6C')
    for s in (-1, 1):
        d.line([cx+s*98, cy-22, cx+s*134, cy-40], fill=INK, width=16)
        d.ellipse([cx+s*56-50, cy-56, cx+s*56+50, cy+44], fill=INK)
        d.ellipse([cx+s*56-35, cy-41, cx+s*56+35, cy+29], fill='#FFC83D')
        d.ellipse([cx+s*53-13, cy-17, cx+s*53+13, cy+9], fill=INK)
    d.arc([cx-36, cy+22, cx+36, cy+82], 25, 155, fill='white', width=14)
def loupe(cx, cy, c):
    # 放大鏡：鏡片裡有一個放大的「字」
    d.line([cx+62, cy+62, cx+132, cy+132], fill=INK, width=46)
    d.ellipse([cx-128, cy-138, cx+92, cy+82], fill=c)
    d.ellipse([cx-104, cy-114, cx+68, cy+58], fill='#FFF6DD')
    d.text((cx-18, cy-30), '字', font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 116, index=2), fill=INK, anchor='mm')

cells = [
    (magnifier, RED,   '查可疑訊息', '轉傳或截圖給我'),
    (phone,     AMBER, '查電話',     '傳號碼給我'),
    (call165,   RED,   '撥打 165',   '反詐騙專線'),
    (siren,     BLUE,  '我要報警',   '110・附近警察局'),
    (loupe,     AMBER, '放大鏡',     '字太小看不清楚'),
    (letter,    '#0B6B45', '看得懂', '信件帳單幫你解釋'),
]
CW, RH = W / COLS, H / ROWS
for i, (icon, col, title, s2) in enumerate(cells):
    c, r = i % COLS, i // COLS
    x0, y0 = round(c*CW), round(r*RH); x1, y1 = round((c+1)*CW), round((r+1)*RH)
    d.rounded_rectangle([x0+18, y0+18, x1-18, y1-18], radius=48, fill='white', outline='#EADFD3', width=6)
    cx = (x0+x1)//2
    icon(cx, y0+290, col)
    d.text((cx, y0+545), title, font=bold, fill=INK, anchor='mm')
    d.text((cx, y0+680), s2, font=sub, fill=SUB, anchor='mm')
im.save(sys.argv[1] if len(sys.argv) > 1 else 'richmenu.png', optimize=True)
