"""Biblioteca reutilizable de peleadores 2.5D (UFC, PRIDE, WWE).

Cada peleador se registra en bonecos.EL con su estilo artistico 2.5D propio
(cabello, barba, tatuajes, shorts, complexion) y puede reutilizarse en cualquier Short.
"""
import math, skia
import bonecos as BN
from combat.hud2d import ropa_mma, ropa_arbitro

# Extension limpia de peinados 2.5D sobre bonecos.chapeu (sin modificar motor/)
_ORIG_CHAPEU = getattr(BN, "_orig_chapeu_combat", None) or BN.chapeu
BN._orig_chapeu_combat = _ORIG_CHAPEU

def _dibujar_afro_rizado(c, cor="#7C5232", cor2="#54341C"):
    """Melena rizada abultada estilo Ben Askren."""
    bolas = [
        (-0.46, -0.20, 0.19), (-0.42, -0.38, 0.20), (-0.26, -0.50, 0.21),
        (-0.06, -0.55, 0.22), ( 0.14, -0.54, 0.21), ( 0.32, -0.46, 0.20),
        ( 0.44, -0.32, 0.19), ( 0.46, -0.14, 0.17), (-0.48, -0.02, 0.15),
        (-0.20, -0.40, 0.19), ( 0.04, -0.44, 0.20), ( 0.24, -0.38, 0.18),
    ]
    for x, y, r in bolas:
        c.drawPath(BN.el(x, y, r, r * 0.92), BN.F(cor))
        c.drawPath(BN.el(x, y, r, r * 0.92), BN.S(0.020, cor2))
    # Rizos internos sutiles
    for x, y, r in [(-0.28, -0.44, 0.08), (0.0, -0.49, 0.09), (0.26, -0.40, 0.08)]:
        c.drawPath(BN.el(x, y, r, r * 0.85), BN.S(0.014, cor2, 0.7))

def _dibujar_melena_chongo(c, p, cor="#221916", cor2="#100B09"):
    """Cabello oscuro largo con chongo atras estilo Jorge Masvidal."""
    m = p.vira or 0
    # Chongo trasero
    bx = -0.38 - m * 0.35 if m >= 0 else 0.38 - m * 0.35
    c.drawPath(BN.el(bx, -0.26, 0.17, 0.15), BN.F(cor))
    c.drawPath(BN.el(bx, -0.26, 0.17, 0.15), BN.S(0.022, cor2))
    # Mechones cayendo por los lados de la nuca
    for sx in (-0.42, 0.42):
        q = BN.pol([(sx, -0.22), (sx * 1.16, 0.10), (sx * 1.04, 0.36), (sx * 0.82, 0.22), (sx * 0.88, -0.12)])
        c.drawPath(q, BN.F(cor))
        c.drawPath(q, BN.S(0.018, cor2))
    # Linea superior peinada hacia atras
    qtop = BN.cur([(-0.46, -0.18), (-0.34, -0.44), (0.0, -0.52), (0.34, -0.44), (0.46, -0.18),
                   (0.32, -0.28), (0.0, -0.32), (-0.32, -0.28)], True, 0.8)
    c.drawPath(qtop, BN.F(cor))
    c.drawPath(qtop, BN.S(0.020, cor2))

def _chapeu_combat(c, ch, p, nome=None):
    n = nome or ch.chapeu
    if n == "afro_askren":
        _dibujar_afro_rizado(c, ch.cab or "#7C5232", ch.cab2 or "#54341C")
        return
    if n == "melena_masvidal":
        _dibujar_melena_chongo(c, p, ch.cab or "#221916", ch.cab2 or "#100B09")
        return
    return _ORIG_CHAPEU(c, ch, p, nome)

BN.chapeu = _chapeu_combat

def _ropa_masvidal(c, w, h, t, costas):
    """Torso atletico con tatuaje estilizado en pecho + shorts UFC negro/dorado."""
    ropa_mma(c, w, h, t, costas, short_cor="#14161B", acento="#E6B830",
             piel=("#DEB088", "#CA9A72", "#B28058", "#8E6240"), cinturon=False)
    if not costas:
        x = t * 0.55
        # Tatuaje estilizado en pecho derecho (marca reconocible en 2.5D)
        c.drawLine(x - 0.16, 0.18 * h, x - 0.04, 0.16 * h, BN.S(0.016, "#283038", 0.55))
        c.drawLine(x - 0.15, 0.24 * h, x - 0.05, 0.23 * h, BN.S(0.013, "#283038", 0.50))
        c.drawPath(BN.el(x - 0.10, 0.20 * h, 0.032, 0.025), BN.S(0.012, "#283038", 0.55))

def _ropa_askren(c, w, h, t, costas):
    """Complexion mas robusta de luchador + shorts UFC azul/negro."""
    ropa_mma(c, w, h, t, costas, short_cor="#182236", acento="#2B6CE0",
             piel=("#F0C8A8", "#DFB494", "#C89B7A", "#A4785A"), cinturon=False)

def _ropa_coach(c, w, h, t, costas):
    """Playera deportiva de esquina (American Top Team negro/rojo)."""
    BN.simples(c, w, h, t, costas,
               cor=("#2C303A", "#1E222B", "#161920", "#0E1015"),
               cinto="#D92626", barra="#D92626", bolso=False, botoes=None)

def _ropa_poirier(c, w, h, t, costas):
    """Camiseta casual oscura estilo Dustin Poirier en cena previa."""
    BN.simples(c, w, h, t, costas,
               cor=("#303642", "#222630", "#181C24", "#101218"),
               cinto="#1A1A1E", bolso=False, botoes=None)

def registrar_roster():
    """Registra todos los peleadores guardados en tu biblioteca en bonecos.EL."""
    # Jorge Masvidal (UFC Welterweight)
    BN.EL["masvidal"] = BN.D(
        cab="#241B18", cab2="#120D0B",
        chapeu="melena_masvidal",
        barba="#241B18", barbat=["#382B26", "#241B18", "#120D0B"],
        roupa=_ropa_masvidal,
        w=(.31, .39), h=.94, perna=.12,
    )
    # Ben Askren (UFC Welterweight / Olympic Wrestler)
    BN.EL["askren"] = BN.D(
        cab="#7C5232", cab2="#52341C",
        chapeu="afro_askren",
        bigode=("#6E482C", 0.85, "cheio"),
        roupa=_ropa_askren,
        w=(.34, .44), h=.92, perna=.12,
    )
    # Coach Mike Brown (American Top Team)
    BN.EL["mike_brown"] = BN.D(
        cab="#5C4432", cab2="#3A2A1E",
        chapeu="bone",
        roupa=_ropa_coach,
        w=(.32, .40), h=.94, perna=.11,
    )
    # Arbitro UFC (Jason Herzog / polo negro)
    BN.EL["ref_ufc"] = BN.D(
        cab="#4A423A", cab2="#2E2822",
        roupa=lambda *a: ropa_arbitro(*a, modo="mma"),
        w=(.29, .36), h=.92, perna=.11,
    )
    # Dustin Poirier (UFC Lightweight)
    BN.EL["poirier"] = BN.D(
        cab="#3E2E24", cab2="#241A14",
        barba="#3E2E24", barbat=["#523E30", "#3E2E24", "#241A14"],
        roupa=_ropa_poirier,
        w=(.31, .39), h=.94, perna=.11,
    )
    return ["masvidal", "askren", "mike_brown", "ref_ufc", "poirier"]
