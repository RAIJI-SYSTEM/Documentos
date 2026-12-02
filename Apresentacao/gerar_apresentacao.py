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

stats = [("4", "públicos conectados"), ("42", "casos de uso"),
         ("893", "testes realizados"), ("98,32%", "de aprovação")]
x0 = 0.95
for i, (v, l) in enumerate(stats):
    cx = x0 + i * 2.28
    shape(s, MSO_SHAPE.RECTANGLE, cx, 5.55, 0.035, 0.82, fill=TEAL, line=None)
    add_text(s, cx + 0.16, 5.52, 1.95, 0.45, v, size=25, color=WHITE, bold=True)
    add_text(s, cx + 0.16, 5.98, 1.95, 0.4, l, size=9, color=RGBColor(0x9B, 0xAF, 0xBF))

add_text(s, 0.95, 6.85, 8.0, 0.3, "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme",
         size=10.5, color=RGBColor(0xDA, 0xE6, 0xEE), bold=True)
add_text(s, 9.3, 6.85, 3.4, 0.3, "Entrega final · 30/11/2026", size=10,
         color=RGBColor(0x9B, 0xAF, 0xBF), align=PP_ALIGN.RIGHT)
notes(s, "Abertura. O Raiji parte de uma ideia simples: o carro já vai. Se ele leva pessoas e também encomendas, "
         "o trajeto rende mais para todo mundo. Quatro públicos, 42 casos de uso e 893 testes depois, a proposta "
         "saiu do papel. Esta apresentação mostra o problema, a proposta, como funciona e o que já está pronto.")

