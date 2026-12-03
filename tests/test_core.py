from temporal_engine.core import jdn, tzolkin_haab, analizar_dict
from datetime import date

def test_jdn_conocido():
    assert jdn(date(2026, 12, 2)) == 2461377

def test_tzolkin_haab_bloqueado():
    t, h = tzolkin_haab(date(2026, 12, 2))
    assert t == "2 Ix"
    assert h == "7 Mak"

def test_analizar_dict_tiene_claves():
    d = analizar_dict("2026-12-02")
    assert d["dia_juliano"] == 2461377
    assert d["tzolkin"] == "2 Ix"
    assert "saros_proximo" in d
