"""Sets 3D modulares para MMA (UFC, PRIDE) y WWE en Blender."""
import math
from kit import *
import pecas3 as P3

PALETAS = {
    "ufc": dict(
        lona="#C8CCD2", borde="#14161B", acento="#D92626", acento2="#2B6CE0",
        cuerdas="#1E222A", fondo="#0C0E14", luz="#FFF2E0", neon="#FF3B30",
    ),
    "pride": dict(
        lona="#ECEFF4", borde="#122B5C", acento="#1E60D5", acento2="#E6B830",
        cuerdas="#FFFFFF", fondo="#081228", luz="#EEF6FF", neon="#3A86FF",
    ),
    "wwe": dict(
        lona="#D6DAE2", borde="#121218", acento="#E02020", acento2="#2060E0",
        cuerdas="#D92626", fondo="#0A0A14", luz="#FFF4E6", neon="#FF2E63",
    ),
}

def _arena_base(pal, titulo_fondo="FIGHT NIGHT", sub_fondo=None, rampa=False):
    # Atmosfera oscura de arena con focos superiores
    mundo(ceu="ceu4_noite", amb="#1B2238", forca=0.55, brilho=0.85, chao=pal["fondo"])
    sol(d=(-0.35, 0.45, -0.82), forca=2.6, cor=pal["luz"], ang=0.9)
    luz((0, -1.5, 6.2), forca=420, cor=pal["luz"], raio=1.2)
    luz((-4.5, 2.0, 5.5), forca=260, cor=pal["acento"], raio=1.0)
    luz((4.5, 2.0, 5.5), forca=260, cor=pal["acento2"], raio=1.0)

    # Piso de arena
    m_piso = mat("arena_piso", pal["fondo"], rug=0.9)
    caixa("piso_arena", (46, 46, 0.2), (0, 8, -0.1), m_piso, bis=0)

    # Gradas estilizadas al fondo
    m_grada = mat("grada", "#141824", rug=0.85)
    m_pub = mat("pub_luz", pal["neon"], rug=0.4, emi=1.8, cor_emi=pal["neon"])
    for i in range(5):
        y = 11.5 + i * 2.2
        z = 0.6 + i * 0.85
        caixa(f"grada_{i}", (28, 1.8, 0.8), (0, y, z), m_grada, bis=0.02)
    # Lucecitas del publico (camaras/celulares)
    for k in range(18):
        x = -10.5 + k * 1.25
        y = 11.0 + (k % 4) * 2.2
        z = 1.15 + (k % 4) * 0.85
        caixa(f"fl_{k}", (0.12, 0.06, 0.12), (x, y, z), m_pub, bis=0)

    # Estructura superior de focos (truss)
    m_truss = mat("truss", "#242834", rug=0.5, met=0.6)
    m_foco = mat("foco_emi", "#FFFFFF", rug=0.2, emi=6.0, cor_emi=pal["luz"])
    caixa("truss_top", (10.5, 0.35, 0.35), (0, 2.0, 6.6), m_truss, bis=0.01)
    for x in (-4.0, -2.0, 0.0, 2.0, 4.0):
        caixa(f"foco_{x}", (0.75, 0.35, 0.18), (x, 2.0, 6.32), m_foco, bis=0.01)

    # Pantalla gigante / TitanTron al fondo
    m_pant = mat("pant_marco", "#181C26", rug=0.5, met=0.4)
    m_led = mat("pant_led", pal["acento"], rug=0.3, emi=1.4, cor_emi=pal["acento"])
    m_led2 = mat("pant_led2", pal["acento2"], rug=0.3, emi=1.1, cor_emi=pal["acento2"])
    caixa("pant_marco", (8.8, 0.3, 3.4), (0, 9.2, 4.2), m_pant, bis=0.04)
    caixa("pant_barra_t", (8.4, 0.12, 0.18), (0, 9.02, 5.75), m_led, bis=0)
    caixa("pant_barra_b", (8.4, 0.12, 0.18), (0, 9.02, 2.65), m_led2, bis=0)
    if titulo_fondo:
        w_tit = min(7.2, max(2.8, len(titulo_fondo) * 0.72))
        P3.letreiro(titulo_fondo, (0, 8.95, 4.68), w_tit, cor="#FFFFFF")
    if sub_fondo:
        w_sub = min(5.4, max(2.6, len(sub_fondo) * 0.42))
        P3.letreiro(sub_fondo, (0, 8.95, 3.35), w_sub, cor=pal["acento2"])

    if rampa:
        m_rampa = mat("rampa", "#1D2230", rug=0.55, met=0.2)
        caixa("rampa_ent", (2.6, 5.8, 0.28), (0, 5.8, 0.14), m_rampa, bis=0.02)
        caixa("rampa_l", (0.12, 5.8, 0.08), (-1.28, 5.8, 0.31), m_led, bis=0)
        caixa("rampa_r", (0.12, 5.8, 0.08), (1.28, 5.8, 0.31), m_led, bis=0)

