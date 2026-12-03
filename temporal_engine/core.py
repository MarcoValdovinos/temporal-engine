import math
from datetime import date, timedelta

ANIO_SOLAR = 365.2422
MES_LUNAR = 29.53059
SAROS_DIAS = 6585.32
TZOLKIN_NOMBRES = ["Imix","Ik","Akbal","Kan","Chicchan","Cimi","Manik","Lamat","Muluk","Ok","Chuen","Eb","Ben","Ix","Men","Kib","Kaban","Etznab","Kawak","Ajaw"]
HAAB_MESES = ["Pop","Wo","Sip","Sotz","Sek","Xul","Yaxkin","Mol","Chen","Yax","Sak","Keh","Mak","Kankin","Muwan","Pax","Kayab","Kumku","Wayeb"]

def jdn(d):
    return d.toordinal() + 1721425

def tzolkin_haab(d):
    j = jdn(d)
    offset = j - 584283
    num = (offset + 3) % 13 + 1
    nombre = TZOLKIN_NOMBRES[(offset + 19) % 20]
    pos = (offset + 348) % 365
    if pos >= 360:
        haab = f"{pos - 360} Wayeb"
    else:
        haab = f"{pos % 20} {HAAB_MESES[pos // 20]}"
    return f"{num} {nombre}", haab

def analizar_dict(fecha_str):
    y, m, dd = map(int, fecha_str.split("-"))
    f = date(y, m, dd)
    t, h = tzolkin_haab(f)
    base_saros = date(2024, 4, 8)
    diff = (f - base_saros).days
    prox = base_saros + timedelta(days=math.ceil(diff / SAROS_DIAS) * SAROS_DIAS if diff > 0 else 0)
    return {
        "fecha": str(f),
        "dia_juliano": jdn(f),
        "tzolkin": t,
        "haab": h,
        "metonico_pos": f.year % 19,
        "saros_proximo": str(prox),
        "anio_solar": ANIO_SOLAR,
        "mes_lunar": MES_LUNAR,
    }
