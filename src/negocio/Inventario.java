package negocio;

import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;

import modelo.Producto;
import modelo.ProductoNoPerecedero;
import modelo.ProductoPerecedero;
import modelo.TipoProducto;

/**
 * Logica de negocio del inventario de una pequena empresa.
 * Restricciones: capacidad maxima de bodega (unidades) y presupuesto maximo de compras (USD).
 */
public class Inventario {
    private final List<Producto> productos = new ArrayList<>();
    private final int capacidadMaxima;
    private final double presupuestoMaximo;
    private LocalDate fechaActual = LocalDate.now();
    private int contador = 0;

    public Inventario(int capacidadMaxima, double presupuestoMaximo) {
        this.capacidadMaxima = capacidadMaxima;
        this.presupuestoMaximo = presupuestoMaximo;
    }

    public void setFechaActual(LocalDate fechaActual) { this.fechaActual = fechaActual; }
    public LocalDate getFechaActual() { return fechaActual; }
    public int getCapacidadMaxima() { return capacidadMaxima; }
    public double getPresupuestoMaximo() { return presupuestoMaximo; }

    public List<Producto> listar() { return Collections.unmodifiableList(productos); }

    public int getUnidadesTotales() {
        int total = 0;
        for (Producto p : productos) total += p.getCantidad();
        return total;
    }

    public double getInversionTotal() {
        double total = 0;
        for (Producto p : productos) total += p.getCostoTotal();
        return total;
    }

    /** RF1: registra un producto validando datos obligatorios, formato y restricciones. */
    public Producto registrarProducto(TipoProducto tipo, String nombre, String cantidadTxt,
                                      String precioTxt, String extra) throws ValidacionException {
        if (vacio(nombre)) throw new ValidacionException("El nombre es obligatorio.");
        if (vacio(cantidadTxt)) throw new ValidacionException("La cantidad es obligatoria.");
        int cantidad = parsearEntero(cantidadTxt, "La cantidad debe ser un numero entero mayor que cero.");
        if (vacio(precioTxt)) throw new ValidacionException("El precio es obligatorio.");
        double precio = parsearDecimal(precioTxt, "El precio debe ser un numero mayor que cero.");

        LocalDate vencimiento = null;
        if (tipo == TipoProducto.PERECEDERO) {
            if (vacio(extra)) throw new ValidacionException("La fecha de vencimiento es obligatoria.");
            try {
                vencimiento = LocalDate.parse(extra.trim());
            } catch (DateTimeParseException e) {
                throw new ValidacionException("Formato de fecha invalido. Use AAAA-MM-DD.");
            }
            if (vencimiento.isBefore(fechaActual)) {
                throw new ValidacionException("La fecha de vencimiento no puede ser anterior a la fecha actual.");
            }
        } else if (vacio(extra)) {
            throw new ValidacionException("La ubicacion en bodega es obligatoria.");
        }

        for (Producto p : productos) {
            if (p.getNombre().equalsIgnoreCase(nombre.trim())) {
                throw new ValidacionException("Ya existe un producto con el nombre '" + nombre.trim() + "'.");
            }
        }
        int libre = capacidadMaxima - getUnidadesTotales();
        if (cantidad > libre) {
            throw new ValidacionException("Capacidad de bodega excedida: espacio disponible " + libre + " unidades.");
        }
        double presupuestoLibre = presupuestoMaximo - getInversionTotal();
        if (cantidad * precio > presupuestoLibre + 1e-9) {
            throw new ValidacionException(String.format(Locale.US,
                    "Presupuesto excedido: disponible %.2f USD.", presupuestoLibre));
        }

        String codigo = String.format("P%03d", ++contador);
        Producto nuevo = (tipo == TipoProducto.PERECEDERO)
                ? new ProductoPerecedero(codigo, nombre.trim(), cantidad, precio, vencimiento)
                : new ProductoNoPerecedero(codigo, nombre.trim(), cantidad, precio, extra.trim());
        productos.add(nuevo);
        return nuevo;
    }

    public Producto buscarPorCodigo(String codigo) {
        for (Producto p : productos) {
            if (p.getCodigo().equalsIgnoreCase(codigo.trim())) return p;
        }
        return null;
    }

    /** RF2: retira unidades de un producto (venta o salida). */
    public Producto retirarStock(String codigo, String cantidadTxt) throws ValidacionException {
        if (vacio(codigo)) throw new ValidacionException("El codigo es obligatorio.");
        if (vacio(cantidadTxt)) throw new ValidacionException("La cantidad es obligatoria.");
        int cantidad = parsearEntero(cantidadTxt, "La cantidad debe ser un numero entero mayor que cero.");
        Producto p = buscarPorCodigo(codigo);
        if (p == null) throw new ValidacionException("Producto no encontrado: " + codigo.trim() + ".");
        if (cantidad > p.getCantidad()) {
            throw new ValidacionException("Stock insuficiente: disponible " + p.getCantidad()
                    + ", solicitado " + cantidad + ".");
        }
        p.retirarStock(cantidad);
        return p;
    }

    /** RF3: valor total del inventario; cada producto calcula su valor (polimorfismo). */
    public double calcularValorTotal() {
        double total = 0;
        for (Producto p : productos) total += p.calcularValorInventario(fechaActual);
        return total;
    }

    /** RF4: perecederos vencidos o que vencen en 7 dias o menos. */
    public List<ProductoPerecedero> productosPorVencer() {
        List<ProductoPerecedero> lista = new ArrayList<>();
        for (Producto p : productos) {
            if (p instanceof ProductoPerecedero) {
                ProductoPerecedero pp = (ProductoPerecedero) p;
                if (pp.estaPorVencer(fechaActual)) lista.add(pp);
            }
        }
        return lista;
    }

    private boolean vacio(String s) { return s == null || s.trim().isEmpty(); }

    private int parsearEntero(String txt, String mensaje) throws ValidacionException {
        try {
            int n = Integer.parseInt(txt.trim());
            if (n <= 0) throw new ValidacionException(mensaje);
            return n;
        } catch (NumberFormatException e) {
            throw new ValidacionException(mensaje);
        }
    }

    private double parsearDecimal(String txt, String mensaje) throws ValidacionException {
        try {
            double n = Double.parseDouble(txt.trim().replace(',', '.'));
            if (n <= 0 || Double.isNaN(n) || Double.isInfinite(n)) throw new ValidacionException(mensaje);
            return n;
        } catch (NumberFormatException e) {
            throw new ValidacionException(mensaje);
        }
    }
}