def octagono(paleta="ufc", titulo_fondo="UFC", sub_fondo="MAIN EVENT", texto_fald="OCTAGON", z0=0.0):
    """Set 3D de octagono estilo UFC con postes, reja estilizada y luces de arena."""
    pal = PALETAS.get(paleta, PALETAS["ufc"])
    _arena_base(pal, titulo_fondo=titulo_fondo, sub_fondo=sub_fondo, rampa=False)

    m_lona = mat("oct_lona", pal["lona"], rug=0.82)
    m_borde = mat("oct_borde", pal["borde"], rug=0.72)
    m_rojo = mat("oct_rojo", pal["acento"], rug=0.55)
    m_azul = mat("oct_azul", pal["acento2"], rug=0.55)
    m_reja = mat("oct_reja", "#262B36", rug=0.45, met=0.75)

    # Plataforma octogonal (radio ~4.2m, altura 0.45m; la superficie queda en z=z0)
    h_plat = 0.48
    cil("oct_base", 4.35, h_plat, (0, 1.5, z0 - h_plat / 2), m_borde, n=8, liso=False)
    cil("oct_lona", 4.05, 0.06, (0, 1.5, z0 - 0.02), m_lona, n=8, liso=False)

    # 8 postes + barandillas de la jaula (dejamos el frente abierto para la camara)
    R = 4.05
    cy = 1.5
    pts = []
    for i in range(8):
        ang = math.radians(22.5 + i * 45)
        x = R * math.cos(ang)
        y = cy + R * math.sin(ang)
        pts.append((x, y, ang))
        # Postes traseros y laterales (evitamos tapar el primer plano de camara)
        if y > cy - 2.2:
            m_pad = m_rojo if i in (0, 1) else (m_azul if i in (3, 4) else m_borde)
            cil(f"poste_{i}", 0.14, 1.85, (x, y, z0 + 0.92), m_pad, n=12)

    # Travesanos y barrotes finos de la reja trasera/lateral
    for i in range(8):
        x1, y1, _ = pts[i]
        x2, y2, _ = pts[(i + 1) % 8]
        if y1 < cy - 2.0 or y2 < cy - 2.0:
            continue
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy)
        rot_z_ang = math.atan2(dy, dx)
        # Borde superior acolchado y riel inferior
        caixa(f"riel_top_{i}", (dist, 0.11, 0.11), (mx, my, z0 + 1.82), m_borde, r=(0, 0, rot_z_ang), bis=0.02)
        caixa(f"riel_bot_{i}", (dist, 0.07, 0.07), (mx, my, z0 + 0.12), m_reja, r=(0, 0, rot_z_ang), bis=0.01)
        # Malla ligera (verticales + horizontales) para silueta de jaula limpia
        for frac in (0.2, 0.4, 0.6, 0.8):
            bx = x1 + dx * frac
            by = y1 + dy * frac
            cil(f"bar_{i}_{frac}", 0.016, 1.70, (bx, by, z0 + 0.95), m_reja, n=6)
        for hz in (0.55, 1.0, 1.45):
            caixa(f"hwire_{i}_{hz}", (dist, 0.018, 0.018), (mx, my, z0 + hz), m_reja, r=(0, 0, rot_z_ang), bis=0)

    if texto_fald:
        P3.letreiro(texto_fald, (0, cy - 3.92, z0 - 0.24), 2.4, cor="#FFFFFF")

def ring(paleta="pride", titulo_fondo="PRIDE FC", sub_fondo="SAITAMA ARENA", texto_fald="PRIDE", rampa=True, z0=0.0):
    """Set 3D de ring cuadrado estilo PRIDE FC o WWE con 4 esquineros, cuerdas y rampa."""
    pal = PALETAS.get(paleta, PALETAS["pride"])
    _arena_base(pal, titulo_fondo=titulo_fondo, sub_fondo=sub_fondo, rampa=rampa)

    m_lona = mat("ring_lona", pal["lona"], rug=0.80)
    m_fald = mat("ring_fald", pal["borde"], rug=0.72)
    m_c1 = mat("ring_c1", pal["acento"], rug=0.5)
    m_c2 = mat("ring_c2", pal["acento2"], rug=0.5)
    m_post = mat("ring_post", "#262A34", rug=0.4, met=0.7)
    m_cuerda = mat("ring_cuerda", pal["cuerdas"], rug=0.55)

    cy = 1.6
    W = 5.6
    h_plat = 0.65
    caixa("ring_base", (W + 0.35, W + 0.35, h_plat), (0, cy, z0 - h_plat / 2), m_fald, bis=0.02)
    caixa("ring_lona", (W, W, 0.06), (0, cy, z0 - 0.02), m_lona, bis=0.01)

    # 4 postes de esquina y esquineros acolchados
    hW = W / 2
    esquinas = [
        (-hW, cy - hW, m_c1),
        ( hW, cy - hW, m_c2),
        ( hW, cy + hW, m_c1),
        (-hW, cy + hW, m_c2),
    ]
    for i, (ex, ey, mp) in enumerate(esquinas):
        cil(f"rpost_{i}", 0.09, 1.85, (ex, ey, z0 + 0.85), m_post, n=12)
        # Esquineros (solo traseros y laterales para no tapar camara)
        for hz in (0.52, 0.92, 1.32):
            sx = -0.22 if ex > 0 else 0.22
            sy = -0.22 if ey > cy else 0.22
            caixa(f"pad_{i}_{hz}", (0.28, 0.14, 0.20), (ex + sx, ey + sy, z0 + hz), mp,
                  r=(0, 0, math.atan2(-sy, -sx) + math.pi / 2), bis=0.03)

    # 3 cuerdas en fondo, izquierda y derecha (frente libre para toma limpia)
    for hz in (0.52, 0.92, 1.32):
        # Fondo
        cil(f"c_back_{hz}", 0.024, W, (0, cy + hW, z0 + hz), m_cuerda, rot=(0, math.pi / 2, 0), n=8)
        # Izquierda y derecha
        cil(f"c_izq_{hz}", 0.024, W, (-hW, cy, z0 + hz), m_cuerda, rot=(math.pi / 2, 0, 0), n=8)
        cil(f"c_der_{hz}", 0.024, W, ( hW, cy, z0 + hz), m_cuerda, rot=(math.pi / 2, 0, 0), n=8)

    if texto_fald:
        P3.letreiro(texto_fald, (0, cy - hW - 0.20, z0 - 0.30), 3.2, cor="#FFFFFF")

