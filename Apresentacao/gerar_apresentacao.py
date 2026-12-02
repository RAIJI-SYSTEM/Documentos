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
# faixas decorativas
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.12, H, fill=TEAL, line=None)
for i, (cx, cy, d, alpha) in enumerate([(11.3, 1.0, 3.6, 10), (12.2, 5.6, 2.6, 8), (10.4, 6.7, 1.8, 7)]):
    c = shape(s, MSO_SHAPE.OVAL, cx, cy, d, d, fill=TEAL, line=None)
    c.fill.fore_color.rgb = TEAL
    srgb = c.fill.fore_color._xFill.find(qn("a:srgbClr"))
    a = etree.SubElement(srgb, qn("a:alpha")); a.set("val", str(alpha * 1000))

add_text(s, 0.95, 1.0, 8.5, 0.3, "PROJETO INTEGRADOR · 2026", size=10.5,
         color=TEAL, bold=True)
add_text(s, 0.92, 1.45, 8.0, 1.5, "Raiji", size=86, color=WHITE, bold=True,
         line_spacing=0.9)
add_text(s, 0.95, 3.0, 8.2, 0.5,
         "Caronas, encomendas e fretes em uma única plataforma",
         size=22, color=RGBColor(0xDA, 0xE6, 0xEE), line_spacing=1.1)
shape(s, MSO_SHAPE.RECTANGLE, 0.97, 3.75, 1.1, 0.06, fill=LIME, line=None)
add_text(s, 0.95, 3.98, 7.9, 1.0,
         "A proposta: transformar trajetos em caronas, entregas e renda — "
         "com confiança de ponta a ponta.",
         size=13, color=RGBColor(0xA9, 0xBC, 0xCB), line_spacing=1.4)

# chips de destaque
stats = [("4", "públicos conectados"), ("42", "casos de uso"),
         ("893", "execuções automatizadas"), ("98,32%", "de sucesso")]
x0 = 0.95
for i, (v, l) in enumerate(stats):
    cx = x0 + i * 2.28
    shape(s, MSO_SHAPE.RECTANGLE, cx, 5.55, 0.035, 0.82, fill=TEAL, line=None)
    add_text(s, cx + 0.16, 5.52, 1.95, 0.45, v, size=25, color=WHITE, bold=True)
    add_text(s, cx + 0.16, 5.98, 1.95, 0.4, l, size=9, color=RGBColor(0x9B, 0xAF, 0xBF))

add_text(s, 0.95, 6.85, 8.0, 0.3,
         "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme", size=10.5,
         color=RGBColor(0xDA, 0xE6, 0xEE), bold=True)
add_text(s, 9.3, 6.85, 3.4, 0.3, "Entrega final · 30/11/2026", size=10,
         color=RGBColor(0x9B, 0xAF, 0xBF), align=PP_ALIGN.RIGHT)
notes(s, "Abertura (1 min). O Raiji propõe uma coisa simples e ambiciosa: usar o trajeto que já acontece para "
         "levar pessoas e carga, com confiança e preço justo. Quatro públicos, 42 casos de uso. "
         "Os números da capa mostram que a proposta não ficou no papel: 893 execuções e 98,32% de sucesso.")

