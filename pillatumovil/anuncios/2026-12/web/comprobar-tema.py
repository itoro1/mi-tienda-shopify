# Comprueba, sin cambiar nada, que el tema publicado sigue igual que theme/
# antes de aplicar los parches de la web de diciembre.
#
#   python3 pillatumovil/anuncios/2026-12/web/comprobar-tema.py [TEMA_ID]
#
# Baja el tema (solo lectura, con tools/shopify/bajar_todo.py) a una carpeta
# temporal y compara cada archivo de theme/. Los .json se comparan como datos
# (Shopify les añade un comentario arriba). Sale con 0 si no hay diferencias
# y con 1 si las hay: entonces no aplique los parches sin mirarlas.
import json, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
PTM = os.path.normpath(os.path.join(AQUI, '..', '..', '..'))
TEMA_LOCAL = os.path.join(PTM, 'theme')
tema = sys.argv[1] if len(sys.argv) > 1 else '207877767516'

def datos(ruta):
    s = open(ruta, encoding='utf-8').read()
    if ruta.endswith('.json'):
        try:
            return json.loads(re.sub(r'^\s*/\*.*?\*/', '', s, flags=re.S))
        except ValueError:
            pass
    return s

with tempfile.TemporaryDirectory() as vivo:
    subprocess.run([sys.executable, os.path.join(PTM, 'tools', 'shopify', 'bajar_todo.py'), tema, vivo], check=True)
    distintos, faltan = [], []
    for raiz, _, archivos in os.walk(TEMA_LOCAL):
        for a in archivos:
            local = os.path.join(raiz, a)
            rel = os.path.relpath(local, TEMA_LOCAL)
            if not rel.endswith(('.liquid', '.json', '.css', '.js', '.svg')):
                continue
            remoto = os.path.join(vivo, rel)
            if not os.path.exists(remoto):
                faltan.append(rel)
            elif datos(local) != datos(remoto):
                distintos.append(rel)
    ya = os.path.exists(os.path.join(vivo, 'snippets', 'ps-regalo.liquid'))
    print('Tema', tema)
    print('  ps-regalo.liquid ya publicado:', 'sí (no aplique regalo-cable.patch otra vez)' if ya else 'no')
    for r in faltan:
        print('  FALTA en el tema publicado:', r)
    for r in distintos:
        print('  DISTINTO del tema publicado:', r)
    if distintos or faltan:
        print('Hay diferencias: baje esos archivos (ptm.py bajar) o revíselos antes de aplicar los parches.')
        sys.exit(1)
    print('Sin diferencias: theme/ es igual que el tema publicado. Puede aplicar los parches.')
