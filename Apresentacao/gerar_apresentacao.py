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
        add_text(slide, 0.62, 0.48, 10.5, 0.24, kicker.upper(), size=9.5,
                 color=TEAL_DARK, bold=True)
        add_text(slide, 0.62, 0.73, 11.9, 0.55, title, size=28, color=NAVY,
                 bold=True, line_spacing=1.0)
        shape(slide, MSO_SHAPE.RECTANGLE, 0.64, 1.39, 0.62, 0.055,
              fill=TEAL, line=None)
        if subtitle:
            add_text(slide, 0.62, 1.53, 11.9, 0.3, subtitle, size=11.5, color=MUTED)
        # footer
        shape(slide, MSO_SHAPE.RECTANGLE, 0.62, FOOTER_Y, 12.09, 0.008,
              fill=BORDER, line=None)
        add_text(slide, 0.62, 7.14, 8.0, 0.22, "Projeto Integrador · Raiji",
                 size=8.5, color=MUTED)
        if number is not None:
            add_text(slide, 11.7, 7.14, 1.0, 0.22, f"{number:02d}", size=8.5,
                     color=MUTED, align=PP_ALIGN.RIGHT)
    else:
        add_text(slide, 0.62, 0.48, 10.5, 0.24, kicker.upper(), size=9.5,
                 color=TEAL, bold=True)
        if number is not None:
            add_text(slide, 11.7, 7.14, 1.0, 0.22, f"{number:02d}", size=8.5,
                     color=RGBColor(0x6E, 0x84, 0x96), align=PP_ALIGN.RIGHT)
    return slide


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def kpi(slide, x, y, w, h, value, lab, sub=None, accent=TEAL, fill=WHITE,
        vsize=30, compact=False):
    card(slide, x, y, w, h, fill=fill)
    shape(slide, MSO_SHAPE.RECTANGLE, x, y + 0.14, 0.05, h - 0.28,
          fill=accent, line=None)
    add_text(slide, x + 0.22, y + (0.1 if compact else 0.15), w - 0.35, 0.55, value,
             size=vsize, color=NAVY, bold=True, line_spacing=1.0)
    add_text(slide, x + 0.22, y + (0.56 if compact else 0.72), w - 0.35, 0.22,
             lab.upper(), size=(8.5 if compact else 9), color=MUTED, bold=True)
    if sub:
        add_text(slide, x + 0.22, y + (0.78 if compact else 0.96), w - 0.35, 0.3, sub,
                 size=(9 if compact else 9.5), color=TEAL_DARK)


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
        kpi(s, 0.62 + i * 3.09, 1.78, 2.92, 1.05, v, l, sub, vsize=24, compact=True)
    nrows = len(rows) + 1
    row_h = min(0.8, 2.55 / nrows)
    if widths is None:
        widths = {2: [3.4, 3.4], 3: [2.8, 1.8, 1.8],
                  4: [2.6, 1.6, 1.6, 1.5]}.get(len(columns), [1] * len(columns))
    table(s, 0.62, 3.08, 7.35, widths,
          [columns] + rows, row_h=row_h, font=9.3)
    add_text(s, 8.3, 3.08, 4.4, 0.25, "O QUE FOI TESTADO", size=8.5, color=MUTED, bold=True)
    add_bullets(s, 8.3, 3.4, 4.35, 2.2, bullets, size=9.3, space_after=6)
    card(s, 0.62, 6.0, 12.09, 0.72, fill=proof_color,
         line=(RGBColor(0xC8, 0xE9, 0xE3) if proof_color == TEAL_SOFT else RGBColor(0xF0, 0xDA, 0xB4)))
    add_text(s, 0.85, 6.13, 11.65, 0.45,
             [("O que prova:  ", {"bold": True, "size": 10.5,
                                 "color": (TEAL_DARK if proof_color == TEAL_SOFT else RGBColor(0x9A, 0x6B, 0x12))}),
              (proof, {"size": 10, "color": INK})], line_spacing=1.25)
    return s


def diagram_slide(kicker, title, subtitle, image_name, bullets, note=None,
                  panel_title="O QUE O DIAGRAMA MOSTRA"):
    s = new_slide(kicker, title, subtitle)
    path = os.path.normpath(os.path.join(BASE_DIR, "assets", image_name))
    iw, ih = PILImage.open(path).size
    ar = iw / ih
    ax, ay, aw, ah = 0.62, 1.78, 7.55, 4.85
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
    add_text(s, px, 1.82, pw, 0.25, panel_title, size=8.5, color=MUTED, bold=True)
    add_bullets(s, px, 2.15, pw, 3.9, bullets, size=9.2, space_after=7)
    if note:
        add_text(s, px, 6.3, pw, 0.4, note, size=7.6, color=MUTED, italic=True)
    return s


# ================================================================ 01 · CAPA
s = prs.slides.add_slide(prs.slide_layouts[6])
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, W, H, fill=NAVY, line=None)
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.12, H, fill=TEAL, line=None)
for cx, cy, d, alpha in [(11.3, 1.0, 3.6, 10), (12.2, 5.6, 2.6, 8), (10.4, 6.7, 1.8, 7)]:
    c = shape(s, MSO_SHAPE.OVAL, cx, cy, d, d, fill=TEAL, line=None)
    srgb = c.fill.fore_color._xFill.find(qn("a:srgbClr"))
    a = etree.SubElement(srgb, qn("a:alpha")); a.set("val", str(alpha * 1000))

add_text(s, 0.95, 1.0, 8.5, 0.3, "PROJETO INTEGRADOR · 2026", size=10.5, color=TEAL, bold=True)
add_text(s, 0.92, 1.45, 8.0, 1.5, "Raiji", size=86, color=WHITE, bold=True, line_spacing=0.9)
add_text(s, 0.95, 3.0, 8.2, 0.5, "Mobilidade e entregas no mesmo caminho",
         size=22, color=RGBColor(0xDA, 0xE6, 0xEE), line_spacing=1.1)
