package modelo;

import java.time.LocalDate;
import java.time.temporal.ChronoUnit;

/**
 * Producto con fecha de vencimiento. Si vence en 7 dias o menos su valor se
 * reduce 50 % (se debe rematar); si ya vencio, su valor es 0.
 */
public class ProductoPerecedero extends Producto {
    public static final int DIAS_ALERTA = 7;
    public static final double FACTOR_DESCUENTO = 0.5;

    private final LocalDate fechaVencimiento;

    public ProductoPerecedero(String codigo, String nombre, int cantidad, double precio,
                              LocalDate fechaVencimiento) {
        super(codigo, nombre, cantidad, precio);
        this.fechaVencimiento = fechaVencimiento;
    }

    public LocalDate getFechaVencimiento() { return fechaVencimiento; }

    public long diasParaVencer(LocalDate hoy) {
        return ChronoUnit.DAYS.between(hoy, fechaVencimiento);
    }

    public boolean estaVencido(LocalDate hoy) { return diasParaVencer(hoy) < 0; }

    public boolean estaPorVencer(LocalDate hoy) { return diasParaVencer(hoy) <= DIAS_ALERTA; }

    @Override
    public double calcularValorInventario(LocalDate hoy) {
        if (estaVencido(hoy)) {
            return 0.0;
        }
        double valor = getCantidad() * getPrecio();
        return estaPorVencer(hoy) ? valor * FACTOR_DESCUENTO : valor;
    }

    @Override
    public TipoProducto getTipo() { return TipoProducto.PERECEDERO; }

    @Override
    public String getDetalle() { return "vence: " + fechaVencimiento; }
}
