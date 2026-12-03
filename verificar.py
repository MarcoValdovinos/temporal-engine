import json, hashlib, os
from temporal_engine.core import analizar_dict

base = os.path.dirname(os.path.abspath(__file__))
sello = json.load(open(os.path.join(base, "sello.json")))
ruta = sello["archivo"]
if not os.path.isabs(ruta):
    ruta = os.path.join(base, ruta)
data = open(ruta, "rb").read()
sha = hashlib.sha256(data).hexdigest()
print(f"sha en sello: {sello['sha256']}")
print(f"sha real   : {sha}")
print(f"sha coincide: {sha == sello['sha256']}")
calc = analizar_dict(sello["fecha"])
print(f"JDN sello: {sello['dia_juliano']} | JDN calc: {calc['dia_juliano']} | coincide: {sello['dia_juliano'] == calc['dia_juliano']}")
print(f"Tzolkin sello: {sello['tzolkin']} | Tzolkin calc: {calc['tzolkin']} | coincide: {sello['tzolkin'] == calc['tzolkin']}")
if sha == sello["sha256"] and sello["dia_juliano"] == calc["dia_juliano"]:
    print("SELLO VERIFICADO: archivo no cambiado y ciclo correcto")
else:
    print("SELLO ROTO: archivo cambiado o ciclo no cuadra")
