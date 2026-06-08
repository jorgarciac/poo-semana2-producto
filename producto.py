class Producto:
    def __init__(self, nombre, precio, stock, categoria):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria = categoria

    def mostrar_informacion(self):
        print("Información del producto")
        print(f"Nombre: {self.nombre}")
        print(f"Categoría: {self.categoria}")
        print(f"Precio: ${self.precio}")
        print(f"Stock disponible: {self.stock}")
        print("-" * 30)

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Venta realizada: {cantidad} unidad(es) de {self.nombre}.")
            print(f"Stock restante: {self.stock}")
        else:
            print(f"No hay suficiente stock de {self.nombre}.")

    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * (porcentaje / 100)
        self.precio -= descuento
        print(f"Se aplicó un descuento del {porcentaje}% a {self.nombre}.")
        print(f"Nuevo precio: ${self.precio:.2f}")


producto1 = Producto("Laptop Lenovo", 750.00, 10, "Tecnología")
producto2 = Producto("Mouse inalámbrico", 18.50, 25, "Accesorios")

producto1.mostrar_informacion()
producto1.vender(2)
producto1.aplicar_descuento(10)
producto1.mostrar_informacion()

producto2.mostrar_informacion()
producto2.vender(5)
producto2.aplicar_descuento(5)
producto2.mostrar_informacion()