def backstage(paleta="ufc", titulo_fondo="WEIGH-IN", sub_fondo="OFFICIAL", bascula=True, mesa_prensa=False):
    """Set 3D de pesaje oficial / rueda de prensa / backstage."""
    pal = PALETAS.get(paleta, PALETAS["ufc"])
    mundo(ceu="ceu4_noite", amb="#22283C", forca=0.65, brilho=0.9, chao="#12141C")
    sol(d=(-0.3, 0.5, -0.8), forca=3.0, cor="#FFF6EB", ang=0.8)
    luz((0, -1.5, 4.5), forca=320, cor="#FFFFFF", raio=1.0)
    luz((-3.5, 0.5, 3.8), forca=180, cor=pal["acento"], raio=0.8)
    luz((3.5, 0.5, 3.8), forca=180, cor=pal["acento2"], raio=0.8)

    m_piso = mat("bs_piso", "#181B24", rug=0.7)
    m_tarima = mat("bs_tarima", "#242836", rug=0.65)
    m_wall = mat("bs_wall", "#141824", rug=0.75)
    m_ac = mat("bs_ac", pal["acento"], rug=0.45, emi=0.9, cor_emi=pal["acento"])
    m_ac2 = mat("bs_ac2", pal["acento2"], rug=0.45, emi=0.8, cor_emi=pal["acento2"])
    m_metal = mat("bs_met", "#B0B8C4", rug=0.3, met=0.85)

    caixa("bs_piso", (24, 20, 0.2), (0, 4, -0.1), m_piso, bis=0)
    caixa("bs_tarima", (6.8, 3.6, 0.22), (0, 1.4, -0.11), m_tarima, bis=0.02)
    # Pared de patrocinadores / prensa
    caixa("bs_wall", (8.4, 0.25, 4.2), (0, 3.4, 2.0), m_wall, bis=0.02)
    caixa("bs_stripe_t", (8.2, 0.08, 0.16), (0, 3.24, 3.75), m_ac, bis=0)
    caixa("bs_stripe_b", (8.2, 0.08, 0.16), (0, 3.24, 0.45), m_ac2, bis=0)

    if titulo_fondo:
        P3.letreiro(titulo_fondo, (0, 3.20, 2.75), 5.6, cor="#FFFFFF")
    if sub_fondo:
        P3.letreiro(sub_fondo, (0, 3.20, 1.85), 3.6, cor=pal["acento2"])

    if bascula:
        # Bascula de pesaje al centro
        caixa("basc_base", (0.72, 0.62, 0.12), (0, 1.2, 0.06), m_metal, bis=0.02)
        cil("basc_poste", 0.045, 1.25, (0, 1.48, 0.68), m_metal, n=12)
        caixa("basc_visor", (0.52, 0.14, 0.22), (0, 1.48, 1.35), m_tarima, bis=0.02)
        caixa("basc_led", (0.42, 0.04, 0.12), (0, 1.40, 1.35), m_ac, bis=0)

    if mesa_prensa:
        caixa("mesa_top", (3.6, 0.9, 0.78), (0, 1.2, 0.39), m_tarima, bis=0.02)
        caixa("mesa_frente", (3.4, 0.06, 0.14), (0, 0.73, 0.62), m_ac, bis=0)
        for mx in (-1.0, 0.0, 1.0):
            cil(f"mic_p_{mx}", 0.015, 0.28, (mx, 1.0, 0.92), m_metal, n=8)
            cil(f"mic_c_{mx}", 0.04, 0.06, (mx, 1.0, 1.08), m_piso, n=10)