# ================================================================ 02 · AGENDA
s = new_slide("Agenda", "O que vamos apresentar")
items = [
    ("01", "O problema", "Por que ainda é caro e desorganizado", "O CUSTO DE HOJE"),
    ("02", "A proposta", "Pessoas e carga no mesmo caminho", "O QUE O RAIJI FAZ DIFERENTE"),
    ("03", "O produto", "Como funciona, na prática, e por que é diferente", "JORNADA · HISTÓRIAS · POSICIONAMENTO"),
    ("04", "O que já funciona", "Produto construído e qualidade medida", "O QUE ESTÁ PRONTO"),
    ("05", "Negócio e equipe", "Como pode se sustentar e quem construiu", "HIPÓTESES E PESSOAS"),
    ("06", "O que falta", "Cuidados, melhorias e próximos passos", "SEM ESCONDER NADA"),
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
notes(s, "Cinco blocos e as perguntas. A primeira metade explica a proposta; a segunda mostra o que já funciona e o que falta.")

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

# ================================================================ 09 · POSICIONAMENTO
s = new_slide("03 · Posicionamento", "Onde o Raiji se posiciona",
              "Entre a carona informal e a logística tradicional — com pessoas e carga no mesmo lugar.")
card(s, 0.62, 1.8, 7.35, 4.55, fill=LIGHT)

# eixos
arrow(s, 1.4, 5.55, 7.6, 5.55, color=RGBColor(0xA9, 0xB8, 0xC3), width=1.3)
arrow(s, 1.4, 5.55, 1.4, 1.95, color=RGBColor(0xA9, 0xB8, 0xC3), width=1.3)
add_text(s, 0.68, 1.95, 0.62, 0.5, "ORGANIZADO\nE SEGURO", size=6.6, color=MUTED, bold=True, line_spacing=1.1)
add_text(s, 0.68, 5.2, 0.62, 0.25, "INFORMAL", size=6.8, color=MUTED, bold=True)
add_text(s, 1.4, 5.66, 2.4, 0.22, "SÓ PESSOAS", size=7.4, color=MUTED, bold=True)
add_text(s, 5.15, 5.66, 2.45, 0.22, "PESSOAS + CARGA", size=7.4, color=MUTED, bold=True, align=PP_ALIGN.RIGHT)

# pontos
pontos = [
    ("App de corrida", 2.85, 2.75, 0.18, RGBColor(0x4C, 0x7F, 0xD9), "app organiza, mas só leva pessoas"),
    ("Carona informal", 2.45, 4.85, 0.18, RGBColor(0x8F, 0xA5, 0xB6), "aproveita o trajeto, mas sem confiança"),
    ("Motoboy", 5.95, 4.45, 0.18, AMBER, "leva carga, mas de forma informal"),
    ("Transportadora", 5.15, 2.95, 0.18, RGBColor(0x8F, 0xA5, 0xB6), "leva carga, mas não leva pessoas"),
]
for name, x, y, d, color, sub in pontos:
    shape(s, MSO_SHAPE.OVAL, x, y, d, d, fill=color, line=WHITE, line_w=1.5)
    add_text(s, x - 0.7, y - 0.27, 1.75, 0.22, name, size=8.2, color=NAVY, bold=True, align=PP_ALIGN.CENTER)

shape(s, MSO_SHAPE.OVAL, 6.5, 2.15, 0.26, 0.26, fill=TEAL, line=WHITE, line_w=2)
add_text(s, 6.2, 2.45, 1.5, 0.28, "Raiji", size=12, color=TEAL_DARK, bold=True, align=PP_ALIGN.CENTER)

# painel lateral
add_text(s, 8.2, 1.86, 4.4, 0.25, "O ESPAÇO QUE NINGUÉM OCUPA", size=8.5, color=MUTED, bold=True)
add_bullets(s, 8.2, 2.22, 4.4, 2.5, [
    ("App de corrida", " — organiza a viagem, mas só leva pessoas."),
    ("Motoboy e transportadora", " — levam carga, mas não aproveitam o trajeto de quem já viaja."),
    ("Carona informal", " — aproveita o trajeto, mas sem confiança nem registro."),
], size=10, space_after=8)

card(s, 8.2, 4.35, 4.45, 1.3, fill=NAVY, line=None)
add_text(s, 8.42, 4.5, 4.0, 1.0,
         [("O Raiji junta o que hoje está separado: ", {"size": 10, "color": RGBColor(0xC3, 0xD2, 0xDC)}),
          ("confiança de app + capacidade de carga, no mesmo caminho.", {"size": 10, "color": WHITE, "bold": True})],
         line_spacing=1.35)
add_text(s, 0.62, 6.45, 12.09, 0.22, "Posicionamento qualitativo, sem dados de mercado.",
         size=7.8, color=MUTED)
notes(s, "Este é um mapa qualitativo, não um estudo de mercado. No eixo horizontal, vai de quem só leva pessoas "
         "a quem leva pessoas e carga. No vertical, do informal ao organizado. O app de corrida está em cima à esquerda: "
         "organizado, mas só pessoas. Motoboy e transportadora embaixo à direita: carga, mas sem aproveitar o trajeto. "
         "A carona informal embaixo à esquerda. O canto superior direito — organizado e com pessoas + carga — é o espaço "
         "que o Raiji quer ocupar.")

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
s = new_slide("04 · Qualidade", "Qualidade: o que foi testado",
              "A pergunta não é só “funciona?”, mas “funciona em todas as situações importantes?”.")
kpis = [("893", "testes realizados", "cobrindo as funções principais"),
        ("98,32%", "de aprovação", "877 de 892 testes"),
        ("26/26", "jornadas completas", "no computador e no celular"),
        ("0", "falhas de produto", "nenhum defeito no sistema")] 
for i, (v, l, sub) in enumerate(kpis):
    kpi(s, 0.62 + i * 3.09, 1.8, 2.92, 1.3, v, l, sub)

card(s, 0.62, 3.45, 6.2, 2.6, fill=LIGHT)
add_text(s, 0.85, 3.62, 5.7, 0.25, "O QUE FOI TESTADO", size=8.5, color=MUTED, bold=True)
add_bullets(s, 0.85, 3.95, 5.65, 1.9, [
    ("Cada função tem seu teste.", " As regras de preço, capacidade, entrega e acesso são verificadas separadamente."),
    ("As jornadas principais foram feitas como um usuário faria,", " no computador e no celular."),
    ("As falhas foram registradas", " com causa e correção — nenhuma foi escondida."),
], size=9.8, space_after=6)

card(s, 6.95, 3.45, 5.75, 2.6, fill=AMBER_SOFT, line=RGBColor(0xF0, 0xDA, 0xB4))
add_text(s, 7.2, 3.62, 5.2, 0.25, "AS 15 FALHAS", size=8.5, color=RGBColor(0x9A, 0x6B, 0x12), bold=True)
add_text(s, 7.2, 3.98, 5.2, 0.5, "Nenhuma era defeito do produto.", size=16, color=NAVY, bold=True)
add_text(s, 7.2, 4.55, 5.2, 1.2,
         "Eram de ambiente ou de dados simulados nos testes. Cada uma foi diagnosticada e tem correção pontual.",
         size=10, color=MUTED, line_spacing=1.35)
notes(s, "893 testes, 98,32% de aprovação, 26 jornadas completas e zero defeitos de produto. As 15 falhas eram de "
         "ambiente ou de dados simulados. O importante não é o número bonito: é que as jornadas principais foram testadas "
         "como um usuário faria, no computador e no celular.")

# ================================================================ 13 · NEGÓCIO
s = new_slide("05 · Negócio", "Como o Raiji pode se sustentar",
              "Hipóteses de receita para validar — nada disso é cobrado hoje.")
negocios = [
    ("Comissão por transação", "Pequena taxa sobre caronas e entregas concluídas.", TEAL),
    ("Plano para empresas", "Assinatura para contas PJ: equipe, fretes e comprovantes.", TEAL),
    ("Destaque no mural", "Visibilidade paga para pedidos urgentes ou recorrentes.", AMBER),
    ("Anúncios locais", "Espaços de comércio da região dentro do app.", AMBER),
]
for i, (name, desc, accent) in enumerate(negocios):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.16
    y = 1.85 + row * 1.55
    card(s, x, y, 5.93, 1.38)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.15, 0.05, 1.08, fill=accent, line=None)
    add_text(s, x + 0.28, y + 0.16, 4.3, 0.3, name, size=13.2, color=NAVY, bold=True)
    add_text(s, x + 0.28, y + 0.55, 5.0, 0.6, desc, size=9.8, color=MUTED, line_spacing=1.3)
    add_text(s, x + 4.55, y + 0.18, 1.1, 0.22, "HIPÓTESE", size=7, color=MUTED, bold=True, align=PP_ALIGN.RIGHT)