# ================================================================ 02 · AGENDA
s = new_slide("Agenda", "O que vamos apresentar")
items = [
    ("01", "Contexto e proposta", "Do problema ao valor: por que caronas e cargas juntas", "O QUE O RAIJI PROPÕE"),
    ("02", "Públicos e jornada", "Quem usa, como a experiência acontece e três histórias concretas", "4 PERSONAS · 5 MOMENTOS · 3 CENÁRIOS"),
    ("03", "Diferenciais e produto", "O que só o Raiji faz, módulos e garantias da proposta", "42 CASOS DE USO"),
    ("04", "Arquitetura", "Como a proposta se sustenta em três serviços", "C4 · STACK · DADOS"),
    ("05", "Qualidade e operação", "Evidências de que a proposta funciona na prática", "893 EXECUÇÕES"),
    ("06", "Gestão e evolução", "Prazos, custos, riscos e para onde a proposta vai", "TRANSPARÊNCIA E ROADMAP"),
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
notes(s, "Roteiro rápido: contexto e proposta, públicos e jornada, diferenciais e produto, arquitetura, "
         "qualidade/operação e gestão/evolução. A primeira metade explica o que o Raiji propõe; a segunda mostra "
         "que a proposta funciona e o que falta para evoluí-la.")

# ================================================================ 03 · PROBLEMA
s = new_slide("01 · Contexto", "Deslocar pessoas e coisas ainda é caro e desorganizado",
              "O veículo já vai; o problema é organizar quem vai junto e o que vai junto.")
# left card
card(s, 0.62, 1.82, 5.85, 3.25, fill=LIGHT)
add_text(s, 0.92, 2.05, 5.2, 0.3, "O PROBLEMA", size=9.5, color=RED, bold=True)
add_bullets(s, 0.92, 2.42, 5.25, 2.45, [
    ("Custo alto de deslocamento", " — viagens com assentos vazios e despesas que poderiam ser divididas."),
    ("Caronas sem confiança", " — pouca informação sobre bagagem, motorista e trajeto."),
    ("Envio de encomendas caro", " — sem alternativa barata para volumes pequenos e médios."),
    ("Carga viajando sem controle", " — vans e motoristas levam pacotes sem rastreio organizado."),
], size=12, space_after=8)

# right card
card(s, 6.82, 1.82, 5.89, 3.25, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 7.12, 2.05, 5.2, 0.3, "A PROPOSTA", size=9.5, color=TEAL_DARK, bold=True)
add_bullets(s, 7.12, 2.42, 5.25, 2.45, [
    ("Uma plataforma, quatro públicos", " — passageiro, motorista, remetente e empresa."),
    ("Caronas com reserva e pagamento", " — bagagem, aceite, estorno e repasse no servidor."),
    ("Entregas integradas ao percurso", " — encomenda na carona, mural da região e frete PJ."),
    ("Confiança operacional", " — identidade Keycloak, chat, notificações e códigos de coleta."),
], size=12, space_after=8)

# value strip
add_text(s, 0.62, 5.3, 2.5, 0.25, "VALOR GERADO", size=9, color=MUTED, bold=True)
vals = [("Dividir custos", "despesas compartilhadas"), ("Renda extra", "para motoristas"),
        ("Menos viagens vazias", "melhor uso do veículo"), ("Logística acessível", "para pessoas e PJ")]
for i, (t, d) in enumerate(vals):
    x = 0.62 + i * 3.09
    card(s, x, 5.62, 2.92, 0.92)
    add_text(s, x + 0.18, 5.74, 2.6, 0.26, t, size=11.5, color=NAVY, bold=True)
    add_text(s, x + 0.18, 6.04, 2.6, 0.24, d, size=9, color=MUTED)
notes(s, "O problema tem duas faces: mobilidade cara e logística informal. A proposta une as duas jornadas "
         "no mesmo veículo. O diferencial não é só a carona: a carga viaja com as pessoas, com controle e confiança.")

# ================================================================ 04 · PROPOSTA DE VALOR
s = new_slide("01 · Proposta", "Uma plataforma, dois fluxos: pessoas e carga",
              "Não é só dividir a viagem: é reaproveitar o espaço ocioso e dar confiança ao que viaja junto.")
pilares = [
    ("01", "Aproveitar o trajeto", "Assentos vazios viram caronas; o espaço ocioso vira entrega. Cada viagem rende mais sem sair do caminho.", TEAL),
    ("02", "Gerar renda", "O motorista divide despesas e recebe por entregas; a empresa acessa frete sem manter frota própria.", TEAL),
    ("03", "Criar confiança", "Identidade, CNH, pagamento no servidor, códigos e chat reduzem o acordo informal e o risco.", AMBER),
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
    ("De viagens isoladas", "para uma rede de caronas e entregas"),
    ("De acordos informais", "para pagamento, código e histórico"),
    ("De frete caro", "para capacidade ociosa reaproveitada"),
]
for i, (de, para) in enumerate(mudancas):
    x = 0.62 + i * 4.06
    card(s, x, 4.7, 3.88, 0.92, fill=LIGHT)
    add_text(s, x + 0.2, 4.78, 3.45, 0.22, de.upper(), size=7.4, color=MUTED, bold=True)
    add_text(s, x + 0.2, 5.02, 3.45, 0.45, para, size=9.8, color=NAVY, bold=True, line_spacing=1.2)

card(s, 0.62, 5.85, 12.09, 0.75, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 0.9, 5.99, 11.6, 0.45,
         [("Em uma frase:  ", {"bold": True, "color": TEAL_DARK, "size": 11}),
          ("cada trajeto já existe — o Raiji organiza quem vai junto, o que vai junto e quanto cada parte ganha com isso.",
           {"size": 11, "color": INK})], line_spacing=1.25)
notes(s, "O coração da proposta: a viagem já acontece. O Raiji não cria demanda nova, ele organiza a capacidade ociosa "
         "do veículo — assentos e espaço de carga. Isso gera economia para quem viaja, renda para quem dirige e "
         "logística acessível para quem envia. A confiança é o terceiro pilar: sem ela, nenhum dos outros dois escala.")

# ================================================================ 05 · PERSONAS / ESCOPO
s = new_slide("02 · Públicos", "Quatro personas, um fluxo integrado",
              "PWA web e Android (Capacitor); administração via painéis e papéis no Keycloak.")
personas = [
    ("Passageiro", "Busca, reserva e paga a carona", ["Buscar por origem/destino", "Reservar com bagagem", "Conversar e avaliar"],
     "Busca → reserva → pagamento"),
    ("Motorista", "Publica, aceita e realiza", ["Cadastrar CNH e veículo", "Publicar carona e aceitar", "Receber repasse"],
     "Publica → aceita → repasse"),
    ("Remetente", "Envia encomendas", ["Criar encomenda", "Publicar no mural", "Confirmar com código"],
     "Cria → publica → confirma"),
    ("Empresa (PJ)", "Contrata fretes", ["Publicar frete", "Gerenciar membros", "Acompanhar entregas"],
     "Frete → membros → entrega"),
]
for i, (name, role, bullets, journey) in enumerate(personas):
    x = 0.62 + i * 3.09
    card(s, x, 1.95, 2.92, 3.15)
    shape(s, MSO_SHAPE.OVAL, x + 0.22, 2.15, 0.5, 0.5, fill=TEAL_SOFT, line=None)
    add_text(s, x + 0.22, 2.24, 0.5, 0.3, f"0{i+1}", size=11, color=TEAL_DARK,
             bold=True, align=PP_ALIGN.CENTER)
    add_text(s, x + 0.22, 2.78, 2.5, 0.3, name, size=15, color=NAVY, bold=True)
    add_text(s, x + 0.22, 3.08, 2.5, 0.45, role, size=9.5, color=MUTED, line_spacing=1.2)
    add_bullets(s, x + 0.22, 3.58, 2.55, 1.3, bullets, size=9.5, space_after=4)
    add_text(s, x + 0.22, 4.55, 2.55, 0.25, journey.upper(), size=7.4, color=TEAL_DARK, bold=True)

# escopo
card(s, 0.62, 5.3, 5.95, 1.28, fill=LIGHT)
add_text(s, 0.85, 5.43, 2.0, 0.25, "DENTRO DO MVP", size=8.5, color=TEAL_DARK, bold=True)
add_text(s, 0.85, 5.7, 5.5, 0.75,
         "Identidade e perfis · caronas e reservas · pagamentos e repasses · "
         "encomendas, mural e frete · chat e anexos · push · observabilidade.",
         size=10, color=INK, line_spacing=1.3)
card(s, 6.76, 5.3, 5.95, 1.28, fill=AMBER_SOFT, line=RGBColor(0xF0, 0xDA, 0xB4))
add_text(s, 6.99, 5.43, 4.5, 0.25, "FORA DO ESCOPO (DECLARADO)", size=8.5, color=RGBColor(0x9A, 0x6B, 0x12), bold=True)
add_text(s, 6.99, 5.7, 5.5, 0.75,
         "PIN de embarque · linhas recorrentes · POD · rastreio público · desvio de rota · "
         "IA/recomendações · iOS · produção com SLA e HA.",
         size=10, color=INK, line_spacing=1.3)
notes(s, "Quatro personas com jornadas que se cruzam: o passageiro reserva o assento, o motorista publica, "
         "o remetente usa o mesmo percurso e a empresa contrata frete. O escopo foi cortado de forma explícita: "
         "o que está fora não foi implementado e está documentado — não vendemos o que não existe.")

# ================================================================ 06 · JORNADA
s = new_slide("02 · Jornada", "A jornada é a mesma — muda o que vai junto",
              "Passageiro, remetente e empresa atravessam os mesmos cinco momentos; o motorista é o elo.")
etapas = [
    ("01", "Descobrir", "Motorista publica a rota; passageiro busca; remetente vê o mural da região.",
     "Filtros por origem, destino e região."),
    ("02", "Combinar", "Reserva com bagagem; a encomenda entra no percurso; o grupo de chat é criado.",
     "Capacidade e bagagem declaradas."),
    ("03", "Pagar", "Preço calculado no servidor; cupom, cobrança e estorno via Stripe.",
     "O app nunca define o valor pago."),
    ("04", "Executar", "Início e fim da carona; coleta e entrega com código e palavra-chave.",
     "Confirmação nos dois lados."),
    ("05", "Fechar", "Avaliação, histórico, repasse ao motorista e recompensas.",
     "Dinheiro e reputação registrados."),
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
        arrow(s, x + 2.31, 3.55, x + 2.43, 3.55, color=RGBColor(0xB9, 0xC8, 0xD3), width=1.5)

card(s, 0.62, 5.4, 12.09, 1.2, fill=LIGHT)
add_text(s, 0.85, 5.52, 1.2, 0.22, "OFERTA", size=7.6, color=MUTED, bold=True)
add_text(s, 0.85, 5.74, 3.5, 0.6, "Motorista (PF) e empresa (PJ)\noferecem trajeto e capacidade.",
         size=9.5, color=INK, line_spacing=1.25)
add_text(s, 4.55, 5.52, 1.2, 0.22, "DEMANDA", size=7.6, color=MUTED, bold=True)
add_text(s, 4.55, 5.74, 3.5, 0.6, "Passageiro e remetente\nprecisam ir ou enviar.",
         size=9.5, color=INK, line_spacing=1.25)
add_text(s, 8.25, 5.52, 1.5, 0.22, "O QUE CONECTA", size=7.6, color=MUTED, bold=True)
add_text(s, 8.25, 5.74, 4.2, 0.6, "Trajeto, capacidade e confiança —\no mesmo fluxo para carona, encomenda e frete.",
         size=9.5, color=INK, line_spacing=1.25)
notes(s, "A jornada foi desenhada para ser a mesma nos três casos: carona urbana, encomenda pequena e frete "
         "corporativo. O que muda é o objeto transportado; o que permanece é a sequência descobrir → combinar → "
         "pagar → executar → fechar. Em cada etapa existe uma garantia do produto, não só uma tela.")

# ================================================================ 07 · CENÁRIOS
s = new_slide("02 · Cenários", "Três histórias que a proposta precisa resolver",
              "A mesma plataforma, três intenções diferentes — e uma experiência consistente.")
cenarios = [
    ("CARONA URBANA", "Ana, passageira", TEAL,
     "Ana volta do trabalho e encontra uma carona que já ia para o mesmo bairro. Reserva dois assentos, divide o custo e combina o ponto de encontro pelo chat.",
     ["Busca por origem e destino", "Reserva com bagagem", "Pagamento e avaliação"],
     "Custo dividido e assento que ia vazio aproveitado."),
    ("ENCOMENDA", "Carlos, remetente", AMBER,
     "Carlos precisa enviar um pacote pequeno. Publica no mural da região e um motorista que já vai para o destino aceita a encomenda no percurso.",
     ["Mural por região", "Coleta com código", "Entrega com palavra-chave"],
     "Envio barato sem depender de transportadora."),
    ("FRETE PJ", "Empresa, CNPJ", RGBColor(0x4C, 0x7F, 0xD9),
     "Uma empresa precisa escoar uma carga. Publica o frete, acompanha pelos membros da conta e recebe o comprovante com o repasse registrado.",
     ["Frete exclusivo", "Membros e permissões", "Comprovante e repasse"],
     "Frete sem frota própria e comprovante no sistema."),
]
for i, (tag, persona, accent, historia, entregas, resultado) in enumerate(cenarios):
    x = 0.62 + i * 4.06
    card(s, x, 1.85, 3.88, 4.25)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.85, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 2.02, 2.6, 0.22, tag, size=8, color=(RGBColor(0x9A, 0x6B, 0x12) if i == 1 else accent), bold=True)
    add_text(s, x + 0.24, 2.3, 3.4, 0.28, persona, size=11.5, color=MUTED, bold=True)
    add_text(s, x + 0.24, 2.68, 3.4, 1.45, historia, size=9.3, color=INK, line_spacing=1.35)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.24, 4.28, 3.35, 0.012, fill=BORDER, line=None)
    add_text(s, x + 0.24, 4.4, 3.4, 0.22, "O QUE O RAIJI ENTREGA", size=7.4, color=MUTED, bold=True)
    add_bullets(s, x + 0.24, 4.68, 3.4, 0.9, entregas, size=8.8, bullet="· ", space_after=5,
                bullet_color=(RGBColor(0x9A, 0x6B, 0x12) if i == 1 else accent))
    add_text(s, x + 0.24, 5.55, 3.4, 0.45,
             [("Resultado: ", {"bold": True, "size": 8.2,
                               "color": (RGBColor(0x9A, 0x6B, 0x12) if i == 1 else TEAL_DARK)}),
              (resultado, {"size": 8.2, "color": MUTED})], line_spacing=1.2)

