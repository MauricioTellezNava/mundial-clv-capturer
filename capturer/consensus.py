"""De-vig de cuotas y consenso multi-fuente. Puro: sin red."""
from statistics import median


def devig_decimal(decimal_odds):
    """[cuota_h, cuota_d, cuota_a] decimales -> (h,d,a) implícitas normalizadas."""
    implied = [1.0 / o for o in decimal_odds]
    s = sum(implied)
    if s <= 0:
        raise ValueError(f"cuotas inválidas: {decimal_odds}")
    return tuple(p / s for p in implied)


def consensus(sources):
    """Lista de (h,d,a) ya de-vigeadas -> mediana por outcome, renormalizada."""
    if not sources:
        raise ValueError("sin fuentes para consenso")
    med = [median(s[i] for s in sources) for i in range(3)]
    total = sum(med)
    return tuple(m / total for m in med)
