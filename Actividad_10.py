# =============================================================
#         SISTEMA DE GESTIÓN DE TAREAS (Terminal)
#  Patrones de diseño implementados:
#     - Creacional: FACTORY METHOD
#     - Estructural: DECORATOR
#     - Comportamiento: OBSERVER
# =============================================================

#  PATRÓN CREACIONAL: FACTORY METHOD

class Tarea:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.completada = False

    def mostrar(self):
        raise NotImplementedError

    def completar(self):
        self.completada = True


class TareaSimple(Tarea):
    def mostrar(self):
        estado = "(✔)" if self.completada else "( )"
        return f"{estado} [Simple] {self.titulo} - {self.descripcion}"


class TareaImportante(Tarea):
    def mostrar(self):
        estado = "(✔)" if self.completada else "( )"
        return f"{estado} [Importante] {self.titulo} - {self.descripcion}"


class TareaFactory:
    """Factory Method: crea tareas según el tipo."""
    @staticmethod
    def crear_tarea(tipo, titulo, descripcion):
        if tipo == "simple":
            return TareaSimple(titulo, descripcion)
        elif tipo == "importante":
            return TareaImportante(titulo, descripcion)
        else:
            raise ValueError("Tipo de tarea desconocido")

#  PATRÓN DE COMPORTAMIENTO: OBSERVER

class Observador:
    def actualizar(self, mensaje):
        raise NotImplementedError


class NotificadorEmail(Observador):
    def actualizar(self, mensaje):
        print(f"[EMAIL] {mensaje}")


class NotificadorSMS(Observador):
    def actualizar(self, mensaje):
        print(f"[SMS] {mensaje}")


class GestorTareas:
    """Sujeto del patrón Observer"""

    def __init__(self):
        self.observadores = []
        self.tareas = []

    def agregar_observador(self, obs):
        self.observadores.append(obs)

    def notificar(self, mensaje):
        for obs in self.observadores:
            obs.actualizar(mensaje)

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)
        # Accedemos al título real aunque sea un decorador
        if isinstance(tarea, TareaDecorator):
            titulo_real = tarea.tarea.titulo
        else:
            titulo_real = tarea.titulo
        self.notificar(f"Nueva tarea agregada: {titulo_real}")

    def completar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].completar()
            print("Tarea completada correctamente.")
        else:
            print("Índice no válido.")

    def listar_tareas(self):
        print("\n--- LISTA DE TAREAS ---")
        if not self.tareas:
            print("No hay tareas registradas.")
        for i in range(len(self.tareas)):
            print(f"{i}. {self.tareas[i].mostrar()}")

#  PATRÓN ESTRUCTURAL: DECORATOR

class TareaDecorator(Tarea):
    def __init__(self, tarea):
        self.tarea = tarea

    def mostrar(self):
        return self.tarea.mostrar()

    def completar(self):
        self.tarea.completar()


class TareaConPrioridad(TareaDecorator):
    """Decorador que añade prioridad visual."""
    def mostrar(self):
        return self.tarea.mostrar() + "  ***PRIORIDAD***"


#  MENÚ 
def menu():
    gestor = GestorTareas()

    # Registramos observadores (Observer)
    gestor.agregar_observador(NotificadorEmail())
    gestor.agregar_observador(NotificadorSMS())

    while True:
        print("\n=========== MENÚ ===========")
        print("1. Agregar tarea")
        print("2. Completar tarea")
        print("3. Listar tareas")
        print("4. Salir")
        print("============================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Título de la tarea: ")
            descripcion = input("Descripción: ")

            print("¿Tipo de tarea?")
            print("1. Simple")
            print("2. Importante")
            tipo = input("Seleccione: ")

            if tipo == "1":
                tarea = TareaFactory.crear_tarea("simple", titulo, descripcion)
            elif tipo == "2":
                tarea = TareaFactory.crear_tarea("importante", titulo, descripcion)
            else:
                print("Tipo no válido.")
                continue

            # ¿Agregar prioridad?
            prioridad = input("¿Agregar prioridad? (s/n): ").lower()
            if prioridad == "s":
                tarea = TareaConPrioridad(tarea)  # Decorator

            gestor.agregar_tarea(tarea)

        elif opcion == "2":
            gestor.listar_tareas()
            try:
                idx = int(input("Número de tarea a completar: "))
                gestor.completar_tarea(idx)
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "3":
            gestor.listar_tareas()

        elif opcion == "4":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente otra vez.")

#  EJECUCIÓN
if __name__ == "__main__":
    menu()