add_text(s, 0.62, 6.4, 12.09, 0.3,
         "Cenários ilustrativos derivados das histórias e casos de uso documentados. A necessidade muda; a confiança exigida é a mesma.",
         size=8.5, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "Três histórias para tornar a proposta concreta. Ana usa a capacidade ociosa de um carro que já ia para o bairro dela. "
         "Carlos usa o mesmo trajeto para enviar um pacote. A empresa usa a plataforma para escoar carga sem frota própria. "
         "Em todos os casos, o que muda é o objeto; o que permanece é a confiança no preço, no código e no repasse.")

# ================================================================ 08 · FUNCIONALIDADES
s = new_slide("03 · Produto", "Seis módulos cobrem a jornada inteira",
              "42 casos de uso, rastreados a requisitos, regras de negócio e testes.")
mods = [
    ("Conta e acesso", "UC01–UC08", "Login OIDC + PKCE, cadastro, perfil PF/PJ, veículos, CNH e contato.",
     "PerfilUsuarioApiIT · AutorizacaoAdminApiIT", TEAL),
    ("Caronas", "UC09–UC15", "Publicar, buscar com filtros, reservar, aceitar, cancelar, iniciar e finalizar.",
     "RideApiIT · RideSearchApiIT · CapacityLockApiIT", TEAL),
    ("Pagamentos", "UC16–UC20, UC32", "Stripe, cupom, estorno, repasse ao motorista e Pix.",
     "PaymentServiceTest · StripeRefundApiIT", TEAL),
    ("Entregas", "UC21–UC31", "Encomenda na carona, mural da região, frete PJ e códigos de coleta/entrega.",
     "EncomendaFluxoApiIT · DeliveryServiceTest", AMBER),
    ("Chat", "UC33–UC38", "Conversa direta, grupo da carona, anexos no S3, leitura e expiração.",
     "routes.test.ts · attachment-rules.test.ts", AMBER),
    ("Notificações e admin", "UC39–UC42", "Push via FCM, preferências, painéis administrativos e auditoria.",
     "NotificationServiceTest · message-events.test.ts", AMBER),
]
for i, (name, ucs, desc, evid, accent) in enumerate(mods):
    col, row = i % 3, i // 3
    x = 0.62 + col * 4.06
    y = 1.92 + row * 2.22
    card(s, x, y, 3.88, 2.02)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.2, 0.05, 1.62, fill=accent, line=None)
    add_text(s, x + 0.26, y + 0.2, 2.7, 0.3, name, size=14, color=NAVY, bold=True)
    add_text(s, x + 0.26, y + 0.54, 2.7, 0.25, ucs, size=8.5,
             color=accent if accent != AMBER else RGBColor(0x9A, 0x6B, 0x12), bold=True)
    add_text(s, x + 0.26, y + 0.88, 3.35, 0.62, desc, size=10.2, color=MUTED, line_spacing=1.28)
    add_text(s, x + 0.26, y + 1.58, 3.4, 0.2, "EVIDÊNCIA", size=7, color=MUTED, bold=True)
    add_text(s, x + 0.26, y + 1.76, 3.42, 0.2, evid, size=7.4, color=TEAL_DARK)

add_text(s, 0.62, 6.5, 12.1, 0.3,
         "42 casos de uso  ·  6 módulos  ·  31 diagramas de sequência  ·  modelo C4 em 6 níveis",
         size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "O produto cobre o ciclo completo: identidade, carona, pagamento, entrega, conversa e notificação. "
         "Os 42 casos de uso estão catalogados e ligados a requisitos e testes. O chat é um serviço separado "
         "porque tem ciclo de vida e carga diferentes do núcleo transacional.")

# ================================================================ 07 · DIFERENCIAIS
s = new_slide("03 · Diferenciais", "O que o Raiji faz que um app de carona comum não faz",
              "O diferencial nasce de tratar pessoas e carga como parte do mesmo trajeto.")
shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, 1.85, 5.55, 0.72, fill=LIGHT, line=BORDER, radius=0.08)
add_text(s, 0.85, 2.06, 5.1, 0.3, "APP DE CARONA COMUM", size=10, color=MUTED, bold=True)
shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.78, 1.85, 5.93, 0.72, fill=NAVY, line=None, radius=0.08)
add_text(s, 7.01, 2.06, 5.5, 0.3, "RAIJI", size=10, color=TEAL, bold=True)

comparativo = [
    ("Conecta motorista e passageiro", "Conecta passageiro, remetente, empresa e motorista"),
    ("Capacidade medida em assentos", "Capacidade de assentos + espaço de carga"),
    ("Pagamento e acordo fora da plataforma", "Pagamento, código e palavra-chave no fluxo"),
    ("Conversa individual, quando existe", "Chat direto + grupo da carona com anexos"),
    ("Receita da corrida", "Corrida, entrega, frete e repasse"),
]
for i, (comum, raiji) in enumerate(comparativo):
    y = 2.7 + i * 0.78
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, y, 5.55, 0.66, fill=WHITE, line=BORDER, radius=0.1)
    add_text(s, 0.85, y + 0.11, 5.05, 0.45, comum, size=9.6, color=MUTED, line_spacing=1.15)
    arrow(s, 6.22, y + 0.33, 6.72, y + 0.33, color=TEAL, width=1.6)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.78, y, 5.93, 0.66, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3), radius=0.1)
    add_text(s, 7.01, y + 0.11, 5.45, 0.45, raiji, size=9.8, color=NAVY, bold=True, line_spacing=1.15)

add_text(s, 0.62, 6.7, 12.09, 0.3,
         "Em vez de mais um app de corrida, o Raiji transforma o trajeto existente em infraestrutura de mobilidade e logística.",
         size=9.8, color=TEAL_DARK, bold=True, align=PP_ALIGN.CENTER)
notes(s, "A comparação não é com concorrente específico, é com a categoria: um app de carona comum conecta motorista "
         "e passageiro e para por aí. O Raiji adiciona carga, mural, frete PJ, códigos, chat de grupo e repasse. "
         "A tese é transformar o trajeto existente em infraestrutura de mobilidade e logística.")

# ================================================================ 09 · GARANTIAS
s = new_slide("03 · Garantias", "A confiança não é discurso: é regra no produto",
              "Cada promessa da proposta vira uma regra verificável — do preço ao código de entrega.")
garantias = [
    ("01", "Preço justo e previsível", "Preço, pagamento, cupom, estorno e repasse calculados no servidor. O app nunca informa quanto foi pago.", TEAL),
    ("02", "Capacidade real", "Assentos respeitam o veículo; a carga respeita o espaço disponível; a bagagem é declarada antes da reserva.", TEAL),
    ("03", "Entrega confirmada", "Código de coleta e palavra-chave que o motorista não conhece antes. Tentativa, cancelamento e estorno previstos.", AMBER),
    ("04", "Identidade e privacidade", "Papéis PF/PJ, CNH e CNPJ validados; conversas isoladas; anexos até 10 MB; acesso expira 3 dias após a carona.", AMBER),
]
for i, (num, name, desc, accent) in enumerate(garantias):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.16
    y = 1.85 + row * 1.62
    card(s, x, y, 5.93, 1.45)
    shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.16, 0.05, 1.13, fill=accent, line=None)
    add_text(s, x + 0.24, y + 0.16, 0.5, 0.22, num, size=8.5, color=TEAL, bold=True)
    add_text(s, x + 0.7, y + 0.14, 4.95, 0.28, name, size=13.2, color=NAVY, bold=True)
    add_text(s, x + 0.7, y + 0.48, 5.0, 0.8, desc, size=9.3, color=MUTED, line_spacing=1.3)

add_text(s, 0.62, 5.12, 5.0, 0.22, "PARCEIROS QUE VIABILIZAM A PROPOSTA", size=8, color=MUTED, bold=True)
integ = ["Keycloak", "Stripe", "Mapbox", "FCM", "Resend", "Infosimples", "BrasilAPI", "AdMob"]
for i, name in enumerate(integ):
    chip(s, 0.62 + i * 1.5, 5.38, 1.42, 0.32, name, fill=LIGHT, color=INK, size=8.3)