card(s, 0.62, 5.02, 12.09, 1.25, fill=LIGHT)
add_text(s, 0.85, 5.14, 2.6, 0.22, "CUSTO DE OPERAÇÃO HOJE", size=7.6, color=MUTED, bold=True)
add_text(s, 0.85, 5.38, 4.6, 0.55, "~US$ 39–43/mês para dois ambientes.", size=11, color=NAVY, bold=True)
add_text(s, 6.3, 5.14, 2.6, 0.22, "PRÓXIMO TESTE", size=7.6, color=MUTED, bold=True)
add_text(s, 6.3, 5.38, 6.1, 0.6, "Conversar com usuários e empresas para medir a disposição a pagar.",
         size=10.2, color=INK, line_spacing=1.25)
add_text(s, 0.62, 6.45, 12.09, 0.22,
         "Nenhuma fonte de receita está implementada; são caminhos a validar com o mercado.",
         size=8, color=MUTED)
notes(s, "O projeto não cobra nada hoje. Estas são hipóteses de receita: comissão por transação, plano para empresas, "
         "destaque no mural e anúncios locais. O custo atual de operação é de cerca de 39 a 43 dólares por mês. "
         "O próximo passo é conversar com usuários e empresas para saber o que estariam dispostos a pagar.")

# ================================================================ 14 · EQUIPE
s = new_slide("05 · Equipe", "Quem construiu o Raiji",
              "Três integrantes, três frentes, um produto integrado.")