shape(s, MSO_SHAPE.RECTANGLE, 0.97, 3.75, 1.1, 0.06, fill=LIME, line=None)
add_text(s, 0.95, 3.98, 7.9, 1.0,
         "Uma plataforma que conecta quem viaja com quem precisa enviar — "
         "com preço justo e confiança de ponta a ponta.",
         size=13, color=RGBColor(0xA9, 0xBC, 0xCB), line_spacing=1.4)

shape(s, MSO_SHAPE.RECTANGLE, 0.97, 5.45, 1.1, 0.05, fill=TEAL, line=None)
add_text(s, 0.95, 5.6, 4.0, 0.25, "EQUIPE", size=9, color=TEAL, bold=True)
add_text(s, 0.95, 5.85, 11.2, 0.5, "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme",
         size=22, color=WHITE, bold=True)
notes(s, "Abertura. O Raiji parte de uma ideia simples: o carro já vai. Se ele leva pessoas e também encomendas, "
         "o trajeto rende mais para todo mundo. Quatro públicos, 42 casos de uso e 893 testes depois, a proposta "
         "saiu do papel. Esta apresentação mostra o problema, a proposta, como funciona e o que já está pronto.")

# ================================================================ 02 · AGENDA
s = new_slide("Agenda", "O que vamos apresentar")
items = [
    ("01", "O problema", "Por que ainda é caro e desorganizado", "O CUSTO DE HOJE"),
    ("02", "A proposta", "Pessoas e carga no mesmo caminho", "O QUE O RAIJI FAZ DIFERENTE"),
    ("03", "O produto", "Como funciona, na prática, e por que é diferente", "JORNADA · HISTÓRIAS · CONFIANÇA"),
    ("04", "O que já funciona", "Produto construído e qualidade medida", "O QUE ESTÁ PRONTO"),
]
for i, (num, title, desc, tag) in enumerate(items):
    col = i % 2
    row = i // 2
    x = 0.62 + col * 6.15
    y = 1.78 + row * 1.68
    card(s, x, y, 5.9, 1.42)
    add_text(s, x + 0.25, y + 0.24, 0.7, 0.4, num, size=20, color=TEAL, bold=True)
    add_text(s, x + 0.95, y + 0.2, 4.75, 0.35, title, size=15, color=NAVY, bold=True)
    add_text(s, x + 0.95, y + 0.58, 4.75, 0.35, desc, size=10.5, color=MUTED)
    add_text(s, x + 0.95, y + 0.98, 4.75, 0.25, tag.upper(), size=8.5, color=TEAL_DARK, bold=True)

card(s, 0.62, 5.3, 12.09, 1.0, fill=NAVY, line=None)
add_text(s, 0.9, 5.44, 0.7, 0.4, "05", size=20, color=TEAL, bold=True)
add_text(s, 1.65, 5.42, 8.0, 0.3, "Perguntas", size=15, color=WHITE, bold=True)
add_text(s, 1.65, 5.78, 8.0, 0.3, "O espaço para a banca", size=10.5, color=RGBColor(0xB9, 0xCA, 0xD6))
notes(s, "Quatro blocos e as perguntas. A primeira metade explica a proposta; a segunda mostra o que já funciona.")

# ================================================================ 03 · PROBLEMA
s = new_slide("01 · O problema", "Todo dia, muita coisa viaja sem organização",
              "Pessoas e encomendas seguem caminhos separados — e caro.")
card(s, 0.62, 1.82, 5.85, 3.2, fill=LIGHT)
add_text(s, 0.92, 2.05, 5.2, 0.3, "O QUE ACONTECE HOJE", size=9.5, color=RED, bold=True)
add_bullets(s, 0.92, 2.42, 5.25, 2.45, [
    ("Assentos vazios", " — o carro vai, mas ninguém divide o custo."),
    ("Caronas informais", " — sem informação sobre bagagem, motorista ou trajeto."),
    ("Encomendas caras", " — enviar um pacote pequeno custa como um grande."),
    ("Carga sem controle", " — vans levam pacotes sem registro nem confirmação."),
], size=12, space_after=8)
add_text(s, 0.92, 4.5, 5.25, 0.4, "Resultado: o carro vai, mas o custo e a confiança ficam de fora.",
         size=8.8, color=MUTED, italic=True, line_spacing=1.2)

card(s, 6.82, 1.82, 5.89, 3.2, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 7.12, 2.05, 5.2, 0.3, "O QUE ISSO CUSTA", size=9.5, color=TEAL_DARK, bold=True)
add_bullets(s, 7.12, 2.42, 5.25, 2.45, [
    ("Mais gasto", " para quem viaja todo dia."),
    ("Menos renda", " para quem dirige."),
    ("Menos confiança", " para quem precisa enviar."),
    ("Mais viagens vazias", " na cidade."),
], size=12, space_after=8, bullet_color=TEAL_DARK)
add_text(s, 7.12, 4.5, 5.25, 0.4, "Resultado: todos perdem — quem viaja, quem dirige e quem envia.",
         size=8.8, color=MUTED, italic=True, line_spacing=1.2)

card(s, 0.62, 5.28, 12.09, 0.95, fill=NAVY, line=None)
add_text(s, 0.95, 5.28, 11.4, 0.95,
         [("A oportunidade: ", {"bold": True, "size": 15, "color": TEAL}),
          ("o veículo já vai. O que falta é organizar quem vai junto e o que vai junto.", {"size": 15, "color": WHITE})],
         line_spacing=1.25, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "O problema não é falta de carro nem de gente querendo enviar. É falta de organização. O carro já sai, "
         "o assento já vai vazio e a encomenda continua carа. A oportunidade está no caminho que já existe.")

