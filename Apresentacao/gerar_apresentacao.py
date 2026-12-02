# -*- coding: utf-8 -*-
"""Gera a apresentação do projeto Raiji (16:9) a partir dos documentos consolidados."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.oxml.ns import qn
from lxml import etree
import os
import itertools
from PIL import Image as PILImage

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- design system
FONT = "Inter"

NAVY      = RGBColor(0x0B, 0x1B, 0x2B)
INK       = RGBColor(0x15, 0x2A, 0x3E)
MUTED     = RGBColor(0x5E, 0x71, 0x82)
BORDER    = RGBColor(0xDD, 0xE4, 0xE9)
LIGHT     = RGBColor(0xF4, 0xF7, 0xF9)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
TEAL      = RGBColor(0x10, 0xB3, 0xA3)
TEAL_DARK = RGBColor(0x0A, 0x7C, 0x72)
TEAL_SOFT = RGBColor(0xE4, 0xF6, 0xF3)
AMBER     = RGBColor(0xF0, 0xB2, 0x3E)
AMBER_SOFT= RGBColor(0xFD, 0xF3, 0xDF)
RED       = RGBColor(0xD9, 0x53, 0x3F)
RED_SOFT  = RGBColor(0xFB, 0xEA, 0xE6)
LIME      = RGBColor(0xC9, 0xF2, 0x6B)

W, H = 13.333, 7.5
FOOTER_Y = 7.05

prs = Presentation()
prs.slide_width = Inches(W)
prs.slide_height = Inches(H)
_slide_numbers = itertools.count(2)  # slide 1 é a capa, criada manualmente

# ---------------------------------------------------------------- helpers

def _set_text(tf, runs, size, color, bold=False, align=PP_ALIGN.LEFT,
              line_spacing=1.15, space_after=0, font=FONT, italic=False):
    """runs: str or list of (text, dict) tuples."""
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after)
    if isinstance(runs, str):
        runs = [(runs, {})]
    for text, opts in runs:
        r = p.add_run()
        r.text = text
        r.font.name = opts.get("font", font)
        r.font.size = Pt(opts.get("size", size))
        r.font.bold = opts.get("bold", bold)
        r.font.italic = opts.get("italic", italic)
        r.font.color.rgb = opts.get("color", color)
    return p


def add_text(slide, x, y, w, h, runs, size=14, color=INK, bold=False,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.15,
             margins=(0, 0, 0, 0), space_after=0, italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left, tf.margin_right, tf.margin_top, tf.margin_bottom = [Inches(m) for m in margins]
    tf.vertical_anchor = anchor
    _set_text(tf, runs, size, color, bold=bold, align=align,
              line_spacing=line_spacing, space_after=space_after, italic=italic)
    return tb


def add_bullets(slide, x, y, w, h, items, size=13.5, color=INK, bullet_color=TEAL,
                line_spacing=1.22, space_after=9, bullet="▸ ", lead_color=NAVY):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    first = True
    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            lead, rest = item
        else:
            lead, rest = None, item
        r = p.add_run(); r.text = bullet
        r.font.name = FONT; r.font.size = Pt(size); r.font.bold = True
        r.font.color.rgb = bullet_color
        if lead:
            r = p.add_run(); r.text = lead
            r.font.name = FONT; r.font.size = Pt(size); r.font.bold = True
            r.font.color.rgb = lead_color
        r = p.add_run(); r.text = rest
        r.font.name = FONT; r.font.size = Pt(size); r.font.color.rgb = color
    return tb


def shape(slide, kind, x, y, w, h, fill=None, line=None, line_w=0.75,
          radius=None, dash=None, shadow=False):
    s = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(line_w)
        if dash is not None:
            s.line.dash_style = dash
    if radius is not None and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if not shadow:
        s.shadow.inherit = False
    style = s._element.find(qn("p:style"))
    if style is not None:
        s._element.remove(style)
    s.text_frame.word_wrap = True
    s.text_frame.margin_left = s.text_frame.margin_right = 0
    s.text_frame.margin_top = s.text_frame.margin_bottom = 0
    s.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    return s


def shape_text(s, runs, size=12, color=INK, bold=False, align=PP_ALIGN.CENTER,
               line_spacing=1.05):
    _set_text(s.text_frame, runs, size, color, bold=bold, align=align,
              line_spacing=line_spacing)


def card(slide, x, y, w, h, fill=WHITE, line=BORDER, radius=0.055):
    return shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
                 fill=fill, line=line, radius=radius)


def arrow(slide, x1, y1, x2, y2, color=RGBColor(0xA9, 0xB8, 0xC3), width=1.25,
          dash=None):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                   Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(width)
    if dash is not None:
        c.line.dash_style = dash
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle"); tail.set("w", "med"); tail.set("len", "med")
    return c


def label(slide, x, y, w, h, text, size=9, color=MUTED, bold=False,
          align=PP_ALIGN.CENTER):
    return add_text(slide, x, y, w, h, text, size=size, color=color, bold=bold,
                    align=align, anchor=MSO_ANCHOR.MIDDLE)


def new_slide(kicker, title, subtitle=None, number=None, dark=False):
    if number is None:
        number = next(_slide_numbers)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = shape(slide, MSO_SHAPE.RECTANGLE, 0, 0, W, H,
               fill=(NAVY if dark else WHITE), line=None)
    bg.shadow.inherit = False
    if not dark:
        add_text(slide, 0.62, 0.46, 10.5, 0.26, kicker.upper(), size=11,
                 color=TEAL_DARK, bold=True)
        add_text(slide, 0.62, 0.74, 12.0, 0.68, title, size=34, color=NAVY,
                 bold=True, line_spacing=1.0)
        shape(slide, MSO_SHAPE.RECTANGLE, 0.64, 1.46, 0.7, 0.06,
              fill=TEAL, line=None)
        if subtitle:
            add_text(slide, 0.62, 1.6, 12.0, 0.3, subtitle, size=17, color=MUTED)
        # footer
        shape(slide, MSO_SHAPE.RECTANGLE, 0.62, FOOTER_Y, 12.09, 0.008,
              fill=BORDER, line=None)
        add_text(slide, 0.62, 7.14, 8.0, 0.22, "Projeto Integrador · Raiji",
                 size=10, color=MUTED)
        if number is not None:
            add_text(slide, 11.7, 7.14, 1.0, 0.22, f"{number:02d}", size=10,
                     color=MUTED, align=PP_ALIGN.RIGHT)
    else:
        add_text(slide, 0.62, 0.46, 10.5, 0.26, kicker.upper(), size=11,
                 color=TEAL, bold=True)
        if number is not None:
            add_text(slide, 11.7, 7.14, 1.0, 0.22, f"{number:02d}", size=10,
                     color=RGBColor(0x6E, 0x84, 0x96), align=PP_ALIGN.RIGHT)
    return slide


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def kpi(slide, x, y, w, h, value, lab, sub=None, accent=TEAL, fill=WHITE,
        vsize=40, compact=False):
    card(slide, x, y, w, h, fill=fill)
    shape(slide, MSO_SHAPE.RECTANGLE, x, y + 0.14, 0.05, h - 0.28,
          fill=accent, line=None)
    add_text(slide, x + 0.22, y + (0.06 if compact else 0.12), w - 0.35, 0.6, value,
             size=vsize, color=NAVY, bold=True, line_spacing=1.0)
    add_text(slide, x + 0.22, y + (0.52 if compact else 0.74), w - 0.35, 0.26,
             lab.upper(), size=15, color=MUTED, bold=True)
    if sub:
        add_text(slide, x + 0.22, y + (0.76 if compact else 1.0), w - 0.35, 0.3, sub,
                 size=15, color=TEAL_DARK)


def table(slide, x, y, w, col_widths, rows, row_h=0.42, header=True,
          font=10.5, header_fill=NAVY, header_color=WHITE, zebra=True,
          first_col_bold=False, cell_colors=None):
    nrows, ncols = len(rows), len(rows[0])
    total_w = sum(col_widths)
    scale = w / total_w
    cols = [cw * scale for cw in col_widths]
    gt = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w),
                                Inches(row_h * nrows))
    tbl = gt.table
    tbl.first_row = header
    tbl.horz_banding = False
    tbl.vert_banding = False
    for i, cw in enumerate(cols):
        tbl.columns[i].width = Inches(cw)
    for r in range(nrows):
        tbl.rows[r].height = Inches(row_h)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            is_head = header and r == 0
            fill = header_fill if is_head else (WHITE if (r % 2 == 1 or not zebra) else LIGHT)
            cell.fill.solid(); cell.fill.fore_color.rgb = fill
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run(); run.text = str(val)
            run.font.name = FONT
            run.font.size = Pt(font if not is_head else font - 0.5)
            run.font.bold = is_head or (first_col_bold and c == 0)
            run.font.color.rgb = header_color if is_head else INK
            if not is_head and cell_colors:
                cc = cell_colors.get((r, c))
                if cc:
                    run.font.color.rgb = cc
    return gt


def chip(slide, x, y, w, h, text, fill=LIGHT, color=INK, size=10, bold=False,
         line=None):
    s = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill=fill,
              line=line, radius=0.5)
    shape_text(s, text, size=size, color=color, bold=bold)
    return s


def style_chart(chart, label_size=10.5):
    chart.font.name = FONT
    chart.font.size = Pt(label_size)
    chart.font.color.rgb = INK


def test_slide(kicker, title, subtitle, kpis, columns, rows, bullets, proof,
               widths=None, proof_color=TEAL_SOFT):
    s = new_slide(kicker, title, subtitle)
    for i, (v, l, sub) in enumerate(kpis):
        kpi(s, 0.62 + i * 3.09, 1.95, 2.92, 1.2, v, l, sub, vsize=30, compact=True)
    nrows = len(rows) + 1
    row_h = min(0.78, 2.55 / nrows)
    if widths is None:
        widths = {2: [4.0, 6.0], 3: [2.2, 4.6, 5.2],
                  4: [2.4, 2.6, 2.6, 2.6]}.get(len(columns), [1] * len(columns))
    table(s, 0.62, 3.35, 12.09, widths, [columns] + rows, row_h=row_h, font=17)
    card(s, 0.62, 6.05, 12.09, 0.75, fill=proof_color,
         line=(RGBColor(0xC8, 0xE9, 0xE3) if proof_color == TEAL_SOFT else RGBColor(0xF0, 0xDA, 0xB4)))
    add_text(s, 0.85, 6.15, 11.65, 0.55,
             [("O que prova:  ", {"bold": True, "size": 17,
                                 "color": (TEAL_DARK if proof_color == TEAL_SOFT else RGBColor(0x9A, 0x6B, 0x12))}),
              (proof, {"size": 17, "color": INK})], line_spacing=1.2)
    return s

def diagram_slide(kicker, title, subtitle, image_name, bullets, note=None,
                  panel_title="O QUE O DIAGRAMA MOSTRA"):
    s = new_slide(kicker, title, subtitle)
    path = os.path.normpath(os.path.join(BASE_DIR, "assets", image_name))
    iw, ih = PILImage.open(path).size
    ar = iw / ih
    ax, ay, aw, ah = 0.62, 1.95, 7.55, 4.6
    if ar > aw / ah:
        w = aw; h = aw / ar
    else:
        h = ah; w = ah * ar
    if ar < 0.95:
        x = 0.8
        y = ay + (ah - h) / 2
        px = x + w + 0.5
        pw = 12.7 - px
    elif ar < 1.25:
        x = ax + (aw - w) / 2
        y = ay + (ah - h) / 2
        px = x + w + 0.4
        pw = 12.7 - px
    else:
        x = ax + (aw - w) / 2
        y = ay + (ah - h) / 2
        px, pw = 8.45, 4.25
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x - 0.07, y - 0.07, w + 0.14, h + 0.14,
          fill=WHITE, line=BORDER, radius=0.02)
    s.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    add_text(s, px, 1.95, pw, 0.28, panel_title, size=12, color=MUTED, bold=True)
    add_bullets(s, px, 2.3, pw, 3.55, bullets, size=17, space_after=12)
    if note:
        add_text(s, px, 6.32, pw, 0.35, note, size=12, color=MUTED, italic=True)
    return s


# ================================================================ 01 · CAPA
s = prs.slides.add_slide(prs.slide_layouts[6])
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, W, H, fill=NAVY, line=None)
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.12, H, fill=TEAL, line=None)
for cx, cy, d, alpha in [(11.3, 1.0, 3.6, 10), (12.2, 5.6, 2.6, 8), (10.4, 6.7, 1.8, 7)]:
    c = shape(s, MSO_SHAPE.OVAL, cx, cy, d, d, fill=TEAL, line=None)
    srgb = c.fill.fore_color._xFill.find(qn("a:srgbClr"))
    a = etree.SubElement(srgb, qn("a:alpha")); a.set("val", str(alpha * 1000))

add_text(s, 0.95, 1.0, 8.5, 0.3, "PROJETO INTEGRADOR · 2026", size=12, color=TEAL, bold=True)
add_text(s, 0.92, 1.45, 8.0, 1.5, "Raiji", size=86, color=WHITE, bold=True, line_spacing=0.9)
add_text(s, 0.95, 3.0, 9.0, 0.6, "Mobilidade e entregas no mesmo caminho",
         size=30, color=RGBColor(0xDA, 0xE6, 0xEE), line_spacing=1.1)
shape(s, MSO_SHAPE.RECTANGLE, 0.97, 3.85, 1.1, 0.06, fill=LIME, line=None)
add_text(s, 0.95, 4.1, 8.4, 1.0,
         "Uma plataforma que conecta quem viaja com quem precisa enviar — "
         "com preço justo e confiança de ponta a ponta.",
         size=18, color=RGBColor(0xA9, 0xBC, 0xCB), line_spacing=1.4)

shape(s, MSO_SHAPE.RECTANGLE, 0.97, 5.55, 1.1, 0.05, fill=TEAL, line=None)
add_text(s, 0.95, 5.7, 4.0, 0.3, "EQUIPE", size=12, color=TEAL, bold=True)
add_text(s, 0.95, 6.05, 11.5, 0.55, "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme",
         size=28, color=WHITE, bold=True)
notes(s, "Abertura. O Raiji parte de uma ideia simples: o carro já vai. Se ele leva pessoas e também encomendas, "
         "o trajeto rende mais para todo mundo. A apresentação mostra o problema, a proposta, como funciona e o que já está pronto.")

# ================================================================ 02 · AGENDA
s = new_slide("Agenda", "O que vamos apresentar")
items = [
    ("01", "O problema", "Por que ainda é caro e desorganizado"),
    ("02", "A proposta", "Pessoas e carga no mesmo caminho"),
    ("03", "O produto", "Como funciona e por que é diferente"),
    ("04", "O que já funciona", "Produto, confiança e testes"),
]
for i, (num, title, desc) in enumerate(items):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.15
    y = 1.85 + row * 1.75
    card(s, x, y, 5.9, 1.5)
    add_text(s, x + 0.25, y + 0.3, 0.8, 0.45, num, size=26, color=TEAL, bold=True)
    add_text(s, x + 1.05, y + 0.22, 4.6, 0.4, title, size=24, color=NAVY, bold=True)
    add_text(s, x + 1.05, y + 0.78, 4.6, 0.55, desc, size=17, color=MUTED, line_spacing=1.2)

card(s, 0.62, 5.45, 12.09, 0.95, fill=NAVY, line=None)
add_text(s, 0.9, 5.6, 0.8, 0.45, "05", size=26, color=TEAL, bold=True)
add_text(s, 1.7, 5.58, 8.0, 0.4, "Perguntas", size=24, color=WHITE, bold=True)
add_text(s, 1.7, 6.0, 8.0, 0.3, "O espaço para a banca", size=17, color=RGBColor(0xB9, 0xCA, 0xD6))
notes(s, "Quatro blocos e as perguntas. A primeira metade explica a proposta; a segunda mostra o que já funciona.")

# ================================================================ 03 · PROBLEMA
s = new_slide("01 · O problema", "Todo dia, muita coisa viaja sem organização",
              "Pessoas e encomendas seguem caminhos separados — e caro.")
problemas = [
    ("Assento vazio", "O carro vai, mas o custo fica com uma pessoa."),
    ("Carona informal", "Sem informação de bagagem, motorista ou trajeto."),
    ("Encomenda cara", "Enviar um pacote pequeno custa como um grande."),
    ("Carga sem controle", "Pacotes viajam sem registro nem confirmação."),
]
for i, (name, desc) in enumerate(problemas):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.15
    y = 1.9 + row * 1.75
    card(s, x, y, 5.9, 1.55)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.2, 0.06, 1.15, fill=RED, line=None)
    add_text(s, x + 0.28, y + 0.2, 5.2, 0.4, name, size=21, color=NAVY, bold=True)
    add_text(s, x + 0.28, y + 0.7, 5.2, 0.65, desc, size=17, color=MUTED, line_spacing=1.2)

card(s, 0.62, 5.5, 12.09, 0.9, fill=NAVY, line=None)
add_text(s, 0.9, 5.5, 11.6, 0.9,
         [("A oportunidade: ", {"bold": True, "size": 21, "color": TEAL}),
          ("o veículo já vai. Falta organizar quem vai junto e o que vai junto.", {"size": 21, "color": WHITE})],
         line_spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "O problema não é falta de carro nem de gente querendo enviar. É falta de organização. O carro já sai, "
         "o assento vai vazio e a encomenda continua cara.")

# ================================================================ 04 · PROPOSTA
s = new_slide("02 · A proposta", "A proposta: usar o caminho que já existe",
              "O Raiji conecta passageiros, motoristas, remetentes e empresas no mesmo trajeto.")
pilares = [
    ("01", "Aproveitar a viagem", "Assento vazio vira carona; espaço vazio vira entrega."),
    ("02", "Gerar renda", "O motorista divide custos e ganha com entregas."),
    ("03", "Criar confiança", "Identidade, pagamento e código de entrega."),
]
for i, (num, name, desc) in enumerate(pilares):
    x = 0.62 + i * 4.06
    card(s, x, 1.9, 3.88, 2.45)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.9, 3.88, 0.07, fill=(AMBER if i == 2 else TEAL), line=None)
    add_text(s, x + 0.24, 2.1, 0.6, 0.35, num, size=17, color=TEAL, bold=True)
    add_text(s, x + 0.24, 2.45, 3.4, 0.4, name, size=21, color=NAVY, bold=True)
    add_text(s, x + 0.24, 3.0, 3.4, 1.1, desc, size=17, color=MUTED, line_spacing=1.35)

card(s, 0.62, 4.65, 12.09, 1.0, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 0.9, 4.65, 11.6, 1.0,
         [("Em uma frase:  ", {"bold": True, "color": TEAL_DARK, "size": 21}),
          ("o caminho já existe — o Raiji organiza quem vai junto e o que vai junto.", {"size": 21, "color": INK})],
         line_spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "A proposta tem três partes: aproveitar a viagem, gerar renda e criar confiança. Sem confiança, as outras duas não escalam.")

# ================================================================ 05 · PÚBLICOS
s = new_slide("02 · Para quem", "Para quem o Raiji faz sentido",
              "Quatro necessidades diferentes, um mesmo produto.")
personas = [
    ("Passageiro", "“Quero gastar menos.”", "Buscar carona, reservar e dividir o custo.", "Custo dividido."),
    ("Motorista", "“Quero ganhar no trajeto.”", "Publicar a viagem e aceitar passageiros e entregas.", "Renda extra."),
    ("Remetente", "“Quero enviar barato.”", "Publicar a encomenda e confirmar a entrega.", "Envio barato."),
    ("Empresa", "“Quero entregar sem frota.”", "Publicar fretes e acompanhar pela equipe.", "Entrega sem frota."),
]
for i, (name, quote, desc, ganho) in enumerate(personas):
    x = 0.62 + i * 3.09
    card(s, x, 1.9, 2.92, 3.6)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.9, 2.92, 0.07, fill=(AMBER if i >= 2 else TEAL), line=None)
    add_text(s, x + 0.2, 2.1, 2.5, 0.35, name, size=21, color=NAVY, bold=True)
    add_text(s, x + 0.2, 2.55, 2.5, 0.75, quote, size=21, color=(RGBColor(0x9A, 0x6B, 0x12) if i >= 2 else TEAL_DARK),
             bold=True, line_spacing=1.1)
    add_text(s, x + 0.2, 3.4, 2.5, 0.95, desc, size=17, color=MUTED, line_spacing=1.25)
    add_text(s, x + 0.2, 4.6, 2.5, 0.6, ganho, size=17, color=(RGBColor(0x9A, 0x6B, 0x12) if i >= 2 else TEAL_DARK), bold=True)

card(s, 0.62, 5.75, 12.09, 0.7, fill=LIGHT)
add_text(s, 0.85, 5.75, 11.6, 0.7,
         "Um produto, quatro necessidades. O que muda é o que vai junto.",
         size=17, color=NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Cada público tem uma frase que resume o que quer. O produto é o mesmo; o objeto transportado é que muda.")

# ================================================================ 06 · COMO FUNCIONA
s = new_slide("03 · Como funciona", "Como funciona, do começo ao fim",
              "Cinco passos simples — para quem viaja, para quem envia e para quem dirige.")
etapas = [
    ("01", "Encontrar", "Motorista publica a rota; passageiro busca; remetente vê a região.", "Caminho claro"),
    ("02", "Combinar", "Reserva do assento ou encomenda; bagagem e espaço combinados.", "Sem surpresa"),
    ("03", "Pagar", "Valor calculado pela plataforma; cupom e devolução pelo app.", "Preço registrado"),
    ("04", "Executar", "Carona começa e termina no app; entrega com código e palavra-chave.", "Confirmação"),
    ("05", "Fechar", "Avaliação, histórico, repasse e recompensas.", "Tudo registrado"),
]
for i, (num, name, desc, garantia) in enumerate(etapas):
    y = 1.85 + i * 0.95
    shape(s, MSO_SHAPE.RECTANGLE, 0.62, y + 0.15, 0.05, 0.65, fill=(AMBER if i == 4 else TEAL), line=None)
    add_text(s, 0.85, y + 0.2, 0.7, 0.4, num, size=21, color=TEAL, bold=True)
    add_text(s, 1.6, y + 0.18, 2.2, 0.4, name, size=21, color=NAVY, bold=True)
    add_text(s, 3.85, y + 0.16, 6.3, 0.7, desc, size=17, color=MUTED, line_spacing=1.2)
    add_text(s, 10.35, y + 0.18, 2.3, 0.4, garantia, size=17, color=TEAL_DARK, bold=True, align=PP_ALIGN.RIGHT)

add_text(s, 0.62, 6.55, 12.09, 0.3,
         "Do primeiro clique ao repasse, a mesma jornada — para uma pessoa, uma encomenda ou uma empresa.",
         size=17, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
notes(s, "Cinco passos: encontrar, combinar, pagar, executar e fechar. A mesma sequência serve para carona, encomenda e frete.")

# ================================================================ 07 · NA PRÁTICA
s = new_slide("03 · Na prática", "Três histórias que acontecem todo dia",
              "A mesma plataforma, três intenções diferentes.")
cenarios = [
    ("CARONA URBANA", "Ana, passageira", TEAL,
     "Volta do trabalho e encontra carona para o mesmo bairro. Divide o custo e combina o ponto pelo chat.",
     "Menos gasto; assento aproveitado."),
    ("ENCOMENDA", "Carlos, remetente", AMBER,
     "Precisa enviar um pacote. Publica na região e um motorista que já vai para o destino leva.",
     "Envio barato e confirmado."),
    ("FRETE PJ", "Empresa, CNPJ", RGBColor(0x4C, 0x7F, 0xD9),
     "Precisa levar uma carga. Publica o frete, acompanha pela equipe e recebe o comprovante.",
     "Entrega sem frota própria."),
]
for i, (tag, persona, accent, historia, resultado) in enumerate(cenarios):
    x = 0.62 + i * 4.06
    card(s, x, 1.9, 3.88, 4.0)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.9, 3.88, 0.07, fill=accent, line=None)
    add_text(s, x + 0.24, 2.08, 3.4, 0.28, tag, size=12,
             color=(RGBColor(0x9A, 0x6B, 0x12) if i == 1 else accent), bold=True)
    add_text(s, x + 0.24, 2.4, 3.4, 0.35, persona, size=21, color=NAVY, bold=True)
    add_text(s, x + 0.24, 2.9, 3.4, 1.7, historia, size=17, color=INK, line_spacing=1.3)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.24, 4.75, 3.35, 0.015, fill=BORDER, line=None)
    add_text(s, x + 0.24, 4.9, 3.4, 0.8,
             [("Resultado: ", {"bold": True, "size": 17,
                               "color": (RGBColor(0x9A, 0x6B, 0x12) if i == 1 else TEAL_DARK)}),
              (resultado, {"size": 17, "color": MUTED})], line_spacing=1.2)

add_text(s, 0.62, 6.25, 12.09, 0.3,
         "Exemplos ilustrativos baseados nas histórias e casos de uso do projeto.",
         size=14, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "Três histórias: Ana usa o assento de um carro que já ia para o bairro dela; Carlos usa o mesmo caminho para "
         "enviar um pacote; a empresa usa para levar uma carga.")

# ================================================================ 08 · DIFERENCIAIS
s = new_slide("03 · Diferenciais", "Por que o Raiji é diferente",
              "O diferencial nasce de olhar para pessoas e carga como parte do mesmo caminho.")
shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, 1.95, 5.55, 0.65, fill=LIGHT, line=BORDER, radius=0.08)
add_text(s, 0.85, 2.08, 5.1, 0.3, "APP DE CARONA COMUM", size=17, color=MUTED, bold=True)
shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.78, 1.95, 5.93, 0.65, fill=NAVY, line=None, radius=0.08)
add_text(s, 7.01, 2.08, 5.5, 0.3, "RAIJI", size=17, color=TEAL, bold=True)

comparativo = [
    ("Leva passageiros", "Leva passageiros e encomendas"),
    ("Conta assentos", "Conta assentos e carga"),
    ("Acerto fora do app", "Pagamento e código no app"),
    ("Ganho da corrida", "Corrida, entrega e frete"),
]
for i, (comum, raiji) in enumerate(comparativo):
    y = 2.85 + i * 0.85
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, y, 5.55, 0.72, fill=WHITE, line=BORDER, radius=0.1)
    add_text(s, 0.85, y + 0.18, 5.05, 0.5, comum, size=17, color=MUTED)
    arrow(s, 6.22, y + 0.39, 6.72, y + 0.39, color=TEAL, width=1.8)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.78, y, 5.93, 0.72, fill=TEAL_SOFT,
          line=RGBColor(0xC8, 0xE9, 0xE3), radius=0.1)
    add_text(s, 7.01, y + 0.18, 5.45, 0.5, raiji, size=17, color=NAVY, bold=True)

add_text(s, 0.62, 6.48, 12.09, 0.35,
         "Não é mais um app de corrida: é uma forma de aproveitar o caminho inteiro.",
         size=17, color=TEAL_DARK, bold=True, align=PP_ALIGN.CENTER)
notes(s, "A comparação é com a categoria: um app de carona comum leva pessoas e para por aí. O Raiji leva pessoas e carga.")

# ================================================================ 09 · CONFIANÇA
s = new_slide("03 · Confiança", "Confiança não é promessa: é regra",
              "Cada parte da proposta tem uma garantia simples de entender e de cobrar.")
garantias = [
    ("Preço justo", "O valor é calculado pela plataforma; o app não inventa preço."),
    ("Lugar garantido", "Assentos, bagagem e carga são combinados antes."),
    ("Entrega confirmada", "Código e palavra-chave; os dois lados confirmam."),
    ("Privacidade", "Conversas separadas, arquivos limitados e acesso que expira."),
]
for i, (name, desc) in enumerate(garantias):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.15
    y = 1.9 + row * 1.75
    card(s, x, y, 5.9, 1.55)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.2, 0.06, 1.15, fill=(AMBER if i >= 2 else TEAL), line=None)
    add_text(s, x + 0.28, y + 0.2, 5.2, 0.4, name, size=21, color=NAVY, bold=True)
    add_text(s, x + 0.28, y + 0.7, 5.2, 0.65, desc, size=17, color=MUTED, line_spacing=1.2)

card(s, 0.62, 5.55, 12.09, 0.8, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 0.85, 5.55, 11.6, 0.8,
         [("Regra, não promessa:  ", {"bold": True, "color": TEAL_DARK, "size": 17}),
          ("o passageiro confia no preço, o motorista no repasse e a empresa na entrega.", {"size": 17, "color": INK})],
         line_spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Confiança em quatro lugares: preço, lugar, entrega e privacidade. Não é marketing; é regra do produto.")

# ================================================================ 10 · O QUE JÁ FUNCIONA
s = new_slide("04 · O que já funciona", "O que já está funcionando",
              "O produto foi construído, conectado e testado de ponta a ponta.")
blocos = [
    ("Caronas", "Publicar, buscar, reservar, aceitar e finalizar."),
    ("Entregas", "Encomenda na carona, pedidos da região e frete PJ."),
    ("Conversa", "Chat direto, grupo da carona, arquivos e notificações."),
    ("Dinheiro", "Pagamento, cupom, estorno e repasse ao motorista."),
]
for i, (name, desc) in enumerate(blocos):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.15
    y = 1.9 + row * 1.75
    card(s, x, y, 5.9, 1.5)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.2, 0.06, 1.1, fill=(AMBER if i % 2 else TEAL), line=None)
    add_text(s, x + 0.28, y + 0.2, 5.2, 0.4, name, size=21, color=NAVY, bold=True)
    add_text(s, x + 0.28, y + 0.7, 5.2, 0.6, desc, size=17, color=MUTED, line_spacing=1.2)

card(s, 0.62, 5.45, 12.09, 0.9, fill=LIGHT)
add_text(s, 0.85, 5.45, 11.6, 0.9,
         [("No navegador e no celular (Android):  ", {"bold": True, "size": 17, "color": NAVY}),
          ("login, perfil, histórico e painel administrativo.", {"size": 17, "color": MUTED})],
         line_spacing=1.2, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "O que já funciona: caronas, entregas, conversa e dinheiro. Não são telas soltas: uma reserva gera conversa, "
         "pagamento e aviso.")

# ================================================================ 12 · C4 CONTEXTO
diagram_slide(
    "Anexo · C4", "C4 — Contexto: quem usa e com o que se conecta",
    "A fronteira do sistema: quatro atores e os parceiros externos.",
    "c4-1.png",
    [
        ("4 atores", " — passageiro, motorista, empresa e admin."),
        ("Parceiros", " — Keycloak, Stripe, Mapbox, FCM e outros."),
        ("Mídia", " — S3 guarda anexos e documentos."),
    ],
    note="Diagrama completo: amplie no PDF.",
)

# ================================================================ 13 · C4 CONTAINERS
diagram_slide(
    "Anexo · C4", "C4 — Containers: a divisão em serviços",
    "Clientes, entrada única, serviços e dados — cada um com seu papel.",
    "c4-2.png",
    [
        ("Cliente", " — PWA/Android → BFF → Kong."),
        ("Serviços", " — monólito Java + chat Bun."),
        ("Dados", " — Postgres, Mongo, RabbitMQ, S3 e Keycloak."),
    ],
    note="Diagrama completo: amplie no PDF ou no draw.io.",
)

# ================================================================ 14 · C4 COMPONENTES
diagram_slide(
    "Anexo · C4", "C4 — Componentes: os módulos por dentro",
    "O que existe dentro do monólito, do chat e do BFF.",
    "c4-3.png",
    [
        ("6 módulos", " no monólito: app, users, rides, deliveries e mais."),
        ("Chat", " — rotas, serviços, repositórios e eventos."),
        ("BFF e listener", " — interface e eventos do Keycloak."),
    ],
    note="Diagrama completo: amplie no PDF ou no draw.io.",
)

# ================================================================ 15 · C4 CÓDIGO
diagram_slide(
    "Anexo · C4", "C4 — Código: os agregados do domínio",
    "Como as regras de carona, entrega e dinheiro se organizam.",
    "c4-4.png",
    [
        ("Caronas", " — carona, reserva, bagagem e estados."),
        ("Entregas", " — encomenda, mural, frete e códigos."),
        ("Dinheiro", " — pagamento, cupom e repasse."),
    ],
)

# ================================================================ 16 · ER CARONAS
diagram_slide(
    "Anexo · Dados", "ER — Caronas, reservas e dinheiro",
    "As entidades que sustentam a jornada principal.",
    "er-2.png",
    [
        ("22 tabelas", " no PostgreSQL com PostGIS."),
        ("RIDE, RIDE_PASSENGER e BAGGAGE", " — carona, assento e bagagem."),
        ("PAYMENT, COUPON e DRIVER_PAYOUT", " — cobrança, desconto e repasse."),
    ],
    note="Modelo completo e ER de empresas/entregas no anexo de dados.",
)

# ================================================================ 17 · ER CHAT
diagram_slide(
    "Anexo · Dados", "ER — Chat, identidade e arquivos",
    "Conversas no MongoDB, identidade no Keycloak e mídia no S3.",
    "er-4.png",
    [
        ("6 coleções", " no MongoDB para conversas."),
        ("Conversa, membro, mensagem e anexo", " — o núcleo do chat."),
        ("Keycloak e S3", " — identidade e mídia."),
    ],
    note="O ER de empresas/entregas está no modelo completo.",
)

# ================================================================ 18 · SEQ LOGIN
diagram_slide(
    "Anexo · Sequência", "Sequência — Login OIDC com PKCE",
    "Como a identidade é delegada e validada sem expor a senha.",
    "seq-1.png",
    [
        ("Navegador → Keycloak", " com PKCE."),
        ("Token JWT", " validado no BFF e no Kong."),
        ("Sessão, refresh e logout", " sem expor a senha."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 19 · SEQ RESERVA
diagram_slide(
    "Anexo · Sequência", "Sequência — Reserva, aceite e pagamento",
    "O caminho do pedido até o dinheiro confirmado.",
    "seq-3.png",
    [
        ("Passageiro", " reserva com bagagem e trecho."),
        ("Motorista", " aceita e a capacidade é conferida."),
        ("Stripe", " cobra e confirma o pagamento."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 20 · SEQ ENCOMENDA
diagram_slide(
    "Anexo · Sequência", "Sequência — Encomenda em carona",
    "A carga que aproveita o trajeto de quem já vai.",
    "seq-5.png",
    [
        ("Remetente", " cria a encomenda."),
        ("Motorista", " aceita no percurso."),
        ("Coleta por código", " e entrega por palavra-chave."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 21 · SEQ CHAT
diagram_slide(
    "Anexo · Sequência", "Sequência — Chat, anexos e push",
    "Como a conversa da carona nasce, trafega e notifica.",
    "seq-8.png",
    [
        ("Grupo da carona", " nasce do evento da reserva."),
        ("Anexo", " vai ao S3; evento ao RabbitMQ."),
        ("Push via FCM", " avisa os participantes."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 22 · TESTE UNITÁRIO
test_slide(
    "Anexo · Teste 1/7", "Testes unitários: a base da pirâmide",
    "Regras isoladas, rápidas e repetíveis.",
    [("712", "execuções", "front + chat + monólito"),
     ("99,9%", "de aprovação", "711 de 712"),
     ("1", "falha de teste", "mock, não produto")],
    ["Serviço", "Execuções", "Aprovados", "Falhas"],
    [["Front (Vitest)", "238", "238", "0"],
     ["Chat (Vitest)", "134", "134", "0"],
     ["Monólito (JUnit)", "340", "339", "1"],
     ["Total", "712", "711", "1"]],
    [("Preço, capacidade, cancelamento e permissões", " testados isoladamente."),
     ("238 no front, 134 no chat e 340 no monólito", " com Vitest, JUnit e Mockito."),
     ("Feedback rápido", " e ponto exato do defeito.")],
    "Regras isoladas falham rápido e apontam o ponto exato. A única falha era de mock, não de produto.",
)

# ================================================================ 23 · TESTE DE INTEGRAÇÃO
test_slide(
    "Anexo · Teste 2/7", "Integração: contratos reais com os serviços",
    "APIs, banco, identidade e eventos rodando de verdade.",
    [("155", "testes de integração", "Testcontainers"),
     ("90,3%", "de sucesso", "140 de 155"),
     ("14", "falhas de stub", "CNH e Stripe")],
    ["Resultado", "Quantidade"],
    [["Passam", "140"],
     ["Falham por stub de CNH", "12"],
     ["Falham por stub de Stripe", "2"],
     ["Ignorados", "1"]],
    [("Contratos reais", " com Postgres/PostGIS, Keycloak, Mongo, Rabbit e S3."),
     ("Fluxos de API", " de reserva, entrega, pagamento, CNH e admin."),
     ("Stubs desatualizados", " explicam as 14 falhas, não o produto.")],
    "Contratos reais com banco, identidade e eventos. As 14 falhas são de stubs de CNH/Stripe; o produto não falhou.",
)

# ================================================================ 24 · TESTE E2E
test_slide(
    "Anexo · Teste 3/7", "Sistema/E2E: a jornada no navegador",
    "O usuário de verdade, no computador e no celular.",
    [("26", "execuções", "13 cenários × 2"),
     ("26/26", "aprovadas", "nenhuma falha"),
     ("36,1 s", "de execução", "suíte completa")],
    ["Dispositivo", "Cenários", "Aprovados"],
    [["Desktop", "13", "13"],
     ["Mobile", "13", "13"],
     ["Total", "26", "26"]],
    [("Login OIDC, home, busca, reserva, chat e validações", " no navegador."),
     ("13 cenários", " executados em desktop e mobile."),
     ("36 segundos", " para caber no feedback da entrega.")],
    "A jornada do usuário funciona de ponta a ponta no computador e no celular.",
)

# ================================================================ 25 · MUTAÇÃO
test_slide(
    "Anexo · Teste 4/7", "Mutação: os testes realmente detectam?",
    "O código é alterado de propósito para ver se a suíte percebe.",
    [("79,44%", "mutação no front", "meta 80% · 72"),
     ("86,84%", "mutação no chat", "10 sobreviventes"),
     ("82", "sobreviventes", "front + chat")],
    ["Serviço", "Mortos", "Sobreviventes", "Escore"],
    [["Front", "282", "72", "79,44%"],
     ["Chat", "66", "10", "86,84%"]],
    [("StrykerJS", " altera o código de propósito e vê se o teste falha."),
     ("Front", ": 282 mortos e 72 sobreviventes."),
     ("Chat", ": 66 mortos e 10 sobreviventes.")],
    "Mede a qualidade dos testes: o front cobre 98,5% das linhas, mas deixa passar 72 mutantes — ação em fronteiras.",
)

# ================================================================ 26 · REGRESSÃO
test_slide(
    "Anexo · Teste 5/7", "Regressão: a suíte sente a mudança",
    "Uma quebra proposital para medir a detecção real.",
    [("5/134", "testes falharam", "na quebra proposital"),
     ("3,73%", "de detecção", "5 de 134"),
     ("134/134", "após reverter", "suíte 100% verde")],
    ["Etapa", "Resultado"],
    [["Quebra proposital", "5 falhas"],
     ["Detecção", "3,73% (5/134)"],
     ["Reversão", "134/134 (100%)"]],
    [("Quebra proposital", " em uma regra do chat."),
     ("5 testes falharam", " — a suíte percebeu a mudança."),
     ("Reversão", " devolveu 134/134 verdes.")],
    "A suíte detecta uma mudança real e volta ao verde depois da correção.",
)

# ================================================================ 27 · CARGA
test_slide(
    "Anexo · Teste 6/7", "Carga: quanto o chat aguenta?",
    "Locust com 1, 2 e 4 réplicas, 50 usuários por instância.",
    [("1.225", "req/s", "com 4 réplicas"),
     ("0,98/0,95", "eficiência", "quase linear"),
     ("4 ms", "p95", "0 falhas")],
    ["Réplicas", "Req/s", "p95", "Eficiência"],
    [["1", "321", "1 ms", "1,00"],
     ["2", "632", "2 ms", "0,98"],
     ["4", "1.225", "4 ms", "0,95"]],
    [("50 usuários por instância", " e 0 falhas."),
     ("Pico", ": 12.390 req/s com 8 geradores."),
     ("Gargalo", ": o gerador de carga, não o chat.")],
    "Escala quase linear em carga moderada; no pico, o gargalo é o gerador, não o serviço.",
)

# ================================================================ 28 · MENSAGERIA
test_slide(
    "Anexo · Teste 7/7", "Mensageria: resiliência a falhas de fila",
    "O que acontece quando o consumidor, o payload ou o broker falham.",
    [("202", "amostras", "132 chat + 70 monólito"),
     ("0", "falhas", "nas amostras"),
     ("3", "exchanges", "users, rides e chat")],
    ["Cenário", "Resultado"],
    [["Consumidor parado", "mensagem retida"],
     ["Payload inválido", "vai para a DLQ"],
     ["Reprocessamento", "DLQ zerada"],
     ["Broker fora", "chat responde /health"]],
    [("RabbitMQ", " com 3 exchanges e DLQs por domínio."),
     ("Consumidor parado", ": a mensagem fica retida."),
     ("Payload inválido", ": vai para a DLQ e pode ser reprocessado.")],
    "Resiliência comprovada; sem outbox, um evento ainda pode se perder entre commit e publish.",
)

# ================================================================ 24 · CONCLUSÃO
s = prs.slides.add_slide(prs.slide_layouts[6])
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, W, H, fill=NAVY, line=None)
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.12, H, fill=TEAL, line=None)
for cx, cy, d, alpha in [(10.9, 0.5, 4.2, 9), (12.4, 4.9, 2.8, 8)]:
    c = shape(s, MSO_SHAPE.OVAL, cx, cy, d, d, fill=TEAL, line=None)
    srgb = c.fill.fore_color._xFill.find(qn("a:srgbClr"))
    a = etree.SubElement(srgb, qn("a:alpha")); a.set("val", str(alpha * 1000))

add_text(s, 0.95, 0.95, 8.0, 0.3, "CONCLUSÃO", size=10, color=TEAL, bold=True)
add_text(s, 0.95, 1.35, 8.0, 0.9, "Obrigado.", size=62, color=WHITE, bold=True, line_spacing=0.95)
add_text(s, 0.95, 2.35, 11.4, 1.3,
         "O Raiji usa o caminho que já existe para levar pessoas e coisas — "
         "com preço justo, confiança e uma experiência simples.",
         size=21, color=RGBColor(0xC9, 0xD6, 0xDF), line_spacing=1.3)
shape(s, MSO_SHAPE.RECTANGLE, 0.97, 3.7, 1.1, 0.06, fill=LIME, line=None)

destaques = [("Proposta", "pessoas e carga no mesmo caminho"),
             ("Produto", "caronas, entregas, conversa e dinheiro"),
             ("Evolução", "cuidados e melhorias já priorizados")]
for i, (t, d) in enumerate(destaques):
    x = 0.95 + i * 3.0
    shape(s, MSO_SHAPE.RECTANGLE, x, 3.95, 0.04, 1.2, fill=TEAL, line=None)
    add_text(s, x + 0.18, 3.92, 2.7, 0.4, t, size=21, color=WHITE, bold=True)
    add_text(s, x + 0.18, 4.35, 2.65, 0.8, d, size=17, color=RGBColor(0x9F, 0xB4, 0xC4), line_spacing=1.2)

add_text(s, 0.95, 5.55, 8.0, 0.3, "RESUMO", size=12, color=TEAL, bold=True)
add_text(s, 0.95, 5.9, 11.4, 0.4,
         "4 públicos  ·  42 casos de uso  ·  893 testes  ·  98,32% de aprovação  ·  0 falhas de produto",
         size=17, color=RGBColor(0xC9, 0xD6, 0xDF), line_spacing=1.3)
add_text(s, 0.95, 6.6, 8.6, 0.3, "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme", size=17,
         color=WHITE, bold=True)
add_text(s, 8.6, 6.62, 4.0, 0.35, "Perguntas?", size=24, color=LIME, bold=True, align=PP_ALIGN.RIGHT)
notes(s, "Fechamento. O Raiji propõe usar o caminho que já existe para levar pessoas e coisas, com preço justo e confiança. "
         "O produto já funciona em caronas, entregas, conversa e dinheiro; os próximos passos estão priorizados. Obrigado.")

# ---------------------------------------------------------------- save
def scale_body_text(prs, small=1.12, medium=1.05,
                    small_max=10.5, medium_max=12.0):
    """Aumenta textos pequenos/médios sem mexer em títulos e números grandes."""
    def scale_run(run):
        if run.font.size is None:
            return
        pt = run.font.size.pt
        if pt <= small_max:
            run.font.size = Pt(round(pt * small, 1))
        elif pt <= medium_max:
            run.font.size = Pt(round(pt * medium, 1))

    for slide in prs.slides:
        for sh in slide.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        scale_run(r)
            if getattr(sh, "has_table", False) and sh.has_table:
                for row in sh.table.rows:
                    for cell in row.cells:
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                scale_run(r)



prs.core_properties.title = "Raiji — Apresentação do Projeto Integrador"
prs.core_properties.subject = "Mobilidade e entregas no mesmo caminho"
prs.core_properties.author = "Alan David; Pablo Murilo; Fabricio Guilherme"
prs.core_properties.keywords = "Raiji, caronas, entregas, mobilidade, proposta"
out_dir = os.path.dirname(os.path.abspath(__file__))
pptx_path = os.path.join(out_dir, "Raiji-Apresentacao.pptx")
prs.save(pptx_path)
print("OK:", pptx_path, "slides:", len(prs.slides))