card(s, 0.62, 5.95, 12.09, 0.7, fill=TEAL_SOFT, line=RGBColor(0xC8, 0xE9, 0xE3))
add_text(s, 0.85, 6.07, 11.65, 0.45,
         [("Regra no servidor, não no aplicativo:  ", {"bold": True, "color": TEAL_DARK, "size": 10.5}),
          ("é isso que permite ao passageiro confiar no preço, ao motorista confiar no repasse e à empresa confiar na entrega.",
           {"size": 10.2, "color": INK})], line_spacing=1.25)
notes(s, "A proposta só se sustenta se a confiança for verificável. Por isso as regras críticas ficam no servidor: "
         "preço, capacidade, códigos e privacidade. O aplicativo não decide valor nem status de entrega. "
         "Keycloak, Stripe, Infosimples, BrasilAPI e os demais parceiros viabilizam identidade, dinheiro e validação.")

# ================================================================ 10 · ARQUITETURA
s = new_slide("04 · Arquitetura", "Três serviços, uma entrada única, dados separados")

# client / bff / kong
b1 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, 2.95, 1.85, 0.95, fill=NAVY, line=None, radius=0.08)
shape_text(b1, [("Cliente\n", {"bold": True, "size": 12}), ("PWA web · Android", {"size": 8.5, "color": RGBColor(0xB9, 0xCA, 0xD6)})], color=WHITE)
b2 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 2.9, 2.95, 1.8, 0.95, fill=WHITE, line=TEAL, line_w=1.4, radius=0.08)
shape_text(b2, [("BFF\n", {"bold": True, "size": 12, "color": NAVY}), ("Next.js 16 · React 19", {"size": 8.5, "color": MUTED})])
b3 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 5.08, 2.95, 1.4, 0.95, fill=TEAL_SOFT, line=TEAL, line_w=1.2, radius=0.08)
shape_text(b3, [("Kong\n", {"bold": True, "size": 12, "color": NAVY}), ("JWT · CORS · rotas", {"size": 8.5, "color": MUTED})])

# services
m = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 7.05, 1.9, 2.4, 1.05, fill=WHITE, line=BORDER, line_w=1.2, radius=0.07)
shape_text(m, [("Monólito modular\n", {"bold": True, "size": 12, "color": NAVY}), ("Java 21 · Spring Boot 3.5", {"size": 8.5, "color": MUTED})])
c = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 7.05, 4.05, 2.4, 1.05, fill=WHITE, line=BORDER, line_w=1.2, radius=0.07)
shape_text(c, [("Chat\n", {"bold": True, "size": 12, "color": NAVY}), ("Bun · Fastify 5", {"size": 8.5, "color": MUTED})])

# data stores
pg = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 10.15, 1.9, 2.55, 0.9, fill=LIGHT, line=BORDER, radius=0.06)
shape_text(pg, [("PostgreSQL / PostGIS", {"bold": True, "size": 10.5, "color": NAVY}), ("\ndomínio transacional", {"size": 8, "color": MUTED})])
mq = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 10.15, 3.12, 2.55, 0.8, fill=AMBER_SOFT, line=RGBColor(0xEB, 0xCF, 0x9B), radius=0.06)
shape_text(mq, [("RabbitMQ", {"bold": True, "size": 10.5, "color": NAVY}), ("\neventos + DLQ", {"size": 8, "color": RGBColor(0x8A, 0x60, 0x10)})])
mg = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 10.15, 4.15, 2.55, 0.9, fill=LIGHT, line=BORDER, radius=0.06)
shape_text(mg, [("MongoDB", {"bold": True, "size": 10.5, "color": NAVY}), ("\nconversas e mensagens", {"size": 8, "color": MUTED})])
s3 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 10.15, 5.3, 2.55, 0.7, fill=LIGHT, line=BORDER, radius=0.06)
shape_text(s3, [("S3 / RustFS", {"bold": True, "size": 10, "color": NAVY}), ("  mídia e documentos", {"size": 8, "color": MUTED})])

# keycloak
kc = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 4.55, 4.6, 1.6, 0.95, fill=WHITE, line=RGBColor(0xB9, 0xC8, 0xD3), radius=0.08)
shape_text(kc, [("Keycloak\n", {"bold": True, "size": 11, "color": NAVY}), ("identidade + eventos", {"size": 8, "color": MUTED})])

# arrows
arrow(s, 2.48, 3.42, 2.88, 3.42)
arrow(s, 4.71, 3.42, 5.06, 3.42)
arrow(s, 6.49, 3.2, 7.03, 2.55)
arrow(s, 6.49, 3.65, 7.03, 4.45)
arrow(s, 9.46, 2.38, 10.13, 2.35)
arrow(s, 9.46, 2.78, 10.13, 3.4)
arrow(s, 9.46, 4.38, 10.13, 3.85)
arrow(s, 9.46, 4.6, 10.13, 4.6)
arrow(s, 9.46, 5.02, 10.13, 5.55, dash=MSO_LINE_DASH_STYLE.DASH)
arrow(s, 5.42, 3.92, 5.42, 4.58, dash=MSO_LINE_DASH_STYLE.DASH)

# labels on arrows
label(s, 9.48, 2.08, 0.62, 0.2, "JDBC", size=7.5)
label(s, 9.48, 3.6, 0.62, 0.2, "AMQP", size=7.5)
label(s, 9.48, 4.95, 0.62, 0.2, "mídia", size=7.5)
label(s, 5.5, 4.15, 0.8, 0.2, "OIDC / JWKS", size=7.5, align=PP_ALIGN.LEFT)

# bottom strip: stack + leitura
card(s, 0.62, 6.1, 12.09, 0.82, fill=LIGHT)
stack_chips = ["Next.js/React", "Java 21/Spring", "Bun/Fastify", "PostgreSQL", "MongoDB",
               "RabbitMQ", "Keycloak", "Kong", "S3/RustFS", "Grafana"]
for i, name in enumerate(stack_chips):
    chip(s, 0.75 + i * 1.19, 6.18, 1.12, 0.25, name, fill=WHITE, color=INK, size=6.9)
add_text(s, 0.75, 6.5, 11.8, 0.3,
         [("Leitura  ", {"bold": True, "color": TEAL_DARK, "size": 7.8}),
          ("HTTPS → BFF → Kong valida o JWT → monólito ou chat · eventos no RabbitMQ · métricas no Prometheus/Grafana.",
           {"size": 7.8, "color": MUTED})], size=7.8)
notes(s, "Arquitetura em uma imagem: o cliente fala com o BFF Next.js, que esconde o Kong; o Kong roteia para o "
         "monólito Java ou para o chat em Bun. Keycloak emite tokens e publica eventos de usuário no RabbitMQ. "
         "Cada serviço tem seu armazenamento: Postgres para o domínio, Mongo para conversas, S3 para mídia. "
         "A decisão central foi monólito modular — evita microsserviços prematuros com um time de três pessoas.")

# ================================================================ 09 · QUALIDADE ESTRATÉGIA
s = new_slide("05 · Qualidade", "Quatro camadas de verificação, uma estratégia só",
              "A proposta só se sustenta se funcionar: pirâmide real, integração com Testcontainers e E2E enxuto.")
layers = [
    ("Unitário", "712", "Vitest · JUnit 5 · Mockito", "Regras de domínio, serviços e validações", TEAL),
    ("Integração", "155", "Testcontainers · Vitest", "Contratos reais com Postgres, Mongo, Rabbit e S3", TEAL),
    ("Sistema / E2E", "26", "Playwright · desktop + mobile", "Login OIDC, navegação, chat e fluxos críticos", RGBColor(0x4C, 0x7F, 0xD9)),
    ("Transversais", "4", "Locust · StrykerJS · regressão", "Carga, mutação, resiliência e quebra proposital", AMBER),
]
for i, (name, count, tools, desc, accent) in enumerate(layers):
    x = 0.62 + i * 3.09
    card(s, x, 1.95, 2.92, 2.65)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.95, 2.92, 0.06, fill=accent, line=None)
    add_text(s, x + 0.22, 2.14, 2.45, 0.28, name, size=12.5, color=NAVY, bold=True)
    add_text(s, x + 0.22, 2.48, 1.5, 0.5, count, size=26, color=accent if accent != AMBER else RGBColor(0x9A, 0x6B, 0x12), bold=True)
    add_text(s, x + 0.22, 3.02, 2.5, 0.24, tools, size=8, color=MUTED, bold=True)
    add_text(s, x + 0.22, 3.35, 2.5, 0.75, desc, size=9.3, color=MUTED, line_spacing=1.3)

extras = ["feedback em 1–2 min no CI", "140/155 passam (90,3%)",
          "26/26 em 36 s · 0 falhas", "0 falhas na carga moderada"]
for i, txt in enumerate(extras):
    x = 0.62 + i * 3.09
    add_text(s, x + 0.22, 4.12, 2.55, 0.3, txt, size=8.3,
             color=(RGBColor(0x9A, 0x6B, 0x12) if i == 3 else TEAL_DARK), bold=True)

