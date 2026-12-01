package negocio;

/** Error de validacion de las reglas del negocio; el mensaje se muestra al usuario. */
public class ValidacionException extends Exception {
    public ValidacionException(String mensaje) {
        super(mensaje);
    }
}
