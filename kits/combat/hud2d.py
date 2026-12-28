"""Personajes 2D y graficos estilo transmision deportiva (UFC, PRIDE, WWE)."""
import math, skia
from ajuda import *
import bonecos as BN

TEMAS = {
    "ufc":   dict(prim="#D92626", sec="#14161B", txt="#FFFFFF", acento="#FFD23E", borde="#0D0F14"),
    "pride": dict(prim="#1E60D5", sec="#0E1D3D", txt="#FFFFFF", acento="#F4C430", borde="#081024"),
    "wwe":   dict(prim="#E02020", sec="#12121A", txt="#FFFFFF", acento="#FFD23E", borde="#08080E"),
}

def ropa_mma(c, w, h, t, costas, short_cor="#181C24", acento="#D92626",
             piel=("#E8B892", "#D6A27C", "#BE8964", "#9C6A48"), cinturon=False):
    """Torso atletico + shorts de MMA + cinturon opcional."""
    a, b = w
    # Torso piel
    c.drawPath(BN.ret(-b * 1.15, -.32, b * 1.15, h * .64),
               BN.F(piel[1], 1, BN.gl((-b, 0), (b, 0), list(piel), [0, .25, .62, 1])))
    # Shorts de pelea (parte inferior del tronco)
    c.drawPath(BN.ret(-b * 1.20, h * .58, b * 1.20, h * 1.18), BN.F(short_cor))
    c.drawPath(BN.ret(-b * 1.20, h * .58, b * 1.20, h * .70), BN.F(acento))
    c.drawLine(-b * 1.20, h * .58, b * 1.20, h * .58, BN.S(.018))
    if not costas:
        x = t * .55
        # Detalle sutil de pectorales y franja de short
        c.drawLine(x - .12, .28 * h, x - .02, .30 * h, BN.S(.012, piel[3], .65))
        c.drawLine(x + .02, .30 * h, x + .12, .28 * h, BN.S(.012, piel[3], .65))
        c.drawPath(BN.ret(x - .05, h * .60, x + .05, h * .70, .005), BN.F("#FFFFFF"))
    if cinturon:
        c.drawPath(BN.ret(-b * 1.22, h * .50, b * 1.22, h * .66, .01), BN.F("#181818"))
        c.drawPath(BN.ret(t * .5 - .11, h * .47, t * .5 + .11, h * .69, .02), BN.F("#F4C430"))
        c.drawPath(BN.ret(t * .5 - .11, h * .47, t * .5 + .11, h * .69, .02), BN.S(.016, "#7A5410"))

def ropa_wwe(c, w, h, t, costas, cor=("#D92626", "#B01A1A", "#861212", "#580A0A"), cinto_oro=False):
    """Singlet / traje de lucha libre WWE."""
    a, b = w
    c.drawPath(BN.ret(-b * 1.18, -.32, b * 1.18, h * 1.18),
               BN.F(cor[1], 1, BN.gl((-b, 0), (b, 0), list(cor), [0, .25, .62, 1])))
    # Tirantes y estrella / rayo al pecho
    if not costas:
        x = t * .55
        c.drawPath(BN.pol([(x - .13, -.02), (x + .13, -.02), (x, .24 * h)]), BN.F("#E8B892"))
        c.drawPath(BN.pol([(x, .30 * h), (x + .09, .45 * h), (x, .58 * h), (x - .09, .45 * h)]), BN.F("#FFD23E"))
    if cinto_oro:
        c.drawPath(BN.ret(-b * 1.22, h * .52, b * 1.22, h * .68, .01), BN.F("#141414"))
        c.drawPath(BN.ret(t * .5 - .12, h * .48, t * .5 + .12, h * .72, .02), BN.F("#FFD23E"))
        c.drawPath(BN.ret(t * .5 - .12, h * .48, t * .5 + .12, h * .72, .02), BN.S(.016, "#7A5410"))

def ropa_arbitro(c, w, h, t, costas, modo="wwe"):
    """Arbitro rayado (WWE) o polo negro (MMA)."""
    a, b = w
    if modo == "mma":
        BN.simples(c, w, h, t, costas, cor=("#282C34", "#1E222A", "#161920", "#0E1015"), cinto="#101216", bolso=False, botoes="#505662")
        return
    c.drawPath(BN.ret(-b * 1.18, -.32, b * 1.18, h * 1.18), BN.F("#F4F6F8"))
    for sx in (-0.28, -0.14, 0.0, 0.14, 0.28):
        c.drawPath(BN.ret(sx - 0.032 + t * .3, -.30, sx + 0.032 + t * .3, h * 1.18), BN.F("#181A20"))
    c.drawPath(BN.ret(-b * 1.20, h * .74, b * 1.20, h * .84), BN.F("#14161B"))