# bottom band: critérios e evidências
card(s, 0.62, 4.88, 5.95, 1.75, fill=LIGHT)
add_text(s, 0.85, 5.05, 2.5, 0.25, "CRITÉRIOS DE SAÍDA", size=8.5, color=MUTED, bold=True)
add_bullets(s, 0.85, 5.35, 5.45, 1.15, [
    ("Cobertura mínima", " de 70% (front/chat) e 80% no monólito."),
    ("Gate no CI", " — JaCoCo ≥ 80% no raiz do monólito."),
    ("E2E dos fluxos críticos", " e mensageria com DLQ comprovada."),
], size=9.2, space_after=3)

card(s, 6.76, 4.88, 5.95, 1.75, fill=NAVY, line=None)
add_text(s, 6.99, 5.05, 5.5, 0.25, "PRINCÍPIO DA ENTREGA", size=8.5, color=TEAL, bold=True)
add_text(s, 6.99, 5.38, 5.45, 1.05,
         [("Evidência, não promessa.\n", {"bold": True, "size": 13, "color": WHITE}),
          ("Cada número tem log, relatório ou dashboard reproduzível — inclusive as falhas e metas não atingidas.",
           {"size": 9.5, "color": RGBColor(0xB9, 0xCA, 0xD6)})], line_spacing=1.3)
notes(s, "A estratégia tem quatro camadas. Unitários provam regras; integração prova contratos reais com containers; "
         "E2E prova a jornada do usuário; e as transversais medem o que cobertura não vê: carga, mutação e resiliência. "
         "O princípio é simples: cada número precisa de evidência reproduzível.")

# ================================================================ 10 · RESULTADOS
s = new_slide("05 · Qualidade", "893 execuções automatizadas, 98,32% de sucesso",
              "15 falhas — todas de teste/ambiente, nenhuma de produto. 1 teste ignorado.")
kpis = [("893", "execuções", "5 suítes automatizadas"), ("98,32%", "taxa de sucesso", "877 de 892"),
        ("26/26", "E2E", "desktop + mobile · 36 s"), ("90,3%", "ITs", "140 de 155 · Testcontainers")]
for i, (v, l, sub) in enumerate(kpis):
    kpi(s, 0.62 + i * 3.09, 1.78, 2.92, 1.3, v, l, sub)

# chart
chart_data = CategoryChartData()
chart_data.categories = ["E2E (Playwright)", "IT (Testcontainers)", "Monólito (JUnit)",
                         "Chat (Vitest)", "Front (Vitest)"]
chart_data.add_series("Execuções", (26, 155, 340, 134, 238))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.62), Inches(3.35),
                        Inches(7.55), Inches(3.3), chart_data)
ch = gf.chart
style_chart(ch, 10)
ch.has_legend = False
ch.has_title = False
plot = ch.plots[0]
plot.gap_width = 55
plot.has_data_labels = True
dl = plot.data_labels
dl.font.size = Pt(10); dl.font.bold = True; dl.font.name = FONT; dl.font.color.rgb = NAVY
dl.position = XL_LABEL_POSITION.OUTSIDE_END
ser = plot.series[0]
ser.format.fill.solid(); ser.format.fill.fore_color.rgb = TEAL
ser.format.line.fill.background()
ch.category_axis.tick_labels.font.size = Pt(9.5)
ch.category_axis.tick_labels.font.name = FONT
ch.category_axis.tick_labels.font.color.rgb = MUTED
ch.category_axis.format.line.color.rgb = BORDER
ch.value_axis.has_major_gridlines = False
ch.value_axis.visible = False
ch.value_axis.tick_labels.font.size = Pt(8)

# right insight
card(s, 8.42, 3.35, 4.3, 3.3, fill=LIGHT)
add_text(s, 8.65, 3.52, 3.8, 0.25, "ONDE ESTÃO AS 15 FALHAS", size=8.5, color=MUTED, bold=True)
add_bullets(s, 8.65, 3.85, 3.85, 1.4, [
    ("12 ITs", " — fake de OCR de CNH sem o campo validade."),
    ("2 ITs", " — fake de Stripe sem registro de estorno."),
    ("1 unitário", " — mock de save retorna null."),
], size=9.4, space_after=4)
shape(s, MSO_SHAPE.RECTANGLE, 8.65, 5.45, 3.8, 0.02, fill=BORDER, line=None)
add_text(s, 8.65, 5.55, 3.85, 0.9,
         [("0 defeitos de produção\n", {"bold": True, "size": 13, "color": TEAL_DARK}),
          ("Falhas de stub/ambiente, diagnosticadas e registradas como INC-01, INC-02 e INC-09.",
           {"size": 9, "color": MUTED})], line_spacing=1.25)
notes(s, "893 execuções em cinco suítes; 877 passam. As 15 falhas são de teste: fake de CNH sem um campo, "
         "fake de Stripe sem registrar estorno e um mock de save. Nenhuma é defeito de produção. "
         "A transparência é proposital: cada falha tem incidente e ação.")

# ================================================================ 11 · COBERTURA E MUTAÇÃO
s = new_slide("05 · Qualidade", "Cobertura alta — e a mutação mostra onde ainda há risco",
              "Linhas cobertas por serviço e percentual de mutantes mortos (StrykerJS).")
add_text(s, 0.62, 1.75, 5.6, 0.25, "COBERTURA DE LINHAS", size=9, color=MUTED, bold=True)
cov = [("Front · Vitest", 98.5, "98,5%"), ("Chat · Vitest", 89.9, "89,9%"),
       ("Deliveries", 93.6, "93,6%")]
for i, (name, pct, txt) in enumerate(cov):
    y = 2.12 + i * 0.92
    add_text(s, 0.62, y, 2.4, 0.25, name, size=10, color=INK, bold=True)
    add_text(s, 4.3, y - 0.02, 0.9, 0.25, txt, size=11.5, color=TEAL_DARK, bold=True, align=PP_ALIGN.RIGHT)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, y + 0.35, 4.55, 0.17, fill=LIGHT, line=None, radius=0.5)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, y + 0.35, 4.55 * pct / 100, 0.17, fill=TEAL, line=None, radius=0.5)

add_text(s, 5.82, 1.75, 6.8, 0.25, "MUTAÇÃO (MUTANTES MORTOS)  ·  META 80%", size=9, color=MUTED, bold=True)
mut = [("Chat", 86.84, "86,84%", "10 sobreviventes"), ("Front", 79.44, "79,44%", "72 sobreviventes")]
for i, (name, pct, txt, sub) in enumerate(mut):
    y = 2.12 + i * 1.05
    add_text(s, 5.82, y, 1.0, 0.25, name, size=10, color=INK, bold=True)
    add_text(s, 8.85, y - 0.02, 0.9, 0.25, txt, size=11.5, color=NAVY, bold=True, align=PP_ALIGN.RIGHT)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 5.82, y + 0.35, 3.9, 0.17, fill=LIGHT, line=None, radius=0.5)
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 5.82, y + 0.35, 3.9 * pct / 100, 0.17,
          fill=(TEAL if pct >= 80 else AMBER), line=None, radius=0.5)
    add_text(s, 9.85, y + 0.26, 2.4, 0.25, sub, size=8, color=MUTED)
    # target line 80%
    shape(s, MSO_SHAPE.RECTANGLE, 5.82 + 3.9 * 0.8, y + 0.28, 0.015, 0.31, fill=RED, line=None)

# insight card
card(s, 0.62, 5.05, 12.09, 1.55, fill=NAVY, line=None)
add_text(s, 0.9, 5.2, 2.8, 0.25, "O INSIGHT QUE MUDOU A PRIORIZAÇÃO", size=8.5, color=TEAL, bold=True)
add_text(s, 0.9, 5.5, 8.6, 1.0,
         [("98,5% de cobertura, mas 79,4% de mutação. ", {"bold": True, "size": 13, "color": WHITE}),
          ("Os testes executam quase todo o código e ainda deixam passar defeitos de fronteira. "
           "Cobertura mede execução; mutação mede detecção.", {"size": 11, "color": RGBColor(0xC3, 0xD2, 0xDC)})],
         line_spacing=1.3)
add_text(s, 9.95, 5.55, 2.5, 0.8, "+15 casos de\nvalor-limite", size=11, color=LIME, bold=True,
         align=PP_ALIGN.LEFT, line_spacing=1.2)
notes(s, "Cobertura é alta em todos os serviços, mas a mutação do front fica 0,56 ponto abaixo da meta de 80%. "
         "O contraste é a lição: 98,5% de linha contra 79,4% de mutação. A ação é adicionar casos de fronteira, "
         "não perseguir 100% de cobertura.")

