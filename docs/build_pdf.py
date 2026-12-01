import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, KeepTogether)
from PIL import Image as PILImage

REPO = "https://github.com/TU-USUARIO/inventario-poo-java"

base = ParagraphStyle("base", fontName="Times-Roman", fontSize=12, leading=16, alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", parent=base, fontName="Times-Bold", fontSize=14, leading=18, spaceBefore=12, spaceAfter=6, alignment=0)
h2 = ParagraphStyle("h2", parent=base, fontName="Times-Bold", fontSize=12, spaceBefore=8, spaceAfter=4, alignment=0)
title = ParagraphStyle("title", parent=base, fontName="Times-Bold", fontSize=18, leading=24, alignment=TA_CENTER, spaceAfter=10)
center = ParagraphStyle("center", parent=base, alignment=TA_CENTER)
cell = ParagraphStyle("cell", parent=base, fontSize=11, leading=14, alignment=0, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Times-Bold")
bullet = ParagraphStyle("bullet", parent=base, leftIndent=18, bulletIndent=6, spaceAfter=3)
code = ParagraphStyle("code", parent=base, fontName="Courier", fontSize=10, leading=12, alignment=0, leftIndent=12)

def P(t, s=base): return Paragraph(t, s)
def B(t): return Paragraph(t, bullet, bulletText="\u2022")

def tabla(filas, widths, header=True):
    data = [[Paragraph(str(c), cellb if (header and i == 0) else cell) for c in f] for i, f in enumerate(filas)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return t

def imagen(ruta, ancho_cm):
    w, h = PILImage.open(ruta).size
    ancho = ancho_cm * cm
    return Image(ruta, width=ancho, height=ancho * h / w)

# resultados reales de la ejecucion
txt = open("pruebas.txt", encoding="utf-8").read()
obtenido = dict(re.findall(r"=== (CP\d) .*?\nObtenido: (.*?)\nEstado  : (\w+)", txt, flags=re.S) and
                [(m[0], (m[1], m[2])) for m in re.findall(r"=== (CP\d) .*?\nObtenido: (.*?)\nEstado  : (\w+)", txt, flags=re.S)])

s = []
# Portada simple
s += [Spacer(1, 3 * cm), P("Sistema de Gestión de Inventario para una Pequeña Empresa", title),
      P("Informe técnico: Programación Orientada a Objetos en Java", center), Spacer(1, 1 * cm),
      P("Asignatura: ____________________________", center),
      P("Integrantes: ____________________________", center),
      P("Docente: ____________________________", center),
      P("Fecha: 30 de noviembre de 2026", center),
      P("Repositorio: " + REPO, center), PageBreak()]

# 1
s += [P("1. Formulación del Problema", h1), P("1.1 Descripción del Escenario", h2),
      P("Se analiza una pequeña empresa llamada «Minimercado La Esquina» (escenario ficticio planteado para este "
        "trabajo). El negocio vende abarrotes y artículos de ferretería básica. Hoy el inventario se lleva en un cuaderno, "
        "lo que genera errores frecuentes: no se sabe cuánto stock queda de cada producto, se compran más unidades de las que "
        "caben en la bodega y los productos con fecha de caducidad se vencen antes de venderse, lo que representa pérdidas de dinero."),
      P("El dueño necesita un sistema sencillo que registre los productos con sus datos, controle las entradas y salidas de "
        "mercadería, calcule cuánto vale el inventario y avise qué productos están por vencer. En el negocio conviven dos tipos de "
        "producto con comportamientos distintos: los perecederos (leche, yogurt, pan), que tienen fecha de vencimiento y pierden "
        "valor al acercarse a ella, y los no perecederos (tornillos, clavos, herramientas), que se guardan en una ubicación de la bodega y "
        "mantienen su valor."),
      P("Requisitos funcionales que debe cubrir el sistema:"),
      B("<b>RF1:</b> Registrar un nuevo producto en el inventario."),
      B("<b>RF2:</b> Retirar stock de un producto (venta o salida)."),
      B("<b>RF3:</b> Calcular el valor total del inventario."),
      B("<b>RF4:</b> Consultar los productos que están vencidos o por vencer."),
      P("1.2 Identificación de Variables", h2)]
s += [tabla([
    ["Variable", "Tipo de dato", "Descripción"],
    ["código", "String", "Identificador único generado por el sistema (P001, P002, …)."],
    ["nombre", "String", "Nombre del producto; obligatorio y sin repetirse."],
    ["tipo", "TipoProducto", "PERECEDERO o NO_PERECEDERO."],
    ["cantidad", "int", "Unidades en stock; entero mayor que cero al registrar."],
    ["precio", "double", "Precio unitario de compra en dólares (USD); mayor que cero."],
    ["fechaVencimiento", "LocalDate", "Solo perecederos; no puede ser anterior a la fecha actual."],
    ["ubicacionBodega", "String", "Solo no perecederos; lugar donde se guarda (ej. Estante A1)."],
    ["fechaActual", "LocalDate", "Fecha de referencia del sistema para evaluar vencimientos."],
    ["costo total", "double", "cantidad × precio; se usa para controlar el presupuesto."],
], [3.6 * cm, 3.2 * cm, 9.6 * cm]), Spacer(1, 8)]
s += [P("1.3 Restricciones del Sistema", h2),
      B("<b>Presupuesto:</b> la inversión total en inventario no puede superar 1000.00 USD (configurable; en las pruebas se usa 500.00 USD)."),
      B("<b>Espacio:</b> la bodega admite como máximo 500 unidades en total (en las pruebas se usa 200)."),
      B("<b>Tiempos:</b> un producto perecedero se considera «por vencer» cuando faltan 7 días o menos; en ese caso su valor se reduce 50 % "
        "porque debe rematarse, y si ya venció su valor es 0."),
      B("<b>Técnicas:</b> aplicación de consola en Java, sin base de datos (los datos viven en memoria mientras el programa está abierto), "
        "con código organizado en los paquetes modelo, negocio e interfaz, y control de versiones con GitHub."),
      PageBreak()]

# 2
s += [P("2. Propuesta de Alternativas", h1),
      P("Se plantean dos soluciones técnicas basadas en conceptos de POO. Ambas resuelven los cuatro requisitos, pero con una "
        "organización distinta del código."),
      P("2.1 Alternativa A: jerarquía de clases con herencia y polimorfismo", h2),
      P("Se define una clase abstracta <b>Producto</b> con los datos comunes (código, nombre, cantidad, precio) y dos subclases: "
        "<b>ProductoPerecedero</b> y <b>ProductoNoPerecedero</b>."),
      B("<b>Encapsulamiento:</b> todos los atributos son privados; solo se modifican mediante métodos controlados (por ejemplo, "
        "<i>retirarStock</i>) y la clase Inventario valida los datos antes de crear cualquier objeto."),
      B("<b>Herencia:</b> las dos subclases reutilizan los atributos y métodos de Producto y agregan solo lo propio "
        "(fecha de vencimiento o ubicación en bodega)."),
      B("<b>Polimorfismo:</b> Producto declara el método abstracto <i>calcularValorInventario(hoy)</i>. Cada subclase lo implementa a su manera: "
        "el no perecedero devuelve cantidad × precio y el perecedero aplica el descuento o el valor cero. Inventario recorre una lista de "
        "Producto y llama al método sin preguntar de qué tipo es cada uno."),
      P("<b>Ventajas:</b> cada tipo de producto tiene su lógica en su propia clase, no hay atributos vacíos, y para agregar un tipo nuevo "
        "(por ejemplo, ProductoFrágil) basta con crear otra subclase sin modificar las existentes. "
        "<b>Desventajas:</b> hay más clases y archivos, y se necesita entender bien la herencia."),
      P("2.2 Alternativa B: una sola clase Producto con atributo de tipo", h2),
      P("Se usa una única clase <b>Producto</b> que tiene todos los campos posibles (código, nombre, cantidad, precio, tipo, fechaVencimiento, "
        "ubicacionBodega) y un atributo <i>tipo</i> que indica de qué clase de producto se trata."),
      B("<b>Encapsulamiento:</b> sí, con atributos privados, getters y setters."),
      B("<b>Herencia:</b> no se usa."),
      B("<b>Polimorfismo:</b> no se usa; el cálculo del valor se resuelve con condicionales (<i>if tipo == PERECEDERO …</i>) dentro de la misma clase."),
      P("<b>Ventajas:</b> es más corta y simple de escribir al inicio, con un solo archivo para el modelo. "
        "<b>Desventajas:</b> los campos que no aplican quedan en <i>null</i> (un tornillo no tiene fecha de vencimiento), la clase mezcla responsabilidades, "
        "y cada tipo nuevo obliga a editar la clase y todos sus condicionales, con riesgo de introducir errores."),
      PageBreak()]

# 3
s += [P("3. Selección y Justificación", h1), P("3.1 Comparación de las alternativas", h2),
      tabla([
          ["Criterio", "Alternativa A (jerarquía)", "Alternativa B (clase única)"],
          ["Encapsulamiento", "Sí", "Sí"],
          ["Herencia", "Sí (Producto → 2 subclases)", "No"],
          ["Polimorfismo", "Sí (calcularValorInventario)", "No (if/else por tipo)"],
          ["Atributos sin uso", "Ninguno", "Varios campos en null"],
          ["Agregar un tipo nuevo", "Crear una subclase", "Modificar la clase y sus condicionales"],
          ["Facilidad de pruebas", "Cada comportamiento se prueba por separado", "Se prueban todas las ramas en una sola clase"],
          ["Cantidad de código inicial", "Mayor", "Menor"],
      ], [4 * cm, 6.2 * cm, 6.2 * cm]), Spacer(1, 8),
      P("3.2 Alternativa elegida y argumentos técnicos", h2),
      P("Se elige la <b>Alternativa A</b> por las siguientes razones:"),
      B("<b>Refleja el problema real:</b> el negocio tiene dos tipos de producto con reglas diferentes. Modelarlos como clases distintas hace que el código sea fiel al escenario."),
      B("<b>Polimorfismo útil:</b> el cálculo del valor total (RF3) recorre todos los productos con una sola llamada, y la regla de descuento de los perecederos "
        "queda dentro de ProductoPerecedero. Si el dueño cambia esa regla, solo se toca una clase."),
      B("<b>Extensibilidad:</b> agregar un tercer tipo no obliga a modificar el código que ya funciona (principio abierto/cerrado)."),
      B("<b>Código más limpio:</b> sin campos nulos ni cadenas de condicionales, lo que reduce errores y facilita el mantenimiento."),
      B("<b>Costo aceptable:</b> la desventaja (más archivos) es pequeña frente a los beneficios para un sistema que puede crecer."),
      PageBreak(),
      KeepTogether([P("3.3 Diagrama UML de clases", h2),
      P("El diagrama muestra la jerarquía de Producto, la composición entre Inventario y sus productos, la excepción de validación y las clases de interfaz "
        "que usan el inventario (los paquetes son modelo, negocio e interfaz)."),
      imagen("docs/uml.png", 16.4)]), PageBreak()]

# 4
s += [P("4. Documentación y Evidencias", h1), P("4.1 Repositorio del código fuente", h2),
      P("Enlace público al repositorio de GitHub: " + REPO),
      P("Estructura del proyecto organizada en paquetes:"),
      P("src/modelo: Producto, ProductoPerecedero, ProductoNoPerecedero, TipoProducto<br/>"
        "src/negocio: Inventario, ValidacionException<br/>"
        "src/interfaz: Main, EjecutorPruebas", code),
      P("Para compilar y ejecutar (requiere JDK 17 o superior):"),
      P("javac -d out $(find src -name \"*.java\")<br/>java -cp out interfaz.Main<br/>java -cp out interfaz.EjecutorPruebas", code),
      P("4.2 Función de cada clase y lógica del código", h2),
      tabla([
          ["Paquete", "Clase", "Función"],
          ["modelo", "TipoProducto", "Enumeración con los dos tipos: PERECEDERO y NO_PERECEDERO."],
          ["modelo", "Producto", "Clase abstracta con los datos comunes (todos privados), getCostoTotal() y retirarStock(). Declara los métodos abstractos "
                                 "calcularValorInventario(), getTipo() y getDetalle(), y su toString() usa esos métodos."],
          ["modelo", "ProductoNoPerecedero", "Agrega la ubicación en bodega. Su valor de inventario es cantidad × precio."],
          ["modelo", "ProductoPerecedero", "Agrega la fecha de vencimiento. Calcula los días para vencer; si faltan 7 o menos aplica 50 % de descuento al valor y, si ya venció, el valor es 0."],
          ["negocio", "ValidacionException", "Excepción con el mensaje de error que se muestra al usuario cuando un dato no cumple las reglas."],
          ["negocio", "Inventario", "Guarda la lista de productos y aplica las reglas del negocio: registrarProducto() (RF1), retirarStock() (RF2), "
                                   "calcularValorTotal() (RF3) y productosPorVencer() (RF4)."],
          ["interfaz", "Main", "Menú de consola: registrar, listar, retirar stock, ver productos por vencer, valor total y salir. Muestra los errores de validación."],
          ["interfaz", "EjecutorPruebas", "Ejecuta los 8 casos de prueba de este informe y compara el resultado obtenido con el esperado."],
      ], [2.3 * cm, 3.8 * cm, 10.3 * cm]), Spacer(1, 6),
      P("<b>Lógica de registro (RF1).</b> Inventario revisa los datos en este orden: nombre, cantidad y precio obligatorios y con formato válido; fecha de vencimiento "
        "(perecederos) o ubicación (no perecederos); nombre no repetido; capacidad de bodega; y presupuesto disponible. Si algo falla, lanza una "
        "ValidacionException con un mensaje claro y no crea el producto. Si todo está correcto, genera el código (P001, P002, …) y crea el objeto de la subclase que corresponde."),
      P("<b>Lógica de valor total (RF3).</b> Inventario recorre la lista de Producto y llama a calcularValorInventario(fechaActual) en cada uno. "
        "Java ejecuta la versión de la subclase correspondiente (polimorfismo) y el resultado se suma."),
      P("4.3 Casos de prueba", h2),
      P("Las pruebas se ejecutaron con la clase EjecutorPruebas sobre un inventario de capacidad 200 unidades, presupuesto 500.00 USD y fecha actual 2026-11-30. "
        "Los casos se ejecutan en orden y comparten el mismo inventario. Las capturas son la salida real de la consola. "
        "<b>Resultado: 8 de 8 casos aprobados.</b>")]

casos = [
 ("CP1", "Validación de registro de producto (campos vacíos).", "RF1: Registrar nuevo producto en inventario.",
  "Verificar que el sistema no permita el registro si faltan datos obligatorios.",
  "Nombre: \"Tornillo\", Cantidad: (vacío), Precio: \"0.50\".",
  "El sistema debe mostrar un mensaje de error claro indicando que la cantidad es obligatoria."),
 ("CP2", "Registro de producto no perecedero.", "RF1: Registrar nuevo producto en inventario.",
  "Verificar que se registre un producto no perecedero con datos válidos y se le asigne un código.",
  "Nombre: \"Tornillo\", Cantidad: 100, Precio: 0.50, Ubicación: \"Estante A1\".",
  "El sistema debe registrar el producto y mostrar el código P001."),
 ("CP3", "Registro de producto perecedero.", "RF1: Registrar nuevo producto en inventario.",
  "Verificar que se registre un producto perecedero con fecha de vencimiento válida.",
  "Nombre: \"Leche\", Cantidad: 20, Precio: 1.20, Vencimiento: 2026-12-04.",
  "El sistema debe registrar el producto y mostrar el código P002."),
 ("CP4", "Rechazo de perecedero con fecha vencida.", "RF1: Registrar nuevo producto en inventario.",
  "Verificar que el sistema no acepte un perecedero cuya fecha de vencimiento ya pasó.",
  "Nombre: \"Yogurt\", Cantidad: 10, Precio: 0.80, Vencimiento: 2026-11-01.",
  "El sistema debe mostrar un error indicando que la fecha de vencimiento no puede ser anterior a la fecha actual."),
 ("CP5", "Restricción de capacidad de bodega.", "RF1: Registrar nuevo producto en inventario.",
  "Verificar que no se registren más unidades de las que caben en la bodega (ya hay 120 de 200).",
  "Nombre: \"Clavo\", Cantidad: 100, Precio: 0.10, Ubicación: \"Estante B2\".",
  "El sistema debe mostrar un error indicando que la capacidad se excede y que hay 80 unidades de espacio disponible."),
 ("CP6", "Retiro de stock mayor al disponible.", "RF2: Retirar stock de un producto.",
  "Verificar que el sistema no permita retirar más unidades de las que hay en stock.",
  "Código: \"P001\", Cantidad a retirar: 150 (stock actual: 100).",
  "El sistema debe mostrar un error de stock insuficiente indicando disponible 100 y solicitado 150."),
 ("CP7", "Valor total del inventario (polimorfismo).", "RF3: Calcular el valor total del inventario.",
  "Verificar que cada tipo de producto aporte su valor según su propia regla: el perecedero que vence en 4 días tiene 50 % de descuento.",
  "Inventario: Tornillo 100 × 0.50 (no perecedero) y Leche 20 × 1.20 (vence en 4 días).",
  "Valor total = 50.00 + 12.00 = 62.00 USD."),
 ("CP8", "Alerta de productos por vencer.", "RF4: Consultar productos por vencer.",
  "Verificar que se listen los perecederos que vencen en 7 días o menos.",
  "Fecha actual: 2026-11-30, umbral de alerta: 7 días.",
  "El sistema debe listar la Leche (P002) indicando que vence en 4 días."),
]
for cid, nombre, func, desc, entrada, esperado in casos:
    ob, est = obtenido[cid]
    estado = "aprobado" if est == "APROBADO" else "FALLIDO"
    fil = [["Elemento", "Detalle"], ["ID y Nombre", f"{cid}: {nombre}"], ["Funcionalidad", func], ["Descripción", desc],
           ["Datos de Entrada", entrada], ["Resultado Esperado", esperado],
           ["Resultado Obtenido", f"{ob} (caso {estado})"]]
    s += [KeepTogether([tabla(fil, [4 * cm, 12.4 * cm]), Spacer(1, 4),
                        P(f"Captura de pantalla del caso {cid}:", cell), Spacer(1, 2), imagen(f"docs/{cid}.png", 16.4),
                        Spacer(1, 12)])]

s += [P("4.4 Ejecución del menú de consola", h2),
      P("Captura de la interfaz Main con registro de productos, listado, productos por vencer, valor total y un retiro con stock insuficiente "
        "(en esa sesión P001 es la Leche, que tiene 20 unidades):"),
      imagen("docs/demo.png", 16.4), Spacer(1, 8),
      P("4.5 Conclusión", h2),
      P("El sistema cumple los cuatro requisitos funcionales y respeta las restricciones de presupuesto y espacio. El uso de una clase abstracta con dos "
        "subclases permitió aplicar encapsulamiento, herencia y polimorfismo de forma natural: el valor del inventario se calcula con una sola "
        "llamada, y cada tipo de producto aplica su propia regla. Los 8 casos de prueba fueron aprobados.")]

def pie(c, d):
    c.setFont("Times-Roman", 10); c.drawCentredString(letter[0] / 2, 1.2 * cm, str(d.page))

doc = SimpleDocTemplate("Informe_Inventario_POO_Java.pdf", pagesize=letter, leftMargin=2.5 * cm, rightMargin=2.5 * cm,
                        topMargin=2.2 * cm, bottomMargin=2.2 * cm, title="Sistema de Gestión de Inventario - POO en Java")
doc.build(s, onFirstPage=lambda c, d: None, onLaterPages=pie)
print("ok")
