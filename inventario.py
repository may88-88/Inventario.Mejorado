# =========================
# Clase Producto
# =========================
class Producto:
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    # Métodos get
    def get_id(self):
        return self.id

    def get_nombre(self):
        return self.nombre

    def get_cantidad(self):
        return self.cantidad

    def get_precio(self):
        return self.precio

    # Métodos set
    def set_cantidad(self, cantidad):
        self.cantidad = cantidad

    def set_precio(self, precio):
        self.precio = precio


# =========================
# Clase Inventario
# =========================
class Inventario:
    def __init__(self):
        # Diccionario para almacenar productos
        self.productos = {}

    def agregar_producto(self, producto):
        self.productos[producto.get_id()] = producto
        print("Producto agregado")

    def eliminar_producto(self, id):
        if id in self.productos:
            del self.productos[id]
            print("Producto eliminado")
        else:
            print("Producto no existe")

    def actualizar_producto(self, id):
        if id in self.productos:
            nueva_cantidad = int(input("Nueva cantidad: "))
            nuevo_precio = float(input("Nuevo precio: "))
            self.productos[id].set_cantidad(nueva_cantidad)
            self.productos[id].set_precio(nuevo_precio)
            print("Producto actualizado")
        else:
            print("Producto no existe")

    def buscar_producto(self, nombre):
        encontrado = False
        for p in self.productos.values():
            if nombre.lower() in p.get_nombre().lower():
                print(p.get_id(), p.get_nombre(), p.get_cantidad(), p.get_precio())
                encontrado = True
        if not encontrado:
            print("Producto no encontrado")

    def mostrar_productos(self):
        if not self.productos:
            print("Inventario vacío")
        else:
            for p in self.productos.values():
                print(p.get_id(), p.get_nombre(), p.get_cantidad(), p.get_precio())

    # Guardar en archivo
    def guardar(self):
        with open("inventario.txt", "w") as archivo:
            for p in self.productos.values():
                archivo.write(
                    f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n"
                )

    # Cargar desde archivo (SEGURO, sin errores)
    def cargar(self):
        try:
            with open("inventario.txt", "r") as archivo:
                for linea in archivo:
                    linea = linea.strip()
                    if linea == "":
                        continue  # saltar líneas vacías
                    partes = linea.split(",")
                    if len(partes) != 4:
                        continue  # saltar líneas mal formadas
                    id, nombre, cantidad, precio = partes
                    self.productos[id] = Producto(
                        id, nombre, int(cantidad), float(precio)
                    )
        except FileNotFoundError:
            pass


# =========================
# Menú principal
# =========================
inventario = Inventario()
inventario.cargar()

while True:
    print("\n--- MENÚ INVENTARIO ---")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Mostrar inventario")
    print("6. Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        id = input("ID: ")
        nombre = input("Nombre: ")
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        inventario.agregar_producto(Producto(id, nombre, cantidad, precio))

    elif opcion == "2":
        id = input("ID del producto: ")
        inventario.eliminar_producto(id)

    elif opcion == "3":
        id = input("ID del producto: ")
        inventario.actualizar_producto(id)

    elif opcion == "4":
        nombre = input("Nombre a buscar: ")
        inventario.buscar_producto(nombre)

    elif opcion == "5":
        inventario.mostrar_productos()

    elif opcion == "6":
        inventario.guardar()
        print("Inventario guardado. Saliendo...")
        break

    else:
        print("Opción incorrecta")