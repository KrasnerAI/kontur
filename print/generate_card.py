# -*- coding: utf-8 -*-
"""
Генерация QR + печатной карточки по форме бэджа (90x120 мм, +3 мм bleed) для Технопром-2026.
Персоны: Краснер, Мамбетова. Темы:
  dark   — графитовый фон (бумага/картон)
  light  — белый фон (прозрачная/крафтовая самоклейка)
  yellow — жёлтый фон, чёрный QR (наклейка «знак-стоп»)
QR у каждой персоны ведёт на свою страницу контур-теста. Бренд ICS: графит + жёлтый, Segoe UI.
"""
import segno
from PIL import Image, ImageDraw, ImageFont

# --- геометрия (300 dpi) ---
DPI = 300
MM = DPI / 25.4
TRIM_W, TRIM_H = 90, 120
BLEED = 3
W = round((TRIM_W + 2*BLEED) * MM)   # 1134
H = round((TRIM_H + 2*BLEED) * MM)   # 1488
SAFE = round((BLEED + 4) * MM)

# --- палитра ICS ---
GRAPHITE = (35, 38, 43)
BLACK = (0, 0, 0)
YELLOW = (255, 196, 0)
INK = (244, 245, 247)
MUTED_D = (167, 173, 184)
GRAY_L = (107, 114, 128)
GRAPHITE_SOFT = (74, 78, 85)
WHITE = (255, 255, 255)
LINE_L = (227, 229, 233)

F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
bold = lambda s: font("segoeuib.ttf", s)
semi = lambda s: font("seguisb.ttf", s)
reg  = lambda s: font("segoeui.ttf", s)

PERSONS = {
    "krasner": dict(
        name="Алексей Краснер",
        subname="Департамент ИИ и анализа данных · ICS Consulting",
        tg="@krasnerai",
        url="https://krasnerai.github.io/kontur/",
        slug="",
    ),
    "elmira": dict(
        name="Эльмира Мамбетова",
        subname="Ведущий эксперт · ICS Consulting",
        tg="@elya2325",
        url="https://krasnerai.github.io/kontur/elmira/",
        slug="-elmira",
    ),
}

THEMES = {
    "dark": dict(
        suf="", bg=GRAPHITE, head=INK, sub=MUTED_D, name=INK, subname=MUTED_D,
        footer=YELLOW, logo1=YELLOW, logo2=INK, cap=INK,
        accent=None, accent_color=YELLOW,
        panel_fill=WHITE, panel_border=None,
        qr_dark="#23262B", qr_light="#FFFFFF",
    ),
    "light": dict(
        suf="_light", bg=WHITE, head=GRAPHITE, sub=GRAY_L, name=GRAPHITE, subname=GRAY_L,
        footer=GRAPHITE, logo1=GRAPHITE, logo2=GRAY_L, cap=GRAPHITE,
        accent=dict(box=YELLOW, text=GRAPHITE), accent_color=None,
        panel_fill=WHITE, panel_border=LINE_L,
        qr_dark="#23262B", qr_light="#FFFFFF",
    ),
    "yellowqr": dict(
        suf="_yellowqr", bg=WHITE, head=GRAPHITE, sub=GRAY_L, name=GRAPHITE, subname=GRAY_L,
        footer=GRAPHITE, logo1=GRAPHITE, logo2=GRAY_L, cap=GRAPHITE,
        accent=dict(box=YELLOW, text=GRAPHITE), accent_color=None,
        panel_fill=YELLOW, panel_border=None,          # белый фон, QR на корпоративной жёлтой плашке
        qr_dark="#23262B", qr_light="#FFC400",         # тёмные модули на жёлтом, светлые = фон плашки
    ),
}

def qr_image(url, dark, light):
    tmp = "qr_tmp.png"
    segno.make(url, error='h').save(tmp, scale=24, border=2, dark=dark, light=light)
    return Image.open(tmp).convert("RGB")

def build(p, t):
    img = Image.new("RGB", (W, H), t["bg"])
    d = ImageDraw.Draw(img)

    def center(y, text, fnt, fill):
        w = d.textlength(text, font=fnt)
        d.text(((W - w) / 2, y), text, font=fnt, fill=fill)

    # 1. Логотип
    y = SAFE + 4
    ics, cons = "ICS", " Consulting"
    fl = bold(44)
    wt = d.textlength(ics, font=fl) + d.textlength(cons, font=fl)
    x = (W - wt) / 2
    d.text((x, y), ics, font=fl, fill=t["logo1"])
    d.text((x + d.textlength(ics, font=fl), y), cons, font=fl, fill=t["logo2"])

    # 2. Хедлайн
    y += 108
    center(y, "Кто у вас", bold(80), t["head"])
    y += 84
    center(y, "скажет ИИ", bold(80), t["head"])
    y += 92
    if t["accent"]:
        y += 46
    stop = "«СТОП»?"
    fs = bold(116)
    if t["accent"]:
        tw = d.textlength(stop, font=fs)
        bx = round(9*MM); by = round(3*MM)
        x0 = (W - tw)/2 - bx; x1 = (W + tw)/2 + bx
        y0 = y - by; y1 = y + fs.size + by
        d.rounded_rectangle([x0, y0, x1, y1], radius=round(4*MM), fill=t["accent"]["box"])
        center(y, stop, fs, t["accent"]["text"])
    else:
        center(y, stop, fs, t["accent_color"])

    # 3. Подзаголовок
    y += 150 + (40 if t["accent"] else 0)
    center(y, "Сверь свой контур за 30 секунд", semi(37), t["sub"])

    # 4. QR (у каждой персоны — свой URL)
    y += 66
    qr_side = round(36 * MM)
    qr = qr_image(p["url"], t["qr_dark"], t["qr_light"]).resize((qr_side, qr_side), Image.NEAREST)
    pad = round(4 * MM)
    pw = ph = qr_side + 2*pad
    px = (W - pw)//2; py = y
    if t["panel_fill"] is not None:
        d.rounded_rectangle([px, py, px+pw, py+ph], radius=round(4*MM),
                            fill=t["panel_fill"], outline=t["panel_border"],
                            width=3 if t["panel_border"] else 0)
    img.paste(qr, (px+pad, py+pad))

    # 5. Подпись
    y = py + ph + 30
    center(y, "Наведи камеру телефона", semi(32), t["cap"])

    # 6. Имя
    y += 58
    center(y, p["name"], bold(38), t["name"])
    y += 46
    center(y, p["subname"], reg(25), t["subname"])

    # 7. Футер
    center(H - SAFE - 36, "ics-consulting.ru   ·   " + p["tg"], semi(29), t["footer"])

    out = "kontur-badge" + p["slug"] + "_90x120" + t["suf"] + "_v01"
    img.save(out + ".png", dpi=(DPI, DPI))
    img.convert("RGB").save(out + ".pdf", "PDF", resolution=DPI)
    print("OK:", out)

for pk, p in PERSONS.items():
    for tk, t in THEMES.items():
        build(p, t)
