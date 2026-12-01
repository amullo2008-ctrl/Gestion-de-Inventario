package interfaz;

import java.util.List;
import java.util.Locale;
import java.util.Scanner;

import modelo.Producto;
import modelo.ProductoPerecedero;
import modelo.TipoProducto;
import negocio.Inventario;
import negocio.ValidacionException;

/** Interfaz de consola del sistema de inventario. */
public class Main {
    public static void main(String[] args) {
        Inventario inv = new Inventario(500, 1000.0);
        Scanner sc = new Scanner(System.in);
        boolean salir = false;
        while (!salir) {
            System.out.println();
            System.out.println("===== INVENTARIO (fecha: " + inv.getFechaActual() + ") =====");
            System.out.println("1. Registrar producto");
            System.out.println("2. Listar productos");
            System.out.println("3. Retirar stock");
            System.out.println("4. Productos por vencer");
            System.out.println("5. Valor total del inventario");
            System.out.println("0. Salir");
            System.out.print("Opcion: ");
            if (!sc.hasNextLine()) break;
            String op = sc.nextLine().trim();
            try {
                switch (op) {
                    case "1": registrar(inv, sc); break;
                    case "2": listar(inv); break;
                    case "3": retirar(inv, sc); break;
                    case "4": porVencer(inv); break;
                    case "5":
                        System.out.println(String.format(Locale.US, "Valor total: %.2f USD", inv.calcularValorTotal()));
                        break;
                    case "0": salir = true; break;
                    default: System.out.println("Opcion invalida.");
                }
            } catch (ValidacionException e) {
                System.out.println("ERROR: " + e.getMessage());
            }
        }
        System.out.println("Hasta luego.");
    }

    private static String leer(Scanner sc, String etiqueta) {
        System.out.print(etiqueta + ": ");
        return sc.hasNextLine() ? sc.nextLine() : "";
    }

    private static void registrar(Inventario inv, Scanner sc) throws ValidacionException {
        String t = leer(sc, "Tipo (1=Perecedero, 2=No perecedero)").trim();
        TipoProducto tipo = t.equals("1") ? TipoProducto.PERECEDERO : TipoProducto.NO_PERECEDERO;
        String nombre = leer(sc, "Nombre");
        String cantidad = leer(sc, "Cantidad");
        String precio = leer(sc, "Precio unitario");
        String extra = leer(sc, tipo == TipoProducto.PERECEDERO
                ? "Fecha de vencimiento (AAAA-MM-DD)" : "Ubicacion en bodega");
        Producto p = inv.registrarProducto(tipo, nombre, cantidad, precio, extra);
        System.out.println("Producto registrado con codigo " + p.getCodigo() + ".");
    }

    private static void listar(Inventario inv) {
        if (inv.listar().isEmpty()) {
            System.out.println("No hay productos registrados.");
            return;
        }
        for (Producto p : inv.listar()) System.out.println(p);
        System.out.println(String.format(Locale.US, "Unidades: %d/%d | Inversion: %.2f/%.2f USD",
                inv.getUnidadesTotales(), inv.getCapacidadMaxima(),
                inv.getInversionTotal(), inv.getPresupuestoMaximo()));
    }

    private static void retirar(Inventario inv, Scanner sc) throws ValidacionException {
        String codigo = leer(sc, "Codigo del producto");
        String cantidad = leer(sc, "Cantidad a retirar");
        Producto p = inv.retirarStock(codigo, cantidad);
        System.out.println("Stock actualizado: " + p.getNombre() + " ahora tiene " + p.getCantidad() + " unidades.");
    }

    private static void porVencer(Inventario inv) {
        List<ProductoPerecedero> lista = inv.productosPorVencer();
        if (lista.isEmpty()) {
            System.out.println("No hay productos por vencer.");
            return;
        }
        for (ProductoPerecedero p : lista) {
            System.out.println(p.getCodigo() + " " + p.getNombre() + " vence en "
                    + p.diasParaVencer(inv.getFechaActual()) + " dias (" + p.getFechaVencimiento() + ")");
        }
    }
}