equipe = [
    ("Alan David", "Entregas, fretes, usuários e reservas", "Cronograma e indicadores"),
    ("Pablo Murilo", "App, login, chat e pagamentos", "Comunicação e demonstrações"),
    ("Fabricio Guilherme", "Caronas, estabilidade e qualidade", "Riscos, qualidade e mudanças"),
]
for i, (name, frente, gestao) in enumerate(equipe):
    x = 0.62 + i * 4.06
    card(s, x, 1.85, 3.88, 2.65)
    shape(s, MSO_SHAPE.OVAL, x + 0.24, 2.05, 0.5, 0.5, fill=TEAL_SOFT, line=None)
    add_text(s, x + 0.24, 2.14, 0.5, 0.3, f"0{i+1}", size=10, color=TEAL_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.24, 2.68, 3.4, 0.32, name, size=15, color=NAVY, bold=True)
    add_text(s, x + 0.24, 3.08, 3.4, 0.55, frente, size=10.3, color=MUTED, line_spacing=1.3)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.24, 3.82, 3.35, 0.012, fill=BORDER, line=None)
    add_text(s, x + 0.24, 3.96, 3.4, 0.2, "TAMBÉM NA GESTÃO", size=6.8, color=MUTED, bold=True)
    add_text(s, x + 0.24, 4.18, 3.4, 0.3, gestao, size=8.8, color=TEAL_DARK, bold=True)

# linha do tempo
shape(s, MSO_SHAPE.RECTANGLE, 0.8, 5.22, 11.75, 0.025, fill=BORDER, line=None)
fases = [("SET", "Planejamento"), ("OUT", "Construção"), ("NOV", "Qualidade"), ("29–30/11", "Entrega")]
for i, (when, name) in enumerate(fases):
    x = 0.7 + i * 3.0
    shape(s, MSO_SHAPE.OVAL, x + 0.02, 5.13, 0.2, 0.2, fill=(TEAL if i < 3 else LIME), line=WHITE, line_w=1.5)
    add_text(s, x, 4.86, 2.2, 0.22, when, size=8, color=MUTED, bold=True)
    add_text(s, x, 5.42, 2.5, 0.25, name, size=10.5, color=NAVY, bold=True)

add_text(s, 0.62, 6.15, 12.09, 0.25,
         "166 commits  ·  50 atividades de gestão  ·  entrega final em 30/11/2026",
         size=9, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "O projeto foi feito por três pessoas com frentes complementares: Alan em entregas, fretes e usuários; "
         "Pablo no app, login, chat e pagamentos; Fabricio em caronas, estabilidade e qualidade. A gerência foi "
         "compartilhada. Foram cerca de três meses, de setembro a 30 de novembro, com 166 commits.")

# ================================================================ 15 · O QUE FALTA
s = new_slide("06 · O que falta", "O que ainda precisa melhorar",
              "Nada escondido: os pontos conhecidos e o que faremos com eles.")
faltas = [
    ("Ajustar 15 testes", "Falharam por dados simulados. Nenhum defeito de produto; a correção é pontual.", TEAL),
    ("Proteção para uso público", "Hoje o ambiente é local. Antes de abrir: conexão segura, controle de acesso e senhas protegidas.", TEAL),
    ("Avisos que podem se perder", "Se o mensageiro cair no momento do envio, um aviso pode não chegar. Vamos criar uma fila de segurança.", AMBER),
    ("Backup e publicação", "Cópias automáticas dos dados e todos os serviços no mesmo processo de publicação.", AMBER),
]
for i, (name, desc, accent) in enumerate(faltas):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.16
    y = 1.85 + row * 1.7
    card(s, x, y, 5.93, 1.52)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.16, 0.05, 1.18, fill=accent, line=None)
    add_text(s, x + 0.28, y + 0.18, 4.9, 0.3, name, size=12.5, color=NAVY, bold=True)
    add_text(s, x + 0.28, y + 0.55, 5.0, 0.85, desc, size=9.6, color=MUTED, line_spacing=1.3)
    add_text(s, x + 5.2, y + 0.18, 0.5, 0.25, f"0{i+1}", size=8.5, color=MUTED, bold=True, align=PP_ALIGN.RIGHT)

