package modelo;

import java.time.LocalDate;
import java.util.Locale;

/**
 * Clase abstracta que representa un producto del inventario.
 * Encapsula los datos comunes (atributos privados con acceso controlado)
 * y obliga a las subclases a definir su valor de inventario (polimorfismo).
 */
public abstract class Producto {
    private final String codigo;
    private final String nombre;
    private int cantidad;
    private final double precio; // precio unitario de compra (USD)

    protected Producto(String codigo, String nombre, int cantidad, double precio) {
        this.codigo = codigo;
        this.nombre = nombre;
        this.cantidad = cantidad;
        this.precio = precio;
    }

    public String getCodigo() { return codigo; }
    public String getNombre() { return nombre; }
    public int getCantidad() { return cantidad; }
    public double getPrecio() { return precio; }

    /** Costo de compra del stock actual. */
    public double getCostoTotal() { return cantidad * precio; }

    /** Descuenta unidades del stock. Las validaciones de negocio las hace Inventario. */
    public void retirarStock(int unidades) {
        if (unidades <= 0 || unidades > cantidad) {
            throw new IllegalArgumentException("Cantidad a retirar invalida");
        }
        cantidad -= unidades;
    }

    /** Valor del stock a la fecha indicada. Cada tipo de producto lo calcula a su manera. */
    public abstract double calcularValorInventario(LocalDate hoy);

    public abstract TipoProducto getTipo();

    /** Dato propio del tipo (fecha de vencimiento o ubicacion en bodega). */
    public abstract String getDetalle();

    @Override
    public String toString() {
        return String.format(Locale.US, "%s | %-16s | %-13s | cant: %4d | precio: %7.2f | %s",
                codigo, nombre, getTipo(), cantidad, precio, getDetalle());
    }
}
