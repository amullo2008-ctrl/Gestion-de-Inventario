import re, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

txt = open("pruebas.txt", encoding="utf-8").read()
blocks = re.split(r"\n(?==== CP)", txt)
casos = {}
for b in blocks:
    m = re.match(r"=== (CP\d) ", b)
    if m:
        casos[m.group(1)] = b.strip().split("\n")

def captura(lineas, ruta, titulo):
    wrapped = []
    for l in lineas:
        while len(l) > 95:
            cut = l.rfind(" ", 0, 95)
            cut = cut if cut > 0 else 95
            wrapped.append(l[:cut]); l = "    " + l[cut:].lstrip()
        wrapped.append(l)
    h = 0.42 + 0.2 * len(wrapped)
    fig = plt.figure(figsize=(9.2, h), facecolor="#1e1e1e")
    fig.text(0.015, 1 - 0.18 / h, titulo, color="#9cdcfe", family="DejaVu Sans Mono", fontsize=8, va="top")
    y = 1 - 0.45 / h
    for l in wrapped:
        color = "#d4d4d4"
        if l.startswith("Estado") and "APROBADO" in l: color = "#6a9955"
        if l.startswith("Estado") and "FALLIDO" in l: color = "#f48771"
        fig.text(0.015, y, l, color=color, family="DejaVu Sans Mono", fontsize=8, va="top")
        y -= 0.2 / h
    fig.savefig(ruta, dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)

for k, v in casos.items():
    captura(v, f"docs/{k}.png", "$ java -cp out interfaz.EjecutorPruebas")

demo = open("docs/demo_main.txt", encoding="utf-8").read().split("\n")
# Resumen corto de la interfaz: ultimas lineas (listar, por vencer, valor, retiro)
captura([l for l in demo if l.strip()][-28:], "docs/demo.png", "$ java -cp out interfaz.Main")
print(sorted(casos))
