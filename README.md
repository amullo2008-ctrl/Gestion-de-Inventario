# Sistema de Gestión de Inventario (POO en Java)

Aplicación de consola para una pequeña empresa. Usa encapsulamiento, herencia y polimorfismo
(`Producto` abstracto con `ProductoPerecedero` y `ProductoNoPerecedero`).

## Estructura
- `src/modelo`: Producto, ProductoPerecedero, ProductoNoPerecedero, TipoProducto
- `src/negocio`: Inventario, ValidacionException
- `src/interfaz`: Main (menú), EjecutorPruebas (8 casos de prueba)
- `docs/`: diagrama UML (`uml.dot`, `uml.png`) y capturas de las pruebas

## Compilar y ejecutar (JDK 17 o superior)
```
javac -d out $(find src -name "*.java")
java -cp out interfaz.Main
java -cp out interfaz.EjecutorPruebas
```
En Windows (PowerShell): `javac -d out (Get-ChildItem -Recurse src -Filter *.java).FullName`
