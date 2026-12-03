# -*- coding: utf-8 -*-
"""Gera versões compactas dos diagramas de ER e de sequência para os slides."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets")
os.makedirs(OUT, exist_ok=True)

FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

NAVY = (11, 27, 43)
MUTED = (94, 113, 130)
BORDER = (221, 228, 233)
WHITE = (255, 255, 255)
TEAL = (16, 179, 163)
TEAL_SOFT = (228, 246, 243)
GRAY = (143, 165, 182)

W, H = 2400, 1400


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def card(d, x, y, w, h, text, size=52):
    d.rounded_rectangle([x, y, x + w, y + h], radius=20, fill=WHITE,
                        outline=BORDER, width=3)
    d.rounded_rectangle([x + 2, y + 2, x + w - 2, y + 16], radius=8, fill=TEAL)
    while size > 24:
        f = font(size, True)
        if d.textlength(text, font=f) <= w - 40:
            break
        size -= 2
    f = font(size, True)
    tw = d.textlength(text, font=f)
    d.text((x + (w - tw) / 2, y + (h - size * 1.3) / 2 + 10), text, font=f, fill=NAVY)


def arrow(d, p1, p2, color=GRAY, width=5, dash=False, head=18):
    x1, y1 = p1
    x2, y2 = p2
    if dash:
        n = max(2, int(math.dist(p1, p2) // 22))
        for i in range(n):
            a = i / n
            b = min(1, a + 0.55 / n)
            d.line([x1 + (x2 - x1) * a, y1 + (y2 - y1) * a,
                    x1 + (x2 - x1) * b, y1 + (y2 - y1) * b], fill=color, width=width)
    else:
        d.line([x1, y1, x2, y2], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    pts = [(x2, y2),
           (x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45)),
           (x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45))]
    d.polygon(pts, fill=color)


def edge_label(d, x, y, text, size=30):
    f = font(size)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x - tw / 2 - 10, y - size * 0.85, x + tw / 2 + 10, y + size * 0.45],
                        radius=6, fill=WHITE)
    d.text((x - tw / 2, y - size * 0.8), text, font=f, fill=MUTED)


def er_map(path, columns, edges):
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    CW, CH = 560, 180
    pos = {}
    for ci, col in enumerate(columns):
        x = 80 + ci * 780
        total = len(col) * 220
        y0 = (H - total) / 2 + 20
        for ri, name in enumerate(col):
            y = y0 + ri * 220
            card(d, x, y, CW, CH, name)
            pos[name] = (x, y, CW, CH)
    for a, b, lab, dash, t in edges:
        ax, ay, aw, ah = pos[a]
        bx, by, bw, bh = pos[b]
        if abs(bx - ax) < 10:
            p1 = (ax + aw / 2, ay + ah)
            p2 = (bx + bw / 2, by)
        elif bx < ax:
            p1 = (ax, ay + ah / 2)
            p2 = (bx + bw, by + bh / 2)
        else:
            p1 = (ax + aw, ay + ah / 2)
            p2 = (bx, by + bh / 2)
        arrow(d, p1, p2, dash=dash)
        lx = p1[0] + (p2[0] - p1[0]) * t
        ly = p1[1] + (p2[1] - p1[1]) * t
        if abs(bx - ax) < 10:
            edge_label(d, lx + 110, ly, lab)
        else:
            edge_label(d, lx, ly - 22, lab)
    xs = [p[0] for p in pos.values()] + [p[0] + p[2] for p in pos.values()]
    ys = [p[1] for p in pos.values()] + [p[1] + p[3] for p in pos.values()]
    im.crop((max(0, min(xs) - 140), max(0, min(ys) - 90),
             min(W, max(xs) + 140), min(H, max(ys) + 90))).save(path)


def sequence(path, actors, messages):
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    n = len(actors)
    bw, gap = 470, 110
    step = 165
    total = n * bw + (n - 1) * gap
    x0 = (W - total) / 2
    xs = []
    for i, name in enumerate(actors):
        x = x0 + i * (bw + gap)
        card(d, x, 50, bw, 130, name, size=54)
        xs.append(x + bw / 2)
        d.line([x + bw / 2, 190, x + bw / 2, 300 + step * (len(messages) - 1) + 80], fill=BORDER, width=3)
    y = 300
    for a, b, text, dash in messages:
        x1, x2 = xs[a], xs[b]
        arrow(d, (x1, y), (x2, y), dash=dash, width=6, head=22)
        edge_label(d, (x1 + x2) / 2, y - 16, text, size=36)
        y += step
    im.crop((max(0, x0 - 40), 20, min(W, x0 + total + 40), y - step + 110)).save(path)


# ---------------------------------------------------------------- ER caronas
er_map(
    os.path.join(OUT, "er-2.png"),
    [
        ["APP_USER", "VEHICLE"],
        ["RIDE", "RIDE_PASSENGER", "BAGGAGE"],
        ["PAYMENT", "DRIVER_PAYOUT", "COUPON"],
    ],
    [
        ("APP_USER", "RIDE", "publica", False, 0.45),
        ("APP_USER", "RIDE_PASSENGER", "reserva", True, 0.55),
        ("RIDE", "RIDE_PASSENGER", "assentos", False, 0.5),
        ("RIDE_PASSENGER", "BAGGAGE", "bagagem", False, 0.5),
        ("RIDE", "PAYMENT", "cobrança", False, 0.5),
        ("PAYMENT", "DRIVER_PAYOUT", "repasse", False, 0.5),
    ],
)

# ---------------------------------------------------------------- ER chat
er_map(
    os.path.join(OUT, "er-4.png"),
    [
        ["APP_USER", "MEMBER"],
        ["CONVERSATION", "MESSAGE", "ATTACHMENT"],
        ["S3_OBJECT"],
    ],
    [
        ("APP_USER", "MEMBER", "participa", False, 0.5),
        ("CONVERSATION", "MEMBER", "membros", False, 0.5),
        ("CONVERSATION", "MESSAGE", "mensagens", False, 0.5),
        ("MESSAGE", "ATTACHMENT", "anexos", False, 0.5),
        ("ATTACHMENT", "S3_OBJECT", "mídia", False, 0.5),
    ],
)

# ---------------------------------------------------------------- sequências
sequence(
    os.path.join(OUT, "seq-1.png"),
    ["Navegador", "BFF", "Keycloak", "API (Kong)"],
    [
        (0, 1, "login", False),
        (1, 0, "redireciona (PKCE)", True),
        (0, 2, "autentica", False),
        (2, 1, "JWT", True),
        (1, 3, "/api/me + JWT", False),
        (3, 0, "perfil", True),
    ],
)

sequence(
    os.path.join(OUT, "seq-3.png"),
    ["Passageiro", "Monólito", "Stripe", "Motorista"],
    [
        (0, 1, "reserva + bagagem", False),
        (1, 2, "cria pagamento", False),
        (2, 1, "confirmado", True),
        (1, 0, "reserva CONFIRMED", True),
        (1, 3, "notifica motorista", True),
    ],
)

sequence(
    os.path.join(OUT, "seq-5.png"),
    ["Remetente", "Monólito", "Motorista"],
    [
        (0, 1, "cria encomenda", False),
        (1, 2, "oferta no mural", False),
        (2, 1, "aceita", False),
        (1, 0, "código de coleta", True),
        (2, 1, "coleta e entrega", False),
    ],
)

sequence(
    os.path.join(OUT, "seq-8.png"),
    ["PWA", "Chat", "MongoDB", "RabbitMQ"],
    [
        (0, 1, "envia mensagem", False),
        (1, 2, "persiste", False),
        (1, 3, "message.created", False),
        (3, 0, "atualiza conversa", True),
    ],
)

print("diagramas gerados em", OUT)
