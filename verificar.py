import json, hashlib
from temporal_engine.core import analizar_dict

sello = json.load(open("sello.json"))
data = open(sello["archivo"], "rb").read()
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
