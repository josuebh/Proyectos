"""Revisa la página antes de publicarla. Solo usa la biblioteca estándar.

    python comprobar.py

Falla si en esta carpeta hay algo que no deba salir, si la página se ha tocado a
mano o si lleva datos que tienen que quedarse en el libro privado.
"""
from base64 import b64encode
from datetime import date
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

RAIZ = Path(__file__).resolve().parent
PERMITIDOS = {"index.html", "portada.png", "comprobar.py", "README.md", "OFL.txt"}
IMAGENES = {".png", ".jpg", ".jpeg", ".webp"}         # se pueden añadir imágenes para el README
CAMPOS = {"fecha", "id", "clase", "ambito", "titulo", "resumen", "url", "tipoFuente", "grupo", "directa", "indirecta",
          "impacto", "tipoFecha", "conocido", "aviso", "canarias", "notaCanarias", "otras"}
fallos = []


def exigir(condicion, texto):
    if not condicion:
        fallos.append(texto)


ficheros = {p.relative_to(RAIZ).as_posix() for p in RAIZ.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
for sobra in sorted(f for f in ficheros - PERMITIDOS if "/" in f or Path(f).suffix.lower() not in IMAGENES):
    fallos.append(f"No debería estar aquí: {sobra}")
exigir("index.html" in ficheros, "Falta index.html")

if "index.html" in ficheros:
    crudo = (RAIZ / "index.html").read_bytes()
    exigir(b"\r\n" not in crudo, "Los finales de línea han cambiado. Falta «* -text» en .gitattributes")
    pagina = crudo.decode("utf8")
    guiones = re.findall(r"<script>(.*?)</script>", pagina, re.S)
    politica = re.search(r"script-src ((?:'sha256-[\w+/=]+' ?)+);", pagina)
    huellas = [f"'sha256-{b64encode(sha256(g.encode('utf8')).digest()).decode()}'" for g in guiones]
    exigir(guiones and politica and huellas == politica[1].split(),
           "Los guiones no coinciden con su huella: la página se ha editado a mano. Vuelve a compilarla.")
    sin_guiones = re.sub(r"<script.*?</script>", "", pagina, flags=re.S)
    exigir("{{" not in sin_guiones, "Quedan huecos de la plantilla sin rellenar")
    exigir(not re.search(r"<(?:img|iframe|script|source)[^>]+src=[\"']https?:", sin_guiones) and not re.search(r"<link(?![^>]*rel=\"canonical\")[^>]+href=[\"']https?:", sin_guiones),
           "La página carga recursos de otro sitio")
    exigir(not re.search(r"ransomware\.live/id/", pagina), "Hay un enlace que nombra a una entidad señalada sin confirmar")
    exigir(not re.search(r"[?&](?:utm_\w+|lctg|trk|fbclid|gclid)=", pagina), "Hay enlaces con parámetros de seguimiento")
    exigir("portada.png" not in pagina or "portada.png" in ficheros, "La página anuncia portada.png y no está")
    datos = re.search(r'<script type="application/json" id="datos">(.*?)</script>', pagina, re.S)
    try:
        d = json.loads(datos[1])
        fichas = [dict(zip(d["columnas"], f)) for f in d["fichas"]]
        exigir(set(d["columnas"]) == CAMPOS, f"Campos no previstos: {sorted(set(d['columnas']) ^ CAMPOS)}")
        exigir(len({f["id"] for f in fichas}) == len(fichas) > 0, "Hay identificadores repetidos o no hay fichas")
        for f in fichas:
            date.fromisoformat(f["fecha"])
            exigir(f["fecha"] <= d["corte"], f"{f['id']}: fecha posterior al corte")
            exigir(all(u.startswith("https://") for u in [f["url"], *f["otras"]]), f"{f['id']}: enlace sin https")
            exigir(f["clase"] not in ("Reivindicación", "Indicio") or not (f["directa"] or f["indirecta"] or f["impacto"]),
                   f"{f['id']}: un caso sin confirmar no puede sumar en los indicadores")
            exigir(f["clase"] == "Reivindicación" or f'id="ficha={f["id"]}"' in pagina, f"{f['id']}: no está en la versión de lectura")
        print(f"{len(fichas)} fichas, corte {d['corte']}, edición {d['edicion']}")
    except (TypeError, KeyError, ValueError) as e:
        fallos.append(f"Los datos no se pueden leer: {e}")

if fallos:
    sys.exit("No se publica:\n- " + "\n- ".join(fallos))
print("Se puede publicar.")