# ================================================================ 04 · PROPOSTA
s = new_slide("02 · A proposta", "A proposta: usar o caminho que já existe",
              "O Raiji conecta passageiros, motoristas, remetentes e empresas no mesmo trajeto.")
pilares = [
    ("01", "Aproveitar a viagem", "Assento vazio vira carona. Espaço vazio vira entrega. O carro rende mais sem mudar o caminho.", TEAL),
    ("02", "Gerar renda", "O motorista divide as despesas e ganha com entregas. A empresa envia sem ter frota própria.", TEAL),
    ("03", "Criar confiança", "Identidade conferida, pagamento seguro, código de entrega e conversa direta.", AMBER),
]
for i, (num, name, desc, accent) in enumerate(pilares):
    x = 0.62 + i * 4.06
    card(s, x, 1.85, 3.88, 2.3)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.85, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 2.05, 0.6, 0.3, num, size=12, color=TEAL, bold=True)
    add_text(s, x + 0.24, 2.4, 3.4, 0.3, name, size=15, color=NAVY, bold=True)
    add_text(s, x + 0.24, 2.85, 3.4, 1.1, desc, size=10.2, color=MUTED, line_spacing=1.35)

add_text(s, 0.62, 4.38, 3.0, 0.25, "A MUDANÇA QUE O RAIJI PROPÕE", size=8.5, color=MUTED, bold=True)
mudancas = [
    ("De viagens isoladas", "para caronas e entregas no mesmo caminho"),
    ("De acordos informais", "para pagamento, código e histórico"),
    ("De frete caro", "para o espaço que já estava indo"),
]
for i, (de, para) in enumerate(mudancas):
    x = 0.62 + i * 4.06
    card(s, x, 4.7, 3.88, 0.92, fill=LIGHT)
    add_text(s, x + 0.2, 4.78, 3.45, 0.22, de.upper(), size=7.4, color=MUTED, bold=True)
    add_text(s, x + 0.2, 5.02, 3.45, 0.45, para, size=9.8, color=NAVY, bold=True, line_spacing=1.2)

card(s, 0.62, 5.85, 12.09, 0.75, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 0.9, 5.99, 11.6, 0.45,
         [("Em uma frase:  ", {"bold": True, "color": TEAL_DARK, "size": 11}),
          ("o caminho já existe — o Raiji organiza quem vai junto, o que vai junto e quanto cada um ganha com isso.",
           {"size": 11, "color": INK})], line_spacing=1.25)
notes(s, "A proposta tem três partes. Primeiro, aproveitar a viagem que já acontece. Segundo, gerar renda para quem "
         "dirige e economia para quem envia. Terceiro, criar confiança para que isso funcione entre estranhos. "
         "Sem o terceiro, os dois primeiros não escalam.")

# ================================================================ 05 · PÚBLICOS
s = new_slide("02 · Para quem", "Para quem o Raiji faz sentido",
              "Quatro necessidades diferentes, um mesmo produto.")
personas = [
    ("Passageiro", "“Quero chegar gastando menos.”",
     "Encontrar carona, reservar assento, dividir o custo e conversar com o motorista.",
     "Ganho: custo dividido e viagem mais barata.", TEAL),
    ("Motorista", "“Quero ganhar com a viagem que já faço.”",
     "Publicar o trajeto, aceitar passageiros e entregas, receber o repasse.",
     "Ganho: renda extra no trajeto que já faz.", TEAL),
    ("Remetente", "“Quero enviar sem pagar caro.”",
     "Publicar a encomenda, encontrar alguém que já vai para o destino e confirmar a entrega.",
     "Ganho: envio mais barato e confirmado.", AMBER),
    ("Empresa", "“Quero entregar sem frota própria.”",
     "Publicar fretes, acompanhar pela equipe e receber o comprovante.",
     "Ganho: entrega sem frota própria.", AMBER),
]
for i, (name, quote, desc, ganho, accent) in enumerate(personas):
    x = 0.62 + i * 3.09
    card(s, x, 1.88, 2.92, 3.35)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.88, 2.92, 0.06, fill=accent, line=None)
    add_text(s, x + 0.22, 2.08, 2.5, 0.3, name, size=15, color=NAVY, bold=True)
    add_text(s, x + 0.22, 2.48, 2.5, 0.65, quote, size=11, color=(RGBColor(0x9A, 0x6B, 0x12) if accent == AMBER else TEAL_DARK),
             bold=True, line_spacing=1.2)
    add_text(s, x + 0.22, 3.3, 2.5, 1.1, desc, size=9.7, color=MUTED, line_spacing=1.35)
    add_text(s, x + 0.22, 4.55, 2.5, 0.55, ganho, size=8.6,
             color=(RGBColor(0x9A, 0x6B, 0x12) if accent == AMBER else TEAL_DARK),
             bold=True, line_spacing=1.2)

card(s, 0.62, 5.5, 12.09, 0.95, fill=LIGHT)
add_text(s, 0.85, 5.65, 11.6, 0.6,
         [("Um mesmo produto, quatro necessidades. ", {"bold": True, "size": 11, "color": NAVY}),
          ("O que muda é o que vai junto: uma pessoa, uma encomenda ou uma carga inteira.", {"size": 10.5, "color": MUTED})],
         line_spacing=1.3)
notes(s, "Cada público tem uma frase que resume o que quer. O passageiro quer gastar menos; o motorista quer ganhar "
         "com o que já faz; o remetente quer enviar barato; a empresa quer entregar sem frota. O produto é o mesmo, "
         "o objeto transportado é que muda.")

# ================================================================ 06 · COMO FUNCIONA
s = new_slide("03 · Como funciona", "Como funciona, do começo ao fim",
              "Cinco passos simples — para quem viaja, para quem envia e para quem dirige.")
