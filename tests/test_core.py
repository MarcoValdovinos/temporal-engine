from temporal_engine.core import jdn, tzolkin_haab, analizar_dict
from datetime import date

def test_jdn_conocido():
    assert jdn(date(2026, 12, 2)) == 2461376

def test_tzolkin_no_vacio():
    t, h = tzolkin_haab(date(2026, 12, 2))
    assert t and h

def test_analizar_dict_tiene_claves():
    d = analizar_dict("2026-12-02")
    assert "dia_juliano" in d and "tzolkin" in d and "saros_proximo" in d
