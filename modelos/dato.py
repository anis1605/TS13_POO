# ALUMNA: ANAHI GONZALEZ
# MATERIA: POO
# TAREA: Semana 13 - Creación de una Aplicación GUI Básica


class Dato:
    """
    Modelo que representa una tarea pendiente.
    Encapsula el texto de la tarea y su estado (pendiente/completada).
    """

    def __init__(self, informacion: str) -> None:
        # Texto descriptivo de la tarea
        self.informacion: str = informacion
        # Estado de la tarea: False = pendiente, True = completada
        self.completada: bool = False

    def obtener_informacion(self) -> str:
        """Retorna el texto de la tarea."""
        return self.informacion

    def marcar_completada(self) -> None:
        """Cambia el estado de la tarea a completada."""
        self.completada = True

    def __str__(self) -> str:
        """
        Representación visual en la lista:
        muestra un prefijo según el estado de la tarea.
        """
        prefijo: str = "✔" if self.completada else "○"
        return f"{prefijo}  {self.informacion}"

    def __eq__(self, otro: object) -> bool:
        """
        Compara dos tareas por su texto (sin distinguir mayúsculas).
        Usado por GestorDatos para detectar duplicados.
        """
        if not isinstance(otro, Dato):
            return False
        return self.informacion.lower() == otro.informacion.lower()