def registrar_elenco():
    """Registra personajes base de MMA/WWE en bonecos.EL."""
    BN.EL["mma_rojo"] = BN.D(
        cab="#3A281E", cab2="#221610",
        roupa=lambda *a: ropa_mma(*a, short_cor="#181A20", acento="#D92626"),
        w=(.31, .40), h=.94, perna=.12,
    )
    BN.EL["mma_azul"] = BN.D(
        cab="#C89448", cab2="#8C6226",
        roupa=lambda *a: ropa_mma(*a, short_cor="#182238", acento="#2B6CE0"),
        w=(.31, .40), h=.94, perna=.12,
    )
    BN.EL["mma_champ"] = BN.D(
        cab="#2A201A", cab2="#16100C",
        roupa=lambda *a: ropa_mma(*a, short_cor="#141418", acento="#F4C430", cinturon=True),
        w=(.32, .41), h=.95, perna=.12,
    )
    BN.EL["wwe_face"] = BN.D(
        cab="#D8A03C", cab2="#9C6E1E",
        roupa=lambda *a: ropa_wwe(*a, cor=("#2B6CE0", "#1E4EB0", "#163A86", "#0E2658"), cinto_oro=True),
        w=(.34, .43), h=.98, perna=.12,
    )
    BN.EL["wwe_heel"] = BN.D(
        cab="#1E1C22", cab2="#0E0D12", bigode=("#1E1C22", 1.0, "cheio"),
        roupa=lambda *a: ropa_wwe(*a, cor=("#D92626", "#A81818", "#7E1010", "#520808")),
        w=(.34, .43), h=.98, perna=.12,
    )
    BN.EL["ref_mma"] = BN.D(
        cab="#5A5E66", cab2="#3A3E46",
        roupa=lambda *a: ropa_arbitro(*a, modo="mma"),
        w=(.29, .36), h=.92, perna=.11,
    )
    BN.EL["ref_wwe"] = BN.D(
        cab="#4A3828", cab2="#2E2218",
        roupa=lambda *a: ropa_arbitro(*a, modo="wwe"),
        w=(.29, .36), h=.92, perna=.11,
    )
    BN.EL["promotor"] = BN.D(
        cab="#7A7E86", cab2="#4E525A",
        roupa=lambda *a: BN.terno(*a, cor=("#2A2E38", "#1E222B", "#161920", "#0E1015")),
        w=(.31, .39), h=.94, perna=.11,
    )

def reloj_round(Q, q, q0, q1, round_txt="R1", reloj_txt="04:32", tema="ufc"):
    """Marcador de round estilo transmision TV en la esquina superior izquierda."""
    if not q0 <= q < q1: return
    tm = TEMAS.get(tema, TEMAS["ufc"])
    a = min(1.0, (q - q0) / 5.0, (q1 - q) / 5.0)
    def _draw(c):
        c.save()
        # Caja fondo
        c.drawRoundRect(skia.Rect.MakeLTRB(44, 72, 390, 152), 14, 14, BN.F(tm["sec"], 0.92 * a))
        c.drawRoundRect(skia.Rect.MakeLTRB(44, 72, 160, 152), 14, 14, BN.F(tm["prim"], 0.98 * a))
        c.drawRoundRect(skia.Rect.MakeLTRB(44, 72, 390, 152), 14, 14, BN.S(4, tm["acento"], 0.9 * a))
        letra(c, round_txt, 102, 114, 44, tm["txt"], tm["borde"], esp=.10, alfa=a)
        letra(c, reloj_txt, 274, 114, 46, tm["acento"], tm["borde"], esp=.10, alfa=a)
        c.restore()
    Q.pinta(_draw)