etapas = [
    ("01", "Encontrar", "O motorista publica o caminho. O passageiro busca; o remetente vê os pedidos da região.", "Caminho e horário claros"),
    ("02", "Combinar", "Reserva do assento ou da encomenda. Bagagem e espaço são combinados antes.", "Sem surpresa no meio do caminho"),
    ("03", "Pagar", "O valor é calculado pela plataforma. Cupom, cobrança e devolução pelo app.", "Preço justo e registrado"),
    ("04", "Viajar ou enviar", "A carona começa e termina no app. A entrega usa código e palavra-chave.", "Confirmação dos dois lados"),
    ("05", "Fechar", "Avaliação, histórico, repasse ao motorista e recompensas.", "Tudo registrado"),
]
for i, (num, name, desc, garantia) in enumerate(etapas):
    x = 0.62 + i * 2.45
    card(s, x, 1.9, 2.29, 3.3)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.9, 2.29, 0.06, fill=(TEAL if i < 4 else AMBER), line=None)
    add_text(s, x + 0.16, 2.08, 0.5, 0.25, num, size=9, color=TEAL, bold=True)
    add_text(s, x + 0.16, 2.35, 1.95, 0.3, name, size=13.5, color=NAVY, bold=True)
    add_text(s, x + 0.16, 2.75, 1.98, 1.35, desc, size=8.8, color=MUTED, line_spacing=1.3)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.16, 4.18, 1.9, 0.015, fill=BORDER, line=None)
    add_text(s, x + 0.16, 4.28, 1.98, 0.75, garantia, size=8.2, color=TEAL_DARK, bold=True, line_spacing=1.2)
    if i < 4:
        add_text(s, x + 2.27, 3.42, 0.2, 0.3, "›", size=20, color=TEAL,
                 bold=True, align=PP_ALIGN.CENTER)

card(s, 0.62, 5.4, 12.09, 0.95, fill=LIGHT)
add_text(s, 0.85, 5.56, 11.6, 0.6,
         "Do primeiro clique ao repasse, a mesma jornada — para uma pessoa, uma encomenda ou uma empresa.",
         size=11, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
notes(s, "A jornada tem cinco passos. Encontrar, combinar, pagar, viajar ou enviar e fechar. A mesma sequência serve "
         "para uma carona, uma encomenda ou um frete. O que muda é o objeto; o que permanece é a confiança em cada etapa.")

# ================================================================ 07 · NA PRÁTICA
s = new_slide("03 · Na prática", "Três histórias que acontecem todo dia",
              "A mesma plataforma, três intenções diferentes.")
cenarios = [
    ("CARONA URBANA", "Ana, passageira", TEAL,
     "Ana volta do trabalho e encontra uma carona que já ia para o mesmo bairro. Reserva dois lugares, divide o custo e combina o ponto pelo chat.",
     ["Encontrar o caminho", "Reservar o assento", "Pagar e avaliar"],
     "Menos gasto; assento que ia vazio aproveitado."),
    ("ENCOMENDA", "Carlos, remetente", AMBER,
     "Carlos precisa enviar um pacote. Publica o pedido na região e um motorista que já vai para o destino leva a encomenda.",
     ["Publicar o pedido", "Combinar a coleta", "Confirmar a entrega"],
     "Envio barato, com código e confirmação."),
    ("FRETE PJ", "Empresa, CNPJ", RGBColor(0x4C, 0x7F, 0xD9),
     "Uma empresa precisa levar uma carga. Publica o frete, acompanha pela conta da equipe e recebe o comprovante.",
     ["Publicar o frete", "Acompanhar a carga", "Receber o comprovante"],
     "Entrega sem frota própria."),
]
for i, (tag, persona, accent, historia, passos, resultado) in enumerate(cenarios):
    x = 0.62 + i * 4.06
    card(s, x, 1.85, 3.88, 4.25)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.85, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 2.02, 2.8, 0.22, tag, size=8, color=(RGBColor(0x9A, 0x6B, 0x12) if i == 1 else accent), bold=True)
    add_text(s, x + 0.24, 2.3, 3.4, 0.28, persona, size=11.5, color=MUTED, bold=True)
    add_text(s, x + 0.24, 2.68, 3.4, 1.45, historia, size=9.5, color=INK, line_spacing=1.35)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.24, 4.28, 3.35, 0.012, fill=BORDER, line=None)
    add_text(s, x + 0.24, 4.4, 3.4, 0.22, "O CAMINHO NO APP", size=7.4, color=MUTED, bold=True)
    add_bullets(s, x + 0.24, 4.68, 3.4, 0.9, passos, size=8.8, bullet="· ", space_after=5,
                bullet_color=(RGBColor(0x9A, 0x6B, 0x12) if i == 1 else accent))
    add_text(s, x + 0.24, 5.55, 3.4, 0.45,
             [("Resultado: ", {"bold": True, "size": 8.2,
                               "color": (RGBColor(0x9A, 0x6B, 0x12) if i == 1 else TEAL_DARK)}),
              (resultado, {"size": 8.2, "color": MUTED})], line_spacing=1.2)

add_text(s, 0.62, 6.4, 12.09, 0.3,
         "Exemplos ilustrativos baseados nas histórias e casos de uso do projeto.",
         size=8.5, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "Três histórias para tornar a proposta concreta. Ana usa o assento de um carro que já ia para o bairro dela. "
         "Carlos usa o mesmo caminho para enviar um pacote. A empresa usa para levar uma carga. O que muda é o objeto; "
         "a confiança exigida é a mesma.")

# ================================================================ 08 · DIFERENCIAIS
s = new_slide("03 · Diferenciais", "Por que o Raiji é diferente",
              "O diferencial nasce de olhar para pessoas e carga como parte do mesmo caminho.")
shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, 1.85, 5.55, 0.72, fill=LIGHT, line=BORDER, radius=0.08)
add_text(s, 0.85, 2.06, 5.1, 0.3, "APP DE CARONA COMUM", size=10, color=MUTED, bold=True)
shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.78, 1.85, 5.93, 0.72, fill=NAVY, line=None, radius=0.08)
add_text(s, 7.01, 2.06, 5.5, 0.3, "RAIJI", size=10, color=TEAL, bold=True)

comparativo = [
    ("Leva passageiros", "Leva passageiros e encomendas"),
    ("Conta só assentos", "Conta assentos e espaço de carga"),
    ("Acerto fora do app", "Pagamento e código dentro do app"),
    ("Conversa solta", "Conversa direta e grupo da carona"),
    ("Ganho da corrida", "Corrida, entrega, frete e repasse"),
]
for i, (comum, raiji) in enumerate(comparativo):
    y = 2.7 + i * 0.78
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, y, 5.55, 0.66, fill=WHITE, line=BORDER, radius=0.1)
    add_text(s, 0.85, y + 0.11, 5.05, 0.45, comum, size=9.6, color=MUTED, line_spacing=1.15)
    arrow(s, 6.22, y + 0.33, 6.72, y + 0.33, color=TEAL, width=1.6)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.78, y, 5.93, 0.66, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3), radius=0.1)
    add_text(s, 7.01, y + 0.11, 5.45, 0.45, raiji, size=9.8, color=NAVY, bold=True, line_spacing=1.15)

add_text(s, 0.62, 6.7, 12.09, 0.3,
         "Não é mais um app de corrida: é uma forma de aproveitar o caminho inteiro.",
         size=9.8, color=TEAL_DARK, bold=True, align=PP_ALIGN.CENTER)
notes(s, "A comparação é com a categoria, não com uma empresa. Um app de carona comum leva pessoas e para por aí. "
         "O Raiji leva pessoas e encomendas, conta o espaço de carga, resolve pagamento e código dentro do app e "
         "permite frete de empresa. É o caminho inteiro, não só o assento.")

# ================================================================ 10 · CONFIANÇA
s = new_slide("03 · Confiança", "Confiança não é promessa: é regra",
              "Cada parte da proposta tem uma garantia simples de entender e de cobrar.")
garantias = [
    ("01", "Preço justo", "O valor é calculado pela plataforma. O aplicativo não inventa preço, e o comprovante fica registrado.", TEAL),
    ("02", "Lugar e espaço garantidos", "Assentos e bagagem são combinados antes. A carga respeita o espaço disponível no veículo.", TEAL),
    ("03", "Entrega confirmada", "Código de coleta e palavra-chave que o motorista só descobre na hora. Os dois lados confirmam.", AMBER),
    ("04", "Privacidade", "Cada pessoa vê o que precisa. Conversas separadas, arquivos limitados e acesso que expira.", AMBER),
]
for i, (num, name, desc, accent) in enumerate(garantias):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.16
    y = 1.9 + row * 1.65
    card(s, x, y, 5.93, 1.5)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.16, 0.05, 1.18, fill=accent, line=None)
    add_text(s, x + 0.24, y + 0.16, 0.5, 0.22, num, size=8.5, color=TEAL, bold=True)
    add_text(s, x + 0.7, y + 0.14, 4.95, 0.28, name, size=13.2, color=NAVY, bold=True)
    add_text(s, x + 0.7, y + 0.48, 5.0, 0.9, desc, size=9.5, color=MUTED, line_spacing=1.3)
    if i == 3:
        add_text(s, x + 0.7, y + 1.12, 5.0, 0.25, "O acesso termina 3 dias após a carona.", size=8.2, color=MUTED, italic=True)

card(s, 0.62, 5.55, 12.09, 0.8, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 0.85, 5.7, 11.65, 0.45,
         [("Regra, não promessa:  ", {"bold": True, "color": TEAL_DARK, "size": 11}),
          ("é isso que permite ao passageiro confiar no preço, ao motorista confiar no repasse e à empresa confiar na entrega.",
           {"size": 10.5, "color": INK})], line_spacing=1.25)
notes(s, "A confiança aparece em quatro lugares concretos: preço, lugar, entrega e privacidade. Não é um discurso de "
         "marketing, é uma regra do produto. O passageiro sabe quanto paga; o motorista sabe quanto recebe; a empresa "
         "sabe que a entrega foi confirmada.")

# ================================================================ 10 · O QUE JÁ FUNCIONA
s = new_slide("04 · O que já funciona", "O que já está funcionando",
              "O produto foi construído, conectado e testado de ponta a ponta.")
blocos = [
    ("Caronas", "Publicar, buscar, reservar, aceitar, iniciar e finalizar uma carona.", TEAL),
    ("Entregas", "Encomenda na carona, pedidos da região, frete de empresa e códigos de coleta.", AMBER),
    ("Conversa", "Chat direto, grupo da carona, envio de arquivos e notificações.", TEAL),
    ("Dinheiro", "Pagamento, cupom, estorno e repasse ao motorista.", AMBER),
]
for i, (name, desc, accent) in enumerate(blocos):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.16
    y = 1.85 + row * 1.75
    card(s, x, y, 5.93, 1.55)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.18, 0.05, 1.2, fill=accent, line=None)
    add_text(s, x + 0.28, y + 0.2, 2.0, 0.3, name, size=15, color=NAVY, bold=True)
    add_text(s, x + 0.28, y + 0.6, 5.2, 0.75, desc, size=10, color=MUTED, line_spacing=1.35)
    add_text(s, x + 4.9, y + 0.2, 0.8, 0.25, f"0{i+1}", size=9, color=MUTED, bold=True, align=PP_ALIGN.RIGHT)

