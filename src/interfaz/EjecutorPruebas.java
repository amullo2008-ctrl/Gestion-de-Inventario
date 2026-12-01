package interfaz;

import java.time.LocalDate;
import java.util.List;
import java.util.Locale;

import modelo.Producto;
import modelo.ProductoPerecedero;
import modelo.TipoProducto;
import negocio.Inventario;
import negocio.ValidacionException;

/** Ejecuta los casos de prueba del informe y muestra el resultado de cada uno. */
public class EjecutorPruebas {
    private interface Accion { String ejecutar() throws ValidacionException; }

    private static int aprobados = 0;
    private static int total = 0;

    public static void main(String[] args) {
        Inventario inv = new Inventario(200, 500.0);
        inv.setFechaActual(LocalDate.of(2026, 11, 30));
        System.out.println("Inventario de prueba: capacidad 200 unidades, presupuesto 500.00 USD, fecha 2026-11-30");

        caso("CP1", "RF1", "Validacion de registro de producto (campos vacios)",
                "Nombre: \"Tornillo\", Cantidad: (vacio), Precio: \"0.50\"",
                "ERROR: La cantidad es obligatoria.",
                () -> inv.registrarProducto(TipoProducto.NO_PERECEDERO, "Tornillo", "", "0.50", "Estante A1").getCodigo());

        caso("CP2", "RF1", "Registro de producto no perecedero",
                "Nombre: \"Tornillo\", Cantidad: 100, Precio: 0.50, Ubicacion: \"Estante A1\"",
                "OK: Producto registrado con codigo P001.",
                () -> "OK: Producto registrado con codigo "
                        + inv.registrarProducto(TipoProducto.NO_PERECEDERO, "Tornillo", "100", "0.50", "Estante A1").getCodigo() + ".");

        caso("CP3", "RF1", "Registro de producto perecedero",
                "Nombre: \"Leche\", Cantidad: 20, Precio: 1.20, Vence: 2026-12-04",
                "OK: Producto registrado con codigo P002.",
                () -> "OK: Producto registrado con codigo "
                        + inv.registrarProducto(TipoProducto.PERECEDERO, "Leche", "20", "1.20", "2026-12-04").getCodigo() + ".");

        caso("CP4", "RF1", "Rechazo de perecedero con fecha vencida",
                "Nombre: \"Yogurt\", Cantidad: 10, Precio: 0.80, Vence: 2026-11-01",
                "ERROR: La fecha de vencimiento no puede ser anterior a la fecha actual.",
                () -> inv.registrarProducto(TipoProducto.PERECEDERO, "Yogurt", "10", "0.80", "2026-11-01").getCodigo());

        caso("CP5", "RF1", "Restriccion de capacidad de bodega",
                "Nombre: \"Clavo\", Cantidad: 100, Precio: 0.10, Ubicacion: \"Estante B2\" (ya hay 120 de 200 unidades)",
                "ERROR: Capacidad de bodega excedida: espacio disponible 80 unidades.",
                () -> inv.registrarProducto(TipoProducto.NO_PERECEDERO, "Clavo", "100", "0.10", "Estante B2").getCodigo());

        caso("CP6", "RF2", "Retiro de stock mayor al disponible",
                "Codigo: \"P001\", Cantidad a retirar: 150 (stock actual: 100)",
                "ERROR: Stock insuficiente: disponible 100, solicitado 150.",
                () -> inv.retirarStock("P001", "150").getNombre());

        caso("CP7", "RF3", "Valor total del inventario (polimorfismo)",
                "Inventario: Tornillo 100 x 0.50 (no perecedero) y Leche 20 x 1.20 (vence en 4 dias)",
                "OK: Valor total: 62.00 USD",
                () -> String.format(Locale.US, "OK: Valor total: %.2f USD", inv.calcularValorTotal()));

        caso("CP8", "RF4", "Alerta de productos por vencer",
                "Fecha actual: 2026-11-30; umbral de alerta: 7 dias",
                "OK: P002 Leche vence en 4 dias (2026-12-04)",
                () -> {
                    List<ProductoPerecedero> l = inv.productosPorVencer();
                    ProductoPerecedero p = l.get(0);
                    return "OK: " + p.getCodigo() + " " + p.getNombre() + " vence en "
                            + p.diasParaVencer(inv.getFechaActual()) + " dias (" + p.getFechaVencimiento() + ")";
                });

        System.out.println();
        System.out.println("RESUMEN: " + aprobados + " de " + total + " casos aprobados");
        System.out.println("Listado final:");
        for (Producto p : inv.listar()) System.out.println("  " + p);
    }

    private static void caso(String id, String rf, String titulo, String entrada,
                             String esperado, Accion accion) {
        String obtenido;
        try {
            obtenido = accion.ejecutar();
        } catch (ValidacionException e) {
            obtenido = "ERROR: " + e.getMessage();
        }
        boolean ok = obtenido.equals(esperado);
        total++;
        if (ok) aprobados++;
        System.out.println();
        System.out.println("=== " + id + " | " + rf + " | " + titulo + " ===");
        System.out.println("Entrada : " + entrada);
        System.out.println("Esperado: " + esperado);
        System.out.println("Obtenido: " + obtenido);
        System.out.println("Estado  : " + (ok ? "APROBADO" : "FALLIDO"));
    }
}
