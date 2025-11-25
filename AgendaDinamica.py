#Agenda de Contactos Dinámica

# Clase que representa un contacto con nombre, teléfono y correo
class Contacto:
    def __init__(self, nombre, telefono, correo):
        # Atributos básicos del contacto
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
    
    def __str__(self):
        # Devuelve una representación en texto del contacto
        return f"Nombre: {self.nombre} | Teléfono: {self.telefono} | Correo: {self.correo}"


# Clase que representa un nodo en la lista enlazada
class Nodo:
    def __init__(self, contacto):
        # Cada nodo contiene un objeto Contacto
        self.contacto = contacto
        # Puntero al siguiente nodo (inicia en None)
        self.siguiente = None


# Clase que gestiona la lista enlazada de contactos
class ListaEnlazadaAgenda:
    def __init__(self):
        # La cabeza es el primer nodo de la lista (al inicio vacía)
        self.cabeza = None
    
    # Agrega un nuevo contacto al final de la lista
    def agregar_contacto(self, nombre, telefono, correo):
        # Crear un nuevo contacto y un nodo para ese contacto
        nuevo_contacto = Contacto(nombre, telefono, correo)
        nuevo_nodo = Nodo(nuevo_contacto)
        
        # Si la lista está vacía, el nuevo nodo se convierte en la cabeza
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            print(f" Contacto '{nombre}' agregado exitosamente")
            return
        
        # Si no está vacía, recorrer hasta el último nodo
        actual = self.cabeza
        while actual.siguiente:
            actual = actual.siguiente
        
        # Enlazar el nuevo nodo al final
        actual.siguiente = nuevo_nodo
        print(f" Contacto '{nombre}' agregado exitosamente")
    
    # Elimina un contacto por nombre
    def eliminar_contacto(self, nombre):
        # Si la lista está vacía, no se puede eliminar nada
        if not self.cabeza:
            print(" La agenda está vacía")
            return
        
        # Caso 1: el contacto a eliminar es el primero (cabeza)
        if self.cabeza.contacto.nombre == nombre:
            self.cabeza = self.cabeza.siguiente  # Se mueve la cabeza al siguiente nodo
            print(f" Contacto '{nombre}' eliminado exitosamente")
            return
        
        # Caso 2: buscar el contacto recorriendo la lista
        actual = self.cabeza
        while actual.siguiente:
            # Si el siguiente nodo es el que debe eliminarse
            if actual.siguiente.contacto.nombre == nombre:
                # Saltamos ese nodo eliminándolo de la cadena
                actual.siguiente = actual.siguiente.siguiente
                print(f" Contacto '{nombre}' eliminado exitosamente")
                return
            actual = actual.siguiente
        
        # Si se recorrió toda la lista y no se encontró el contacto
        print(f" Contacto '{nombre}' no encontrado")

    # Muestra todos los contactos de la agenda
    def mostrar_contactos(self):
        # Si no hay contactos, mostrar mensaje
        if not self.cabeza:
            print("\n=== AGENDA VACÍA ===")
            return
        
        print("\n=== AGENDA DE CONTACTOS ===")
        actual = self.cabeza
        contador = 1
        
        # Recorrer la lista desde la cabeza hasta el final
        while actual:
            print(f"{contador}. {actual.contacto}")  # Muestra cada contacto
            actual = actual.siguiente
            contador += 1
        
        print("===========================\n")


# Muestra el menú de opciones
def mostrar_menu():
    print("\n=== MENÚ DE AGENDA DE CONTACTOS ===")
    print("1. Agregar contacto")
    print("2. Eliminar contacto")
    print("3. Mostrar todos los contactos")
    print("4. Salir")
    print("===================================")


# Programa principal con menú interactivo
if __name__ == "__main__":
    # Crear una instancia de ListaEnlazadaAgenda
    agenda = ListaEnlazadaAgenda()
    
    print("=== SISTEMA DE AGENDA DE CONTACTOS ===\n")
    
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción: ").strip()
        
        # Opción 1: Agregar un nuevo contacto
        if opcion == "1":
            print("\n--- AGREGAR CONTACTO ---")
            nombre = input("Nombre: ").strip()
            telefono = input("Teléfono: ").strip()
            correo = input("Correo electrónico: ").strip()
            
            # Validar que todos los campos tengan datos
            if nombre and telefono and correo:
                agenda.agregar_contacto(nombre, telefono, correo)
            else:
                print(" Error: Todos los campos son obligatorios")
        
        # Opción 2: Eliminar un contacto existente
        elif opcion == "2":
            print("\n--- ELIMINAR CONTACTO ---")
            nombre = input("Nombre del contacto a eliminar: ").strip()
            if nombre:
                agenda.eliminar_contacto(nombre)
            else:
                print(" Error: Debe ingresar un nombre")
        
        # Opción 3: Mostrar todos los contactos
        elif opcion == "3":
            agenda.mostrar_contactos()
        
        # Opción 4: Salir del programa
        elif opcion == "4":
            print("\n¡Gracias por usar la agenda de contactos!")
            break
        
        # Si la opción no es válida
        else:
            print("\n Opción inválida. Por favor, seleccione una opción del 1 al 4")