# ================================================================ 12 · RESILIÊNCIA
s = new_slide("05 · Operação", "Se o broker cair, o chat continua — e nada se perde",
              "RabbitMQ com exchanges por domínio, DLQ e reprocessamento comprovados na prática.")

# lanes
def lane(y, producer, exchange, consumer, queue, dlq, color):
    p = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.62, y, 1.85, 0.72, fill=WHITE, line=BORDER, radius=0.08)
    shape_text(p, producer, size=9, color=NAVY, bold=True)
    e = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 3.0, y, 1.55, 0.72, fill=color, line=None, radius=0.08)
    shape_text(e, exchange, size=8.5, color=NAVY, bold=True)
    q = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 5.1, y, 2.2, 0.72, fill=LIGHT, line=BORDER, radius=0.08)
    shape_text(q, [("fila\n", {"bold": True, "size": 8.5, "color": NAVY}), (queue, {"size": 7.5, "color": MUTED})])
    c = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 8.0, y, 1.6, 0.72, fill=WHITE, line=BORDER, radius=0.08)
    shape_text(c, consumer, size=9, color=NAVY, bold=True)
    d = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 10.35, y, 2.35, 0.72, fill=RED_SOFT, line=RGBColor(0xEE, 0xBE, 0xB4), radius=0.08)
    shape_text(d, [("DLQ\n", {"bold": True, "size": 8, "color": RED}), (dlq, {"size": 7.2, "color": MUTED})])
    arrow(s, 2.48, y + 0.36, 2.98, y + 0.36)
    arrow(s, 4.56, y + 0.36, 5.08, y + 0.36)
    arrow(s, 7.31, y + 0.36, 7.98, y + 0.36)
    arrow(s, 9.6, y + 0.5, 10.33, y + 0.6, color=RGBColor(0xD9, 0x8B, 0x7D), dash=MSO_LINE_DASH_STYLE.DASH)

lane(1.88, "Keycloak", "raiji.users", "Chat", "chat.user-events", "chat.user-events.dlq", TEAL_SOFT)
lane(2.85, "Monólito", "raiji.rides", "Chat", "chat.ride-events", "chat.ride-events.dlq", TEAL_SOFT)
lane(3.82, "Chat", "raiji.chat", "Monólito", "monolith.chat-messages", "sem DLQ (fluxo)", AMBER_SOFT)

# evidence
add_text(s, 0.62, 4.85, 4.5, 0.25, "EVIDÊNCIAS DE RESILIÊNCIA", size=9, color=MUTED, bold=True)
evid = [
    ("Consumidor parado", "A mensagem fica retida na fila e é processada quando o consumidor volta."),
    ("Payload inválido", "JSON/Zod inválido vai para a DLQ sem travar a fila principal."),
    ("Reprocessamento", "DLQ drenada, payload corrigido, usuário criado no Mongo e DLQ zerada."),
    ("Broker fora", "O chat sobe e responde /health; grupos e push ficam degradados, não o serviço."),
]
for i, (t, d) in enumerate(evid):
    x = 0.62 + (i % 2) * 3.12
    y = 5.15 + (i // 2) * 0.82
    card(s, x, y, 2.98, 0.72, fill=LIGHT)
    add_text(s, x + 0.14, y + 0.08, 2.7, 0.24, t, size=9.5, color=NAVY, bold=True)
    add_text(s, x + 0.14, y + 0.31, 2.72, 0.38, d, size=8.1, color=MUTED, line_spacing=1.15)

# right note
card(s, 6.85, 4.85, 5.85, 1.67, fill=AMBER_SOFT, line=RGBColor(0xF0, 0xDA, 0xB4))
add_text(s, 7.08, 5.0, 5.4, 0.25, "LIMITE CONHECIDO: SEM OUTBOX", size=8.5, color=RGBColor(0x9A, 0x6B, 0x12), bold=True)
add_text(s, 7.08, 5.3, 5.4, 1.1,
         "Se o RabbitMQ cair entre o commit e o publish, o evento pode ser perdido. "
         "É o único risco arquitetural alto (INC-08), aceito e documentado, com correção prevista: "
         "tabela de outbox + relay.",
         size=9.3, color=INK, line_spacing=1.3)
notes(s, "Resiliência foi provada, não só projetada: com o consumidor parado a mensagem fica retida e é processada "
         "depois; payload inválido vai para DLQ; o reprocessamento cria o usuário e zera a DLQ. O limite honesto é a "
         "ausência de outbox — se o broker cair entre commit e publish, o evento pode se perder.")

# ================================================================ 13 · DESEMPENHO
s = new_slide("05 · Operação", "Escala quase linear — e um gargalo inesperado",
              "Locust, 1 host de 16 vCPU, réplicas do chat com o mesmo Mongo/Rabbit.")
chart_data = CategoryChartData()
chart_data.categories = ["1 réplica", "2 réplicas", "4 réplicas"]
chart_data.add_series("Requisições por segundo", (321, 632, 1225))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.62), Inches(1.95),
                        Inches(7.4), Inches(4.55), chart_data)
ch = gf.chart
style_chart(ch, 10)
ch.has_legend = False
ch.has_title = False
plot = ch.plots[0]
plot.gap_width = 90
plot.has_data_labels = True
dl = plot.data_labels
dl.font.size = Pt(14); dl.font.bold = True; dl.font.name = FONT; dl.font.color.rgb = NAVY
dl.position = XL_LABEL_POSITION.OUTSIDE_END
ser = plot.series[0]
ser.format.fill.solid(); ser.format.fill.fore_color.rgb = TEAL
ser.format.line.fill.background()
ch.category_axis.tick_labels.font.size = Pt(11)
ch.category_axis.tick_labels.font.name = FONT
ch.category_axis.format.line.color.rgb = BORDER
ch.value_axis.has_major_gridlines = False
ch.value_axis.visible = False
ch.value_axis.maximum_scale = 1450

add_text(s, 0.62, 6.5, 7.4, 0.3, "Carga moderada: 50 usuários por instância · p95 de 1 a 4 ms · 0 falhas.",
         size=8.5, color=MUTED, align=PP_ALIGN.CENTER)

# insights right
kpi(s, 8.45, 1.95, 4.27, 1.08, "0,98 / 0,95", "eficiência de escala", "quase linear (1 → 2 → 4)",
    accent=TEAL, vsize=26, compact=True)
kpi(s, 8.45, 3.15, 4.27, 1.08, "12.390", "req/s no pico", "rota /health · 8 geradores",
    accent=RGBColor(0x4C, 0x7F, 0xD9), vsize=26, compact=True)
card(s, 8.45, 4.38, 4.27, 2.15, fill=LIGHT)
add_text(s, 8.68, 4.52, 3.85, 0.25, "O GARGALO ERA O GERADOR", size=8.5, color=MUTED, bold=True)
add_text(s, 8.68, 4.84, 3.85, 1.6,
         [("Host do teste: 58,6% de CPU.\n", {"bold": True, "size": 10.5, "color": NAVY}),
          ("Réplicas do chat: 68–73% de 1 core.\n", {"bold": True, "size": 10.5, "color": NAVY}),
          ("Softirq: 2,3% — não era rede.\n\n", {"size": 9, "color": MUTED}),
          ("Escalar réplicas não aumentou a vazão: o gerador de carga saturou primeiro.",
           {"size": 8.8, "color": MUTED})], line_spacing=1.2)
notes(s, "Em carga moderada, 1, 2 e 4 réplicas entregam 321, 632 e 1.225 req/s com eficiência 0,98 e 0,95. "
         "No pico, a vazão para de crescer em ~2 mil req/s com um gerador; com 8 geradores chega a 12.390 req/s, "
         "mas o host de teste satura. O Grafana mostrou que o gargalo era o gerador, não o chat — informação que "
         "o RPS sozinho não daria.")

# ================================================================ 14 · OBSERVABILIDADE + CI/CD
s = new_slide("05 · Operação", "Observabilidade e entrega contínua fecham o ciclo")
# left observability
card(s, 0.62, 1.78, 6.0, 4.85, fill=NAVY, line=None)
add_text(s, 0.9, 1.98, 4.8, 0.25, "OBSERVABILIDADE", size=9, color=TEAL, bold=True)
add_text(s, 0.9, 2.3, 5.3, 0.4, [("90 painéis", {"bold": True, "size": 26, "color": WHITE}),
                                  (" em 10 temas", {"size": 12, "color": RGBColor(0xB9, 0xCA, 0xD6)})])
add_bullets(s, 0.9, 2.95, 5.35, 2.0, [
    ("Prometheus + Grafana", " + node-exporter e probe-exporter."),
    ("Serviço, container, banco e fila", " no mesmo lugar."),
    ("Alertas", " para serviço fora, latência, CPU/memória, DLQ e disco."),
    ("Grafana como diagnóstico", " — foi ele que apontou o gargalo do 1×N."),
], size=10.2, color=RGBColor(0xC3, 0xD2, 0xDC), bullet_color=TEAL, space_after=8,
   lead_color=WHITE)