card(s, 0.62, 5.45, 12.09, 0.9, fill=LIGHT)
add_text(s, 0.85, 5.6, 11.6, 0.55,
         [("No navegador e no celular (Android):  ", {"bold": True, "size": 10.5, "color": NAVY}),
          ("login, perfil, histórico e painel administrativo. Tudo conversa entre si — uma reserva gera conversa, pagamento e aviso.",
           {"size": 9.8, "color": MUTED})], line_spacing=1.3)
notes(s, "O que já funciona: caronas, entregas, conversa e dinheiro. Não são telas soltas: uma reserva dispara conversa, "
         "pagamento e aviso. Está disponível no navegador e no celular Android.")

# ================================================================ 11 · QUALIDADE
s = new_slide("04 · Qualidade", "Qualidade: os números apurados",
              "893 execuções, 98,32% de aprovação e zero falhas de produto.")
kpis = [("893", "testes realizados", "cobrindo as funções principais"),
        ("98,32%", "de aprovação", "877 de 892 testes"),
        ("26/26", "jornadas completas", "no computador e no celular"),
        ("0", "falhas de produto", "nenhum defeito no sistema")]
for i, (v, l, sub) in enumerate(kpis):
    kpi(s, 0.62 + i * 3.09, 1.75, 2.92, 1.28, v, l, sub)

metricas = [
    ("Cobertura de linhas", "98,5%", "front · 89,9% chat · 93,6% deliveries", TEAL),
    ("Mutação", "86,8%", "chat · 79,4% front", TEAL),
    ("Integração", "90,3%", "140 de 155 ITs com Testcontainers", TEAL),
    ("Regressão", "3,73%", "5 de 134 detectados · reversão 134/134", TEAL),
    ("Carga", "1.225", "req/s com 4 réplicas · 321 → 632 → 1.225", RGBColor(0x4C, 0x7F, 0xD9)),
    ("Mensageria", "0", "falhas em 202 amostras · DLQ e reprocessamento", AMBER),
]
for i, (name, value, detail, accent) in enumerate(metricas):
    col, row = i % 3, i // 3
    x = 0.62 + col * 4.06
    y = 3.22 + row * 1.28
    card(s, x, y, 3.88, 1.12)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.14, 0.05, 0.84, fill=accent, line=None)
    add_text(s, x + 0.24, y + 0.12, 2.4, 0.22, name.upper(), size=7.5, color=MUTED, bold=True)
    add_text(s, x + 0.24, y + 0.34, 1.3, 0.35, value, size=19, color=NAVY, bold=True)
    add_text(s, x + 1.55, y + 0.38, 2.25, 0.6, detail, size=8, color=MUTED, line_spacing=1.2)

card(s, 0.62, 5.92, 12.09, 0.72, fill=AMBER_SOFT, line=RGBColor(0xF0, 0xDA, 0xB4))
add_text(s, 0.85, 6.06, 11.65, 0.45,
         [("As 15 falhas:  ", {"bold": True, "color": RGBColor(0x9A, 0x6B, 0x12), "size": 10.5}),
          ("todas de ambiente ou de dados simulados. Nenhuma de produto; todas registradas com causa e correção.",
           {"size": 10.2, "color": INK})], line_spacing=1.25)
notes(s, "Agora os dados apurados: 893 testes, 98,32% de aprovação, 26 de 26 jornadas completas e zero defeitos de produto. "
         "Cobertura de 98,5% no front, 89,9% no chat e 93,6% em deliveries. Mutação de 86,8% no chat e 79,4% no front. "
         "Integração com 140 de 155 testes passando. Regressão detectou 5 de 134 quebras. Carga de 321 a 1.225 req/s. "
         "E a mensageria comprovou retenção, DLQ e reprocessamento. As 15 falhas eram de ambiente ou simulação.")

# ================================================================ 12 · C4 CONTEXTO
diagram_slide(
    "Anexo · C4", "C4 — Contexto: quem usa e com o que se conecta",
    "A fronteira do sistema: quatro atores e os parceiros externos.",
    "c4-1.png",
    [
        ("4 atores", " — passageiro, motorista, empresa PJ e administrador."),
        ("Parceiros externos", " — Keycloak, Stripe, Mapbox, FCM, Resend, Infosimples, BrasilAPI e AdMob."),
        ("Mídia", " — S3/RustFS guarda anexos do chat e documentos de CNH."),
        ("Fronteira clara", " — toda a jornada passa pela plataforma; o resto é integração."),
    ],
    note="Diagrama completo: amplie no PDF.",
)

# ================================================================ 13 · C4 CONTAINERS
diagram_slide(
    "Anexo · C4", "C4 — Containers: a divisão em serviços",
    "Clientes, entrada única, serviços e dados — cada um com seu papel.",
    "c4-2.png",
    [
        ("Cliente", " — navegador/PWA e app Android falam com o BFF Next.js."),
        ("Entrada única", " — Kong centraliza JWT, CORS e roteamento."),
        ("Serviços", " — monólito Java em 6 módulos + chat em Bun/Fastify."),
        ("Dados", " — PostgreSQL/PostGIS, MongoDB, RabbitMQ, S3 e Keycloak."),
    ],
    note="Diagrama completo: amplie no PDF ou no draw.io.",
)

# ================================================================ 14 · C4 COMPONENTES
diagram_slide(
    "Anexo · C4", "C4 — Componentes: os módulos por dentro",
    "O que existe dentro do monólito, do chat e do BFF.",
    "c4-3.png",
    [
        ("6 módulos Maven", " — app, common, security, users, rides e deliveries."),
        ("Chat", " — rotas, serviços, repositórios e consumo de eventos."),
        ("BFF e listener", " — interface do cliente e eventos do Keycloak."),
        ("Testes por módulo", " — cada parte tem suíte e responsabilidade próprias."),
    ],
    note="Diagrama completo: amplie no PDF ou no draw.io.",
)