card(s, 0.62, 5.4, 12.09, 0.85, fill=LIGHT)
add_text(s, 0.85, 5.55, 11.6, 0.55,
         [("A regra é simples:  ", {"bold": True, "size": 10.5, "color": TEAL_DARK}),
          ("se está aberto, está dito. Se está dito, tem prazo e responsável. Não vendemos o que ainda não está pronto.",
           {"size": 10, "color": MUTED})], line_spacing=1.3)
notes(s, "Quatro pontos conhecidos: testes a ajustar, proteção para uso público, avisos que podem se perder e backup/publicação. "
         "Nenhum é surpresa e todos têm ação. A postura é de transparência: o que não está pronto está escrito.")

# ================================================================ 13 · PRÓXIMOS PASSOS
s = new_slide("06 · Próximos passos", "Para onde o Raiji vai",
              "A ordem segue o risco: primeiro o que protege, depois o que encanta, por fim o que escala.")
horizontes = [
    ("AGORA", "Base redonda", "0–3 meses", TEAL, [
        "Ajustar os testes",
        "Publicação automática",
        "Backup dos dados",
        "Proteção e acessos"]),
    ("EM SEGUIDA", "Experiência completa", "3–9 meses", RGBColor(0x4C, 0x7F, 0xD9), [
        "Código de embarque",
        "Comprovante com foto",
        "Acompanhamento público",
        "Caronas fixas"]),
    ("DEPOIS", "Crescer", "9+ meses", AMBER, [
        "Aplicativo iOS",
        "Sugestões inteligentes",
        "Mais capacidade",
        "Alta disponibilidade"]),
]
for i, (when, name, prazo, accent, itens) in enumerate(horizontes):
    x = 0.62 + i * 4.06
    card(s, x, 1.9, 3.88, 3.55)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.9, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 2.08, 2.2, 0.22, when, size=8.5, color=(RGBColor(0x9A, 0x6B, 0x12) if i == 2 else accent), bold=True)
    add_text(s, x + 0.24, 2.33, 2.1, 0.22, prazo, size=8, color=MUTED)
    add_text(s, x + 0.24, 2.62, 3.4, 0.55, name, size=14, color=NAVY, bold=True, line_spacing=1.1)
    add_bullets(s, x + 0.24, 3.25, 3.4, 1.9, itens, size=9.6, bullet="· ", space_after=7,
                bullet_color=(RGBColor(0x9A, 0x6B, 0x12) if i == 2 else accent))
    if i < 2:
        add_text(s, x + 3.87, 3.42, 0.2, 0.3, "›", size=20, color=TEAL,
                 bold=True, align=PP_ALIGN.CENTER)
    footer = ["Proteger", "Encantar", "Escalar"][i]
    add_text(s, x + 0.24, 5.02, 3.4, 0.25, footer.upper(), size=7.5,
             color=(RGBColor(0x9A, 0x6B, 0x12) if i == 2 else accent), bold=True)

card(s, 0.62, 5.75, 12.09, 0.85, fill=LIGHT)
add_text(s, 0.85, 5.9, 11.6, 0.55,
         "Primeiro o que protege a operação; depois o que completa a experiência; por último o que faz crescer. "
         "Os itens já estão mapeados e priorizados.", size=10, color=MUTED, line_spacing=1.3)
notes(s, "Três horizontes. Agora: base redonda, testes, publicação, backup e proteção. Em seguida: código de embarque, "
         "comprovante com foto, acompanhamento e caronas fixas. Depois: iOS, sugestões inteligentes, mais capacidade e "
         "alta disponibilidade. A ordem é por risco, não por vontade.")

# ================================================================ 14 · CONCLUSÃO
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
