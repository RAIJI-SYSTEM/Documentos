# -*- coding: utf-8 -*-
"""Gera os diagramas simplificados de arquitetura usados nos slides."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "diagramas-simplificados")
os.makedirs(OUT, exist_ok=True)

FONT_REG = "/usr/share/fonts/truetype/inter-zorin-os/Inter-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/inter-zorin-os/Inter-Bold.ttf"

NAVY = (11, 27, 43)
INK = (21, 42, 62)
MUTED = (94, 113, 130)
BORDER = (221, 228, 233)
LIGHT = (244, 247, 249)
WHITE = (255, 255, 255)
TEAL = (16, 179, 163)
TEAL_DARK = (10, 124, 114)
TEAL_SOFT = (228, 246, 243)
AMBER = (240, 178, 62)
AMBER_SOFT = (253, 243, 223)
GRAY = (143, 165, 182)
GRAY_SOFT = (233, 238, 242)

W, H = 2400, 1400


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def wrap(draw, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=f) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def box(draw, x, y, w, h, title, sub=None, fill=WHITE, outline=BORDER,
        accent=TEAL, title_size=76, sub_size=52, title_color=NAVY,
        sub_color=MUTED, radius=22, accent_bar=True):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill,
                           outline=outline, width=3)
    if accent_bar:
        draw.rounded_rectangle([x + 2, y + 2, x + w - 2, y + 18], radius=8,
                               fill=accent)
    ft = font(title_size, True)
    fs = font(sub_size) if sub else None
    lines_t = wrap(draw, title, ft, w - 50)
    lines_s = wrap(draw, sub, fs, w - 50) if sub else []
    line_h_t = int(title_size * 1.15)
    line_h_s = int(sub_size * 1.2)
    total = len(lines_t) * line_h_t + (len(lines_s) * line_h_s + 12 if lines_s else 0)
    top = 24 if accent_bar else 0
    ty = y + top + (h - top - total) / 2
    for ln in lines_t:
        tw = draw.textlength(ln, font=ft)
        draw.text((x + (w - tw) / 2, ty), ln, font=ft, fill=title_color)
        ty += line_h_t
    if lines_s:
        ty += 10
        for ln in lines_s:
            tw = draw.textlength(ln, font=fs)
            draw.text((x + (w - tw) / 2, ty), ln, font=fs, fill=sub_color)
            ty += line_h_s


def arrow(draw, p1, p2, color=GRAY, width=6, dash=False):
    x1, y1 = p1
    x2, y2 = p2
    if dash:
        total = math.dist(p1, p2)
        n = max(2, int(total // 26))
        for i in range(n):
            a = i / n
            b = min(1, a + 0.55 / n)
            draw.line([x1 + (x2 - x1) * a, y1 + (y2 - y1) * a,
                       x1 + (x2 - x1) * b, y1 + (y2 - y1) * b], fill=color, width=width)
    else:
        draw.line([x1, y1, x2, y2], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 24
    pts = [(x2, y2),
           (x2 - size * math.cos(ang - 0.45), y2 - size * math.sin(ang - 0.45)),
           (x2 - size * math.cos(ang + 0.45), y2 - size * math.sin(ang + 0.45))]
    draw.polygon(pts, fill=color)


def label(draw, x, y, text, size=38, color=MUTED, anchor="mm"):
    draw.text((x, y), text, font=font(size), fill=color, anchor=anchor)


# ---------------------------------------------------------------- 1. visão geral
def visao_geral():
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)

    actors = ["Passageiro", "Motorista", "Empresa", "Administrador"]
    sub = ["busca e paga", "dirige e recebe", "contrata fretes", "administra"]
    aw, ah, gap = 430, 155, 60
    total = len(actors) * aw + (len(actors) - 1) * gap
    start = (W - total) // 2
    cx_raiji = W // 2
    for i, name in enumerate(actors):
        x = start + i * (aw + gap)
        box(d, x, 110, aw, ah, name, sub[i], fill=LIGHT, accent=GRAY, title_size=68, sub_size=44)
        arrow(d, (x + aw / 2, 110 + ah), (cx_raiji + (i - 1.5) * 170, 520), color=BORDER, width=5)

    box(d, 690, 520, 1020, 235, "Raiji", "caronas · encomendas · fretes",
        fill=NAVY, outline=NAVY, accent=TEAL, title_size=108, sub_size=58,
        title_color=WHITE, sub_color=(185, 202, 214))

    partners = [("Keycloak", "identidade"), ("Stripe", "pagamentos"), ("Mapbox", "mapas"),
                ("FCM", "notificações"), ("S3", "mídia")]
    pw, ph, pg = 380, 150, 60
    totalp = len(partners) * pw + (len(partners) - 1) * pg
    pstart = (W - totalp) // 2
    for i, (name, desc) in enumerate(partners):
        x = pstart + i * (pw + pg)
        box(d, x, 1090, pw, ph, name, desc, fill=LIGHT, accent=GRAY, title_size=64, sub_size=44)
        arrow(d, (cx_raiji + (i - 2) * 150, 755), (x + pw / 2, 1090), color=BORDER, width=5)

    im.save(os.path.join(OUT, "01-visao-geral.png"))


# ---------------------------------------------------------------- 2. containers
def containers():
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)

    box(d, 90, 600, 345, 185, "App / PWA", "navegador e Android", fill=LIGHT, title_size=56, sub_size=32)
    box(d, 500, 600, 340, 175, "BFF", "Next.js", fill=WHITE, title_size=74, sub_size=44)
    box(d, 930, 600, 250, 185, "Kong", "JWT e rotas", fill=TEAL_SOFT, title_size=60, sub_size=34)
    box(d, 1310, 340, 430, 185, "Monólito", "Java · 6 módulos", fill=WHITE, title_size=74, sub_size=44)
    box(d, 1310, 830, 430, 185, "Chat", "Bun · Fastify", fill=WHITE, title_size=74, sub_size=44)

    box(d, 1930, 190, 380, 145, "PostgreSQL", "dados do domínio", fill=LIGHT, accent=GRAY, title_size=62, sub_size=38)
    box(d, 1930, 450, 380, 145, "MongoDB", "conversas", fill=LIGHT, accent=GRAY, title_size=62, sub_size=38)
    box(d, 1930, 710, 380, 145, "RabbitMQ", "eventos", fill=AMBER_SOFT, accent=AMBER, title_size=62, sub_size=38)
    box(d, 1930, 970, 380, 145, "S3", "mídia", fill=LIGHT, accent=GRAY, title_size=62, sub_size=38)

    box(d, 900, 1050, 380, 160, "Keycloak", "identidade", fill=WHITE, accent=GRAY, title_size=64, sub_size=38)

    arrow(d, (420, 688), (500, 688))
    arrow(d, (840, 688), (930, 688))
    arrow(d, (1180, 660), (1310, 445))
    arrow(d, (1180, 715), (1310, 920))
    arrow(d, (1740, 430), (1930, 270))
    arrow(d, (1740, 920), (1930, 525))
    arrow(d, (1740, 500), (1930, 775))
    arrow(d, (1740, 980), (1930, 785))
    arrow(d, (1740, 1010), (1930, 1040), dash=True)
    arrow(d, (1090, 1050), (1090, 775), dash=True)

    label(d, 1850, 1040, "mídia", size=32)

    im.save(os.path.join(OUT, "02-containers.png"))


# ---------------------------------------------------------------- 3. componentes
def componentes():
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)

    box(d, 90, 600, 280, 165, "BFF", "sessão e rotas", fill=WHITE, title_size=52, sub_size=32)
    box(d, 430, 600, 200, 165, "Kong", "JWT", fill=TEAL_SOFT, title_size=52, sub_size=32)

    # monólito
    d.rounded_rectangle([700, 130, 1680, 1270], radius=30, fill=(250, 252, 253),
                        outline=BORDER, width=3)
    d.text((750, 170), "Monólito", font=font(58, True), fill=NAVY)
    mods = ["app", "common", "security", "users", "rides", "deliveries"]
    for i, name in enumerate(mods):
        col, row = i % 2, i // 2
        x = 750 + col * 450
        y = 280 + row * 300
        box(d, x, y, 400, 230, name, fill=WHITE, title_size=64, sub_size=0)

    # chat
    d.rounded_rectangle([1760, 300, 2320, 1080], radius=30, fill=(250, 252, 253),
                        outline=BORDER, width=3)
    d.text((1810, 340), "Chat", font=font(58, True), fill=NAVY)
    chat_mods = [("auth", "sessão"), ("messages", "mensagens"), ("attachments", "anexos")]
    for i, (name, sub) in enumerate(chat_mods):
        box(d, 1810, 430 + i * 190, 480, 150, name, sub, fill=WHITE, title_size=58, sub_size=38)

    box(d, 1760, 1140, 560, 130, "Keycloak", "eventos", fill=WHITE, accent=GRAY, title_size=56, sub_size=36)

    arrow(d, (370, 682), (430, 682))
    arrow(d, (630, 650), (750, 420))

    im.save(os.path.join(OUT, "03-componentes.png"))


# ---------------------------------------------------------------- 4. dados
def dados():
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)

    cards = [
        ("PostgreSQL", "caronas, reservas e bagagem\npagamentos, cupons e repasses\nempresas, fretes e entregas", TEAL, 110, 130),
        ("MongoDB", "conversas e grupos\nmensagens e anexos\nmembros e permissões", AMBER, 1230, 130),
        ("RabbitMQ", "eventos de usuário\neventos de carona\nDLQ e reprocessamento", TEAL, 110, 750),
        ("S3 / RustFS", "fotos e documentos\nanexos do chat\ncomprovantes", AMBER, 1230, 750),
    ]
    for name, body, accent, x, y in cards:
        w, h = 1060, 500
        d.rounded_rectangle([x, y, x + w, y + h], radius=30, fill=WHITE, outline=BORDER, width=3)
        d.rounded_rectangle([x + 2, y + 2, x + w - 2, y + 20], radius=10, fill=accent)
        d.text((x + 60, y + 50), name, font=font(78, True), fill=NAVY)
        yy = y + 165
        for ln in body.split("\n"):
            d.ellipse([x + 62, yy + 12, x + 80, yy + 30], fill=accent)
            d.text((x + 105, yy), ln, font=font(56), fill=INK)
            yy += 90

    im.save(os.path.join(OUT, "04-dados.png"))


if __name__ == "__main__":
    visao_geral()
    containers()
    componentes()
    dados()
    print("Diagramas gerados em", OUT)