# ================================================================ 15 · C4 CÓDIGO
diagram_slide(
    "Anexo · C4", "C4 — Código: os agregados do domínio",
    "Como as regras de carona, entrega e dinheiro se organizam.",
    "c4-4.png",
    [
        ("Caronas", " — agregados de carona, reserva, bagagem e estados."),
        ("Entregas", " — encomenda, mural, frete e códigos."),
        ("Dinheiro", " — pagamento, cupom, estorno e repasse."),
        ("Domínio rico", " — regras e transições modeladas antes da tela."),
    ],
)

# ================================================================ 16 · ER CARONAS
diagram_slide(
    "Anexo · Dados", "ER — Caronas, reservas e dinheiro",
    "As entidades que sustentam a jornada principal.",
    "er-2.png",
    [
        ("22 tabelas", " no PostgreSQL, com PostGIS para geografia."),
        ("RIDE, RIDE_PASSENGER e BAGGAGE", " — carona, assento e bagagem."),
        ("PAYMENT, COUPON e DRIVER_PAYOUT", " — cobrança, desconto e repasse."),
        ("Relações 1:N", " e chaves lógicas entre os módulos."),
    ],
    note="Modelo completo e ER de empresas/entregas no anexo de dados.",
)

# ================================================================ 17 · ER CHAT
diagram_slide(
    "Anexo · Dados", "ER — Chat, identidade e arquivos",
    "Conversas no MongoDB, identidade no Keycloak e mídia no S3.",
    "er-4.png",
    [
        ("6 coleções", " no MongoDB para conversas e mensagens."),
        ("Conversa, membro, grupo, mensagem e anexo", " — o núcleo do chat."),
        ("Keycloak", " — realm, usuário, papel e cliente."),
        ("S3", " — objetos de mídia com expiração."),
    ],
    note="O ER de empresas/entregas está no modelo completo.",
)

