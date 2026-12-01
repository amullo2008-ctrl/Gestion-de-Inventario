package modelo;

import java.time.LocalDate;

/** Producto que no caduca (herramientas, tornilleria, etc.). */
public class ProductoNoPerecedero extends Producto {
    private final String ubicacionBodega;

    public ProductoNoPerecedero(String codigo, String nombre, int cantidad, double precio,
                                String ubicacionBodega) {
        super(codigo, nombre, cantidad, precio);
        this.ubicacionBodega = ubicacionBodega;
    }

    public String getUbicacionBodega() { return ubicacionBodega; }

    @Override
    public double calcularValorInventario(LocalDate hoy) {
        return getCantidad() * getPrecio();
    }

    @Override
    public TipoProducto getTipo() { return TipoProducto.NO_PERECEDERO; }

    @Override
    public String getDetalle() { return "ubicacion: " + ubicacionBodega; }
}
