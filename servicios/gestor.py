# ALUMNA: ANAHI GONZALEZ
# MATERIA: POO
# TAREA: Semana 13 - Creación de una Aplicación GUI Básica

from modelos.dato import Dato


class GestorDatos:
    """
    Capa de lógica de negocio (Servicio).
    Maneja el almacenamiento y manipulación de la lista de tareas,
    independientemente de la interfaz gráfica.
    """

    def __init__(self) -> None:
        # Colección para almacenar las tareas (objetos Dato)
        self.datos: list[Dato] = []

    def agregar_dato(self, dato: Dato) -> bool:
        """
        Agrega una tarea solo si no existe una igual.
        Retorna True si fue agregada, False si era duplicada.
        """
        if dato in self.datos:
            return False
        self.datos.append(dato)
        return True

    def obtener_todos(self) -> list[Dato]:
        """Retorna todas las tareas almacenadas."""
        return self.datos

    def eliminar_dato_por_indice(self, indice: int) -> None:
        """Elimina una tarea específica según su posición en la lista."""
        if 0 <= indice < len(self.datos):
            self.datos.pop(indice)

    def marcar_completada_por_indice(self, indice: int) -> bool:
        """
        Marca una tarea como completada según su posición.
        Retorna True si el cambio fue exitoso, False si el índice no es válido
        o la tarea ya estaba completada.
        La lógica de estado pertenece al servicio, no a la GUI.
        """
        if 0 <= indice < len(self.datos):
            tarea: Dato = self.datos[indice]
            if not tarea.completada:
                tarea.marcar_completada()
                return True
        return False

    def eliminar_todos(self) -> None:
        """Vacía completamente la lista de tareas."""
        self.datos.clear()

    def __len__(self) -> int:
        """
        Permite usar len(gestor) directamente.
        Buen uso de métodos dunder para integrar el objeto
        con el comportamiento nativo de Python.
        """
        return len(self.datos)