mini = [("90", "painéis"), ("10", "temas"), ("5 s", "scrape")]
for i, (v, l) in enumerate(mini):
    mx = 0.9 + i * 1.8
    add_text(s, mx, 5.0, 1.7, 0.4, v, size=22, color=WHITE, bold=True)
    add_text(s, mx, 5.4, 1.7, 0.22, l.upper(), size=8, color=TEAL, bold=True)

add_text(s, 0.9, 5.95, 5.4, 0.55,
         "Métricas JVM/HTTP nativas e tracing (OpenTelemetry) são a evolução prevista.",
         size=8.8, color=RGBColor(0x8F, 0xA5, 0xB6), line_spacing=1.25)

# right pipeline
add_text(s, 6.95, 1.75, 5.0, 0.25, "PIPELINE CI/CD", size=9, color=MUTED, bold=True)
steps = [
    ("PR / push", "matriz de módulos + cache", TEAL_SOFT, NAVY),
    ("Lint · typecheck · unit", "front, chat e monólito em paralelo", LIGHT, NAVY),
    ("Verify + JaCoCo", "gate de 80% no monólito", LIGHT, NAVY),
    ("Imagem Docker", "build de verificação no PR", LIGHT, NAVY),
    ("Deploy dev / homolog", "merge em develop ou main", LIGHT, NAVY),
    ("Smoke 4/4", "health, realm, token e /api/me", TEAL_SOFT, NAVY),
    ("Guardian + rollback", "cron a cada 10 min", AMBER_SOFT, NAVY),
]
yy = 1.98
for i, (t, d, fill, col) in enumerate(steps):
    card(s, 6.95, yy, 5.55, 0.56, fill=fill, line=BORDER if fill != NAVY else None)
    add_text(s, 7.12, yy + 0.07, 2.3, 0.22, t, size=9.7, color=col, bold=True)
    add_text(s, 7.12, yy + 0.28, 3.1, 0.2, d, size=7.6, color=MUTED)
    add_text(s, 11.9, yy + 0.12, 0.4, 0.25, f"{i+1}", size=9, color=MUTED, bold=True, align=PP_ALIGN.RIGHT)
    yy += 0.62
add_text(s, 6.95, 6.45, 5.6, 0.25,
         "E2E e mutação ficam em jobs manuais/noturnos — feedback rápido no PR.",
         size=8.2, color=MUTED)
notes(s, "Observabilidade: 90 painéis em 10 temas, com alertas de serviço, latência, CPU, memória, filas e disco. "
         "CI/CD: matriz por módulo, lint/typecheck, verify com JaCoCo, build de imagem, deploy, smoke 4/4 e guardian "
         "a cada 10 minutos com rollback. E2E e mutação são manuais para manter o feedback do PR em minutos.")

# ================================================================ 15 · GESTÃO
s = new_slide("06 · Gestão", "Três meses, três integrantes, marcos cumpridos",
              "Planejamento em setembro; desenvolvimento de outubro a 23/11; qualidade e entrega em 24–30/11.")
# timeline
phases = [("SET", "Planejamento", "Visão, requisitos, C4, casos de uso e plano de teste", TEAL),
          ("OUT", "Núcleo", "Usuários, caronas, entregas, pagamentos e deploy AWS", TEAL),
          ("NOV", "Chat e qualidade", "Bun/Mongo, RabbitMQ, testes, carga e observabilidade", AMBER),
          ("29–30/11", "Entrega", "Documentação, evidências e demonstração local", LIME)]
shape(s, MSO_SHAPE.RECTANGLE, 0.7, 2.18, 11.95, 0.03, fill=BORDER, line=None)
for i, (when, name, desc, accent) in enumerate(phases):
    x = 0.62 + i * 3.08
    shape(s, MSO_SHAPE.OVAL, x + 0.02, 2.08, 0.22, 0.22, fill=accent, line=WHITE, line_w=2)
    add_text(s, x, 1.75, 2.6, 0.25, when, size=9, color=MUTED, bold=True)
    add_text(s, x, 2.42, 2.75, 0.3, name, size=13, color=NAVY, bold=True)
    add_text(s, x, 2.75, 2.75, 0.75, desc, size=9, color=MUTED, line_spacing=1.25)

# cards
mcards = [
    ("Equipe e governança", TEAL, [
        "Alan · entregas, fretes, usuários e reservas",
        "Pablo · front/PWA, BFF, chat e pagamentos",
        "Fabricio · rides/users, infra, CI/CD e observabilidade",
        "Gerência compartilhada pelos três integrantes",
        "166 commits · 121 sem merges · 50 atividades no RACI"]),
    ("Processo", RGBColor(0x4C, 0x7F, 0xD9), [
        "Git Flow: main, develop, feature/*, test/*, fix/*",
        "Merge via Pull Request e revisão de escopo",
        "Kanban no GitHub Projects (board documentado)",
        "CI/CD no GitHub Actions + Docker Compose",
        "Branch protection: recomendada, ainda não confirmada"]),
    ("Custos e operação", AMBER, [
        "US$ 39–43/mês (~R$ 211–232) em dois ambientes",
        "3 meses: US$ 117–128 · EC2 + ECR + EBS + IP",
        "Sem RDS/ElastiCache: banco e broker em container",
        "ALB/HTTPS, RDS e backup entram só em produção real",
        "Computação e IP público dominam o custo (~87%)"]),
]
for i, (title, accent, lines) in enumerate(mcards):
    x = 0.62 + i * 4.06
    card(s, x, 3.72, 3.88, 2.83)
    shape(s, MSO_SHAPE.RECTANGLE, x, 3.72, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 3.92, 3.4, 0.3, title, size=13.5, color=NAVY, bold=True)
    add_bullets(s, x + 0.24, 4.36, 3.42, 2.05, lines, size=9.6, bullet="· ", space_after=8,
                bullet_color=accent if accent != AMBER else RGBColor(0x9A, 0x6B, 0x12))
notes(s, "O cronograma teve quatro marcos: planejamento em setembro, núcleo em outubro, chat e qualidade em novembro, "
         "entrega em 29–30/11. A contribuição foi distribuída por domínio — 166 commits. O custo mensal estimado é "
         "de 39 a 43 dólares, com computação e IP dominando o total.")

# ================================================================ 16 · RISCOS
s = new_slide("06 · Gestão", "O que está pendente — com impacto e ação definidos",
              "9 incidentes registrados, 0 críticos. Avaliação técnica média: 4,1/5.")
rows = [
    ["Pendência / risco", "Impacto", "Ação planejada"],
    ["15 testes vermelhos (stubs de CNH/Stripe e mock)", "Gate de CI não fica 100% verde", "Corrigir fakes e mock (INC-01/02/09)"],
    ["Mutação do front em 79,44%", "0,56 p.p. abaixo da meta de 80%", "+15 casos de valor-limite"],
    ["Sem outbox transacional", "Evento pode ser perdido se o broker cair", "Outbox + relay (INC-08)"],
    ["Front/chat fora do compose de deploy", "Passo manual e divergente", "Compose completo (INC-07)"],
    ["CI remoto e deploy AWS não comprovados", "Pipeline local ok, remoto failure", "Publicar branch e rodar E2E na URL"],
    ["Sem TLS, SSH restrito, rate limit e backup", "Exposição pública e continuidade", "ALB/ACM, security group, Kong, snapshots"],
]
table(s, 0.62, 1.85, 12.09, [4.5, 4.2, 3.4], rows, row_h=0.62, font=10.4, first_col_bold=False)
add_text(s, 0.62, 6.42, 12.09, 0.3,
         "Nenhum incidente crítico · 1 risco alto (outbox) · todos os itens têm correção de baixo/médio esforço.",
         size=8.8, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "Transparência é parte da entrega. As 15 falhas são de teste; a mutação do front está 0,56 ponto abaixo da meta; "
         "não há outbox; front e chat ficaram fora do compose de deploy; o CI remoto e o deploy AWS não foram comprovados; "
         "e faltam TLS, rate limit e backup para produção. Nada disso é surpresa: está em incidentes com ação.")

# ================================================================ 19 · EVOLUÇÃO
s = new_slide("06 · Evolução", "A proposta não termina no MVP",
              "O que já está no radar — separado por risco e valor, não por desejo.")