# ================================================================ 18 · SEQ LOGIN
diagram_slide(
    "Anexo · Sequência", "Sequência — Login OIDC com PKCE",
    "Como a identidade é delegada e validada sem expor a senha.",
    "seq-1.png",
    [
        ("Navegador → Keycloak", " com Authorization Code + PKCE."),
        ("Token JWT", " volta para o BFF e é validado pelo Kong."),
        ("Sessão, refresh e logout", " sem expor a senha ao aplicativo."),
        ("O que prova", " — identidade delegada e validada em todas as camadas."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 19 · SEQ RESERVA
diagram_slide(
    "Anexo · Sequência", "Sequência — Reserva, aceite e pagamento",
    "O caminho do pedido até o dinheiro confirmado.",
    "seq-3.png",
    [
        ("Passageiro", " solicita a reserva com bagagem e trecho."),
        ("Motorista", " aceita ou recusa; a capacidade é conferida."),
        ("Stripe", " cobra e confirma o pagamento."),
        ("O que prova", " — reserva, aceite e dinheiro consistentes."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 20 · SEQ ENCOMENDA
diagram_slide(
    "Anexo · Sequência", "Sequência — Encomenda em carona",
    "A carga que aproveita o trajeto de quem já vai.",
    "seq-5.png",
    [
        ("Remetente", " cria a encomenda e define coleta e entrega."),
        ("Motorista", " que já vai para o destino aceita no percurso."),
        ("Coleta por código", " e entrega por palavra-chave."),
        ("O que prova", " — carga vinculada à carona e confirmação dos dois lados."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 21 · SEQ CHAT
diagram_slide(
    "Anexo · Sequência", "Sequência — Chat, anexos e push",
    "Como a conversa da carona nasce, trafega e notifica.",
    "seq-8.png",
    [
        ("Grupo da carona", " é criado a partir do evento da reserva."),
        ("Mensagem e anexo", " passam pelo S3; o evento vai ao RabbitMQ."),
        ("Push via FCM", " avisa os participantes."),
        ("O que prova", " — conversa isolada, mídia segura e notificação."),
    ],
    panel_title="O QUE O FLUXO MOSTRA",
)

# ================================================================ 22 · TESTE UNITÁRIO
test_slide(
    "Anexo · Teste 1/8", "Testes unitários: a base da pirâmide",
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
    "Anexo · Teste 2/8", "Integração: contratos reais com os serviços",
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
    "Anexo · Teste 3/8", "Sistema/E2E: a jornada no navegador",
    "O usuário de verdade, no computador e no celular.",
    [("26", "execuções", "13 cenários × 2 dispositivos"),
     ("26/26", "aprovadas", "nenhuma falha"),
     ("36,1 s", "de execução", "suíte completa")],
    ["Dispositivo", "Cenários", "Aprovados"],
    [["Desktop Chromium", "13", "13"],
     ["Mobile", "13", "13"],
     ["Total", "26", "26"]],
    [("Login OIDC, home, busca, reserva, chat e validações", " no navegador."),
     ("13 cenários", " executados em desktop e mobile."),
     ("36 segundos", " para caber no feedback da entrega.")],
    "A jornada do usuário funciona de ponta a ponta no computador e no celular.",
)

# ================================================================ 25 · MUTAÇÃO
test_slide(
    "Anexo · Teste 4/8", "Mutação: os testes realmente detectam?",
    "O código é alterado de propósito para ver se a suíte percebe.",
    [("79,44%", "mutação no front", "meta 80% · 72 sobreviventes"),
     ("86,84%", "mutação no chat", "10 sobreviventes"),
     ("82", "mutantes sobreviventes", "front + chat")],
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
    "Anexo · Teste 5/8", "Regressão: a suíte sente a mudança",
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
    "Anexo · Teste 6/8", "Carga: quanto o chat aguenta?",
    "Locust com 1, 2 e 4 réplicas, 50 usuários por instância.",
    [("1.225", "req/s", "com 4 réplicas"),
     ("0,98/0,95", "eficiência", "quase linear"),
     ("4 ms", "p95", "0 falhas na carga moderada")],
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
    "Anexo · Teste 7/8", "Mensageria: resiliência a falhas de fila",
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

# ================================================================ 29 · ESTÁTICA
test_slide(
    "Anexo · Teste 8/8", "Análise estática: o código sob a lupa",
    "PMD, ESLint e TypeScript antes de rodar a aplicação.",
    [("0", "erros de lint/tsc", "front e chat"),
     ("10", "violações PMD", "6 rides · 4 deliveries"),
     ("OK", "build de produção", "front compila")],
    ["Ferramenta", "Resultado"],
    [["PMD 7.3", "10 violações"],
     ["ESLint", "0 erros · 25 avisos"],
     ["TypeScript (tsc)", "0 erros"],
     ["Build de produção", "sucesso"]],
    [("PMD, ESLint e tsc", " no monólito, front e chat."),
     ("Sem erros de tipo ou lint", " no front/chat."),
     ("10 violações PMD", " de estilo e código morto.")],
    "Nenhuma violação de segurança ou correção; são dívidas de estilo e código morto, com correção localizada.",
    proof_color=AMBER_SOFT,
)

# ================================================================ 23 · LEITURA
s = new_slide("Anexo · Qualidade", "Como ler esses números",
              "O que os testes provam — e o que eles não provam.")
leituras = [
    ("Cobertura não é detecção",
     "98,5% de linhas no front, mas 79,4% de mutação. Os testes executam quase tudo e ainda deixam passar fronteiras.", TEAL),
    ("O gargalo era o gerador",
     "No pico, 12.390 req/s com 8 geradores; as réplicas ficaram em 68–73% de um core. O serviço não era o limite.", RGBColor(0x4C, 0x7F, 0xD9)),
    ("0 defeitos de produto",
     "As 15 falhas eram de ambiente ou de dados simulados. Todas registradas com causa e correção.", AMBER),
]
for i, (name, desc, accent) in enumerate(leituras):
    x = 0.62 + i * 4.06
    card(s, x, 1.85, 3.88, 3.3)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.85, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 2.08, 3.4, 0.55, name, size=13.5, color=NAVY, bold=True, line_spacing=1.1)
    add_text(s, x + 0.24, 2.75, 3.4, 1.9, desc, size=9.7, color=MUTED, line_spacing=1.35)

card(s, 0.62, 5.45, 12.09, 0.85, fill=NAVY, line=None)
add_text(s, 0.9, 5.6, 11.6, 0.5,
         "Resultado: 893 execuções · 877 sucessos · 98,32% de aprovação · 0 falhas de produto.",
         size=11, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
notes(s, "A leitura dos números: cobertura não é detecção; o gargalo de carga era o gerador, não o chat; e nenhuma "
         "das 15 falhas era defeito de produto. Os detalhes estão nos documentos 03 a 10.")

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
add_text(s, 0.95, 2.4, 8.4, 1.1,
         "O Raiji usa o caminho que já existe para levar pessoas e coisas — "
         "com preço justo, confiança e uma experiência simples.",
         size=15, color=RGBColor(0xC9, 0xD6, 0xDF), line_spacing=1.45)
shape(s, MSO_SHAPE.RECTANGLE, 0.97, 3.75, 1.1, 0.06, fill=LIME, line=None)

destaques = [("Proposta clara", "pessoas e carga no mesmo caminho"),
             ("Produto funcionando", "caronas, entregas, conversa e dinheiro"),
             ("Próximos passos", "cuidados e melhorias já priorizados")]
for i, (t, d) in enumerate(destaques):
    x = 0.95 + i * 3.0
    shape(s, MSO_SHAPE.RECTANGLE, x, 4.1, 0.04, 1.0, fill=TEAL, line=None)
    add_text(s, x + 0.18, 4.05, 2.7, 0.3, t, size=13, color=WHITE, bold=True)
    add_text(s, x + 0.18, 4.41, 2.65, 0.65, d, size=9.5, color=RGBColor(0x9F, 0xB4, 0xC4), line_spacing=1.25)

add_text(s, 0.95, 5.6, 8.0, 0.3, "RESUMO", size=8.5, color=TEAL, bold=True)
add_text(s, 0.95, 5.9, 8.6, 0.7,
         "4 públicos  ·  42 casos de uso  ·  893 testes  ·  98,32% de aprovação  ·  0 falhas de produto",
         size=10.5, color=RGBColor(0xC9, 0xD6, 0xDF), line_spacing=1.4)
add_text(s, 0.95, 6.7, 8.0, 0.3, "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme", size=10,
         color=WHITE, bold=True)
add_text(s, 8.6, 6.7, 4.0, 0.3, "Perguntas?", size=16, color=LIME, bold=True, align=PP_ALIGN.RIGHT)
notes(s, "Fechamento. O Raiji propõe usar o caminho que já existe para levar pessoas e coisas, com preço justo e confiança. "
         "O produto já funciona em caronas, entregas, conversa e dinheiro; os próximos passos estão priorizados. Obrigado.")

# ---------------------------------------------------------------- save
prs.core_properties.title = "Raiji — Apresentação do Projeto Integrador"
prs.core_properties.subject = "Mobilidade e entregas no mesmo caminho"
prs.core_properties.author = "Alan David; Pablo Murilo; Fabricio Guilherme"
prs.core_properties.keywords = "Raiji, caronas, entregas, mobilidade, proposta"
out_dir = os.path.dirname(os.path.abspath(__file__))
pptx_path = os.path.join(out_dir, "Raiji-Apresentacao.pptx")
prs.save(pptx_path)
print("OK:", pptx_path, "slides:", len(prs.slides))
