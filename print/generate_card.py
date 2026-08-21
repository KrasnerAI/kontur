# -*- coding: utf-8 -*-
"""
Генерация QR + печатной карточки по форме бэджа (90x120 мм, +3 мм bleed) для Технопром-2026.
QR ведёт на страницу контур-теста. Бренд ICS: графит + жёлтый, Segoe UI.
"""
import segno
from PIL import Image, ImageDraw, ImageFont

URL = "https://krasnerai.github.io/kontur/"

# --- геометрия (300 dpi) ---
DPI = 300
MM = DPI / 25.4
TRIM_W, TRIM_H = 90, 120           # мм, размер после реза
BLEED = 3                           # мм вылет
W = round((TRIM_W + 2*BLEED) * MM)  # 1134
H = round((TRIM_H + 2*BLEED) * MM)  # 1488
SAFE = round((BLEED + 4) * MM)      # безопасный отступ от края холста

# --- цвета ICS ---
GRAPHITE = (35, 38, 43)
GRAPHITE2 = (46, 50, 58)
YELLOW = (255, 196, 0)
INK = (244, 245, 247)
MUTED = (167, 173, 184)
WHITE = (255, 255, 255)

F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
bold = lambda s: font("segoeuib.ttf", s)
semi = lambda s: font("seguisb.ttf", s)
reg  = lambda s: font("segoeui.ttf", s)

# --- QR ---
qr = segno.make(URL, error='h')          # 30% коррекция — надёжно для печати
qr.save("qr.png", scale=24, border=2, dark="#23262B", light="#FFFFFF")
qr_img = Image.open("qr.png").convert("RGB")

# --- холст ---
img = Image.new("RGB", (W, H), GRAPHITE)
d = ImageDraw.Draw(img)

def center_text(y, text, fnt, fill):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y

# 1. Логотип сверху
y = SAFE + 4
ics = "ICS"; cons = " Consulting"
f_logo = bold(44)
wt = d.textlength(ics, font=f_logo) + d.textlength(cons, font=f_logo)
x = (W - wt) / 2
d.text((x, y), ics, font=f_logo, fill=YELLOW)
d.text((x + d.textlength(ics, font=f_logo), y), cons, font=f_logo, fill=INK)

# 2. Хедлайн-провокация
y += 108
center_text(y, "Кто у вас", bold(80), INK)
y += 84
center_text(y, "скажет ИИ", bold(80), INK)
y += 92
center_text(y, "«СТОП»?", bold(116), YELLOW)

# 3. Подзаголовок
y += 150
center_text(y, "Сверь свой контур за 30 секунд", semi(37), MUTED)

# 4. Белая панель с QR
y += 66
qr_side = round(36 * MM)           # ~36 мм — надёжно сканируется, не давит вёрстку
qr_img_r = qr_img.resize((qr_side, qr_side), Image.NEAREST)
pad = round(4 * MM)
panel_w = qr_side + 2*pad
panel_h = qr_side + 2*pad
px = (W - panel_w) // 2
py = y
d.rounded_rectangle([px, py, px+panel_w, py+panel_h], radius=round(4*MM), fill=WHITE)
img.paste(qr_img_r, (px+pad, py+pad))

# 5. Подпись под QR
y = py + panel_h + 30
center_text(y, "Наведи камеру телефона", semi(32), INK)

# 6. Имя
y += 58
center_text(y, "Алексей Краснер", bold(38), INK)
y += 46
center_text(y, "Департамент ИИ и анализа данных · ICS Consulting", reg(25), MUTED)

# 7. Футер
fy = H - SAFE - 36
center_text(fy, "ics-consulting.ru   ·   @krasnerai", semi(29), YELLOW)

# --- вывод ---
img.save("kontur-badge_90x120_v01.png", dpi=(DPI, DPI))
img.convert("RGB").save("kontur-badge_90x120_v01.pdf", "PDF", resolution=DPI)
print("OK:", W, "x", H, "px @", DPI, "dpi ->", URL)
