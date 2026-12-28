"""Efectos de sonido sintetizados (sin copyright) para MMA y WWE."""
import numpy as np
from sons import SR, norm, baque, estalo, tinido, gente_

def campana(dur=1.4, freq=920.0):
    """Campana metalica de inicio/fin de round."""
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    sig = (
        0.55 * np.sin(2 * np.pi * freq * t) * np.exp(-t * 2.4)
        + 0.30 * np.sin(2 * np.pi * (freq * 2.02) * t) * np.exp(-t * 3.8)
        + 0.15 * np.sin(2 * np.pi * (freq * 3.17) * t) * np.exp(-t * 6.0)
    )
    return norm(sig.astype(np.float32))

def golpe_ko():
    """Impacto seco de golpe / nocaut."""
    b = baque(0.32, 58, 12)
    e = estalo(280, 1100, 0.08)
    n = max(len(b), len(e))
    out = np.zeros(n, np.float32)
    out[:len(b)] += b * 0.85
    out[:len(e)] += e * 0.65
    return norm(out)

def arena(dur=8.0, seed=7):
    """Murmullo / rugido de arena deportiva."""
    return norm(gente_(dur, 30, seed))