def placa_evento(Q, q, q0, q1, titulo_txt, sub_txt="", tema="ufc", y=170):
    """Banner superior/inferior estilo transmision deportiva."""
    if not q0 <= q < q1: return
    tm = TEMAS.get(tema, TEMAS["ufc"])
    k = salta(q - q0, .6, .4, .6)
    a = min(1.0, (q1 - q) / 6.0)
    def _draw(c):
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        c.drawRoundRect(skia.Rect.MakeLTRB(-430, -56, 430, 56), 16, 16, BN.F(tm["sec"], 0.92 * a))
        c.drawRect(skia.Rect.MakeLTRB(-430, -56, -408, 56), BN.F(tm["prim"], a))
        c.drawRoundRect(skia.Rect.MakeLTRB(-430, -56, 430, 56), 16, 16, BN.S(4, tm["acento"], 0.85 * a))
        if sub_txt:
            letra(c, titulo_txt, 8, -14, 46, tm["txt"], tm["borde"], esp=.10, alfa=a, larg=760)
            letra(c, sub_txt, 8, 30, 30, tm["acento"], tm["borde"], esp=.08, alfa=a, larg=760)
        else:
            letra(c, titulo_txt, 8, 4, 52, tm["txt"], tm["borde"], esp=.10, alfa=a, larg=760)
        c.restore()
    Q.pinta(_draw)

def sello_combate(Q, q, q0, q1, txt="KO!", sub="", tema="ufc", xy=(540, 420)):
    """Sello de impacto (KO!, SUB!, 1-2-3!, DQ!) con rebote."""
    if not q0 <= q < q1: return
    tm = TEMAS.get(tema, TEMAS["ufc"])
    k = salta(q - q0, .85, .38, .65)
    a = min(1.0, (q1 - q) / 6.0)
    def _draw(c):
        c.save()
        c.translate(xy[0], xy[1])
        c.rotate(-6)
        c.scale(k, k)
        c.drawRoundRect(skia.Rect.MakeLTRB(-250, -82, 250, 82), 18, 18, BN.F(tm["prim"], 0.94 * a))
        c.drawRoundRect(skia.Rect.MakeLTRB(-250, -82, 250, 82), 18, 18, BN.S(7, tm["acento"], a))
        letra(c, txt, 0, -6 if sub else 6, 98, "#FFFFFF", tm["borde"], esp=.12, alfa=a, larg=440)
        if sub:
            letra(c, sub, 0, 54, 34, tm["acento"], tm["borde"], esp=.08, alfa=a, larg=440)
        c.restore()
    Q.pinta(_draw)

def tale_of_tape(Q, q, q0, q1, nombre_a, nombre_b, filas, tema="ufc", y=210):
    """Tarjeta comparativa Tale of the Tape (ej. filas=[(PESO,77 kg,77 kg), ...])."""
    if not q0 <= q < q1: return
    tm = TEMAS.get(tema, TEMAS["ufc"])
    k = salta(q - q0, .55, .42, .6)
    a = min(1.0, (q1 - q) / 6.0)
    h_tot = 96 + len(filas) * 58
    def _draw(c):
        c.save()
        c.translate(540, y)
        c.scale(k, k)
        c.drawRoundRect(skia.Rect.MakeLTRB(-460, 0, 460, h_tot), 18, 18, BN.F(tm["sec"], 0.93 * a))
        c.drawRoundRect(skia.Rect.MakeLTRB(-460, 0, 460, 74), 18, 18, BN.F(tm["prim"], 0.96 * a))
        c.drawRoundRect(skia.Rect.MakeLTRB(-460, 0, 460, h_tot), 18, 18, BN.S(4, tm["acento"], 0.9 * a))
        letra(c, nombre_a, -260, 40, 36, "#FFFFFF", tm["borde"], esp=.08, alfa=a, larg=320)
        letra(c, "VS", 0, 40, 34, tm["acento"], tm["borde"], esp=.10, alfa=a)
        letra(c, nombre_b, 260, 40, 36, "#FFFFFF", tm["borde"], esp=.08, alfa=a, larg=320)
        for i, (lab, va, vb) in enumerate(filas):
            yy = 114 + i * 58
            if i % 2 == 1:
                c.drawRect(skia.Rect.MakeLTRB(-448, yy - 28, 448, yy + 24), BN.F("#FFFFFF", 0.06 * a))
            letra(c, va, -260, yy, 34, "#FFFFFF", tm["borde"], esp=.06, alfa=a, larg=280)
            letra(c, lab, 0, yy, 28, tm["acento"], tm["borde"], esp=.06, alfa=a, larg=220)
            letra(c, vb, 260, yy, 34, "#FFFFFF", tm["borde"], esp=.06, alfa=a, larg=280)
        c.restore()
    Q.pinta(_draw)