horizontes = [
    ("AGORA", "Consolidar a confiança", "0–3 meses", TEAL, [
        "CI remoto verde e branch publicada",
        "Corrigir stubs (INC-01/02/09)",
        "Outbox transacional",
        "TLS, rate limit e segredos",
        "Backup e compose completo"]),
    ("PRÓXIMO", "Completar a jornada", "3–9 meses", RGBColor(0x4C, 0x7F, 0xD9), [
        "PIN de embarque",
        "POD com foto e assinatura",
        "Rastreio público da encomenda",
        "Linhas recorrentes",
        "Detecção de desvio de rota"]),
    ("DEPOIS", "Escalar a rede", "9+ meses", AMBER, [
        "Aplicativo iOS",
        "IA e recomendações por histórico",
        "Múltiplos hosts e alta disponibilidade",
        "RDS/ElastiCache gerenciados",
        "Tracing e testes de caos"]),
]
for i, (when, name, prazo, accent, itens) in enumerate(horizontes):
    x = 0.62 + i * 4.06
    card(s, x, 1.9, 3.88, 3.55)
    shape(s, MSO_SHAPE.RECTANGLE, x, 1.9, 3.88, 0.06, fill=accent, line=None)
    add_text(s, x + 0.24, 2.08, 2.0, 0.22, when, size=8.5, color=(RGBColor(0x9A, 0x6B, 0x12) if i == 2 else accent), bold=True)
    add_text(s, x + 0.24, 2.33, 2.1, 0.22, prazo, size=8, color=MUTED)
    add_text(s, x + 0.24, 2.62, 3.4, 0.55, name, size=14, color=NAVY, bold=True, line_spacing=1.1)
    add_bullets(s, x + 0.24, 3.2, 3.4, 1.7, itens, size=9.3, bullet="· ", space_after=6,
                bullet_color=(RGBColor(0x9A, 0x6B, 0x12) if i == 2 else accent))
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.24, 4.9, 3.35, 0.012, fill=BORDER, line=None)
    footer = ["Proteger a operação", "Fechar a promessa", "Crescer com segurança"][i]
    add_text(s, x + 0.24, 5.02, 3.4, 0.25, footer.upper(), size=7.5,
             color=(RGBColor(0x9A, 0x6B, 0x12) if i == 2 else accent), bold=True)
    if i < 2:
        arrow(s, x + 3.9, 3.6, x + 4.02, 3.6, color=RGBColor(0xB9, 0xC8, 0xD3), width=1.6)

card(s, 0.62, 5.75, 12.09, 0.85, fill=LIGHT)
add_text(s, 0.85, 5.88, 11.6, 0.55,
         [("Critério de priorização:  ", {"bold": True, "color": TEAL_DARK, "size": 10}),
          ("primeiro o que protege a operação; depois o que fecha a promessa do produto; por último o que escala a rede. "
           "Os itens já estão mapeados no diário de bordo e no backlog técnico.",
           {"size": 9.7, "color": MUTED})], line_spacing=1.3)
notes(s, "A evolução está separada em três horizontes. Agora: fechar a base de operação — CI, stubs, outbox, TLS e backup. "
         "Próximo: completar a promessa com PIN, POD, rastreio público, linhas recorrentes e desvio de rota. "
         "Depois: escalar a rede com iOS, IA, HA e tracing. A ordem é por risco e valor, não por entusiasmo.")

# ================================================================ 20 · LIÇÕES
s = new_slide("06 · Lições", "O que o projeto ensinou",
              "Lições extraídas da execução — não do discurso.")
licoes = [
    ("Cobertura não é detecção", "98,5% de linha no front conviveu com 79,4% de mutação. A métrica mudou a priorização."),
    ("Integração revela o que o unitário não vê", "14 falhas só apareceram com Testcontainers e contratos reais."),
    ("Stub também é contrato", "Um campo ausente no fake de OCR derrubou 12 ITs em cascata."),
    ("Ambiente reproduzível vale ouro", "Compose + seed + scripts reduziram o “na minha máquina funciona”."),
    ("Observabilidade encurta o diagnóstico", "O Grafana mostrou que o gargalo era o gerador, não o serviço."),
    ("Transparência fortalece a entrega", "Falhas e metas não atingidas registradas com causa e ação são defensáveis."),
]
for i, (title, desc) in enumerate(licoes):
    col, row = i % 2, i // 2
    x = 0.62 + col * 6.1
    y = 1.82 + row * 1.62
    card(s, x, y, 5.85, 1.4, fill=(LIGHT if i % 2 == 0 else WHITE))
    add_text(s, x + 0.22, y + 0.22, 0.6, 0.4, f"0{i+1}", size=17, color=TEAL, bold=True)
    add_text(s, x + 0.85, y + 0.2, 4.75, 0.3, title, size=12.5, color=NAVY, bold=True)
    add_text(s, x + 0.85, y + 0.58, 4.7, 0.68, desc, size=9.4, color=MUTED, line_spacing=1.3)
notes(s, "Seis lições. A mais forte é a diferença entre cobertura e mutação. Depois: integração com containers, "
         "stub como contrato, ambiente reproduzível, observabilidade e transparência. São conclusões que valem para "
         "qualquer projeto, não só para este.")

# ================================================================ 18 · CONCLUSÃO / OBRIGADO
s = prs.slides.add_slide(prs.slide_layouts[6])
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, W, H, fill=NAVY, line=None)
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.12, H, fill=TEAL, line=None)
for cx, cy, d, alpha in [(10.9, 0.5, 4.2, 9), (12.4, 4.9, 2.8, 8)]:
    c = shape(s, MSO_SHAPE.OVAL, cx, cy, d, d, fill=TEAL, line=None)
    srgb = c.fill.fore_color._xFill.find(qn("a:srgbClr"))
    a = etree.SubElement(srgb, qn("a:alpha")); a.set("val", str(alpha * 1000))

add_text(s, 0.95, 0.95, 8.0, 0.3, "CONCLUSÃO", size=10, color=TEAL, bold=True)
add_text(s, 0.95, 1.35, 8.0, 0.9, "Obrigado.", size=62, color=WHITE, bold=True, line_spacing=0.95)
add_text(s, 0.95, 2.35, 8.4, 1.2,
         "O Raiji propõe transformar o trajeto existente em mobilidade e logística — e entrega "
         "um sistema funcional, observável e testado para provar que a proposta se sustenta.",
         size=15, color=RGBColor(0xC9, 0xD6, 0xDF), line_spacing=1.45)
shape(s, MSO_SHAPE.RECTANGLE, 0.97, 3.7, 1.1, 0.06, fill=LIME, line=None)

# três destaques
destaques = [("Proposta", "caronas, encomendas e fretes no mesmo trajeto"),
             ("Execução", "3 serviços, 893 execuções e 98,32% de sucesso"),
             ("Evolução", "pendências e roadmap priorizados por risco")]
for i, (t, d) in enumerate(destaques):
    x = 0.95 + i * 3.0
    shape(s, MSO_SHAPE.RECTANGLE, x, 4.05, 0.04, 1.0, fill=TEAL, line=None)
    add_text(s, x + 0.18, 4.0, 2.7, 0.3, t, size=13, color=WHITE, bold=True)
    add_text(s, x + 0.18, 4.36, 2.65, 0.65, d, size=9.5, color=RGBColor(0x9F, 0xB4, 0xC4), line_spacing=1.25)

add_text(s, 0.95, 5.5, 8.0, 0.3, "PRÓXIMOS PASSOS", size=8.5, color=TEAL, bold=True)
add_text(s, 0.95, 5.8, 8.6, 0.7,
         "1. Fechar INC-01/02/09 e o CI remoto  ·  2. Outbox, TLS, compose completo e backup  ·  "
         "3. Tracing e caos em Rabbit/Mongo.",
         size=10.5, color=RGBColor(0xC9, 0xD6, 0xDF), line_spacing=1.4)
add_text(s, 0.95, 6.7, 8.0, 0.3, "Alan David  ·  Pablo Murilo  ·  Fabricio Guilherme", size=10,
         color=WHITE, bold=True)
add_text(s, 8.6, 6.7, 4.0, 0.3, "Perguntas?", size=16, color=LIME, bold=True, align=PP_ALIGN.RIGHT)
notes(s, "Fechamento. O Raiji é funcional, observável e evolutivo. Os três serviços rodam integrados; a qualidade "
         "é medida com evidência; e as pendências estão localizadas e priorizadas. Obrigado — ficamos à disposição para perguntas.")

# ---------------------------------------------------------------- save
prs.core_properties.title = "Raiji — Apresentação do Projeto Integrador"
prs.core_properties.subject = "Caronas, encomendas e fretes: produto, arquitetura, qualidade e gestão"
prs.core_properties.author = "Alan David; Pablo Murilo; Fabricio Guilherme"
prs.core_properties.keywords = "Raiji, caronas, entregas, arquitetura, qualidade, testes, C4"
out_dir = os.path.dirname(os.path.abspath(__file__))
pptx_path = os.path.join(out_dir, "Raiji-Apresentacao.pptx")
prs.save(pptx_path)
print("OK:", pptx_path, "slides:", len(prs.slides))
