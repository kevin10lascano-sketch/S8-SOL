## Principio SRP aplicado

El principio de responsabilidad unica se aplica separando las responsabilidades:

- `Producto` solo representa y valida productos.
- `Bebida` solo representa y valida datos especificos de bebidas.
- `Cliente` solo representa y valida clientes.
- `Restaurante` administra registros y colecciones.
- `main.py` se encarga de la interaccion por consola.

## Principio OCP aplicado

El sistema esta abierto a extension porque se puede agregar una clase hija de `Producto`, como `Bebida`, sin modificar la logica de registro o listado del servicio `Restaurante`. El servicio trabaja con objetos de tipo `Producto` y acepta automaticamente sus especializaciones.

## Principio LSP aplicado

`Bebida` puede sustituir a `Producto` porque conserva el comportamiento esperado: se almacena en la misma lista, se registra con el mismo metodo y devuelve una cadena mediante `mostrar_informacion()`. Esto permite tratar bebidas y productos generales de manera uniforme.

# Polimorfismo utilizado

El polimorfismo se evidencia en `listar_productos()`. El servicio recorre la lista de productos y llama a `mostrar_informacion()` en cada objeto. Si el objeto es una `Bebida`, se ejecuta automaticamente la version sobrescrita del metodo, sin usar condicionales de tipo.