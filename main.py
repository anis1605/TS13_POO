# ALUMNA: ANAHI GONZALEZ
# MATERIA: POO
# TAREA: Semana 13 - Creación de una Aplicación GUI Básica

import tkinter as tk
from tkinter import messagebox
from modelos.dato import Dato
from servicios.gestor import GestorDatos


class AplicacionGUI:
    """
    Vista principal de la aplicación (capa GUI).
    Gestiona una lista de tareas pendientes del día a día.
    Conecta los eventos del usuario con la lógica del GestorDatos.
    No contiene lógica de negocio: solo delega al servicio
    y refleja el estado resultante en la interfaz.
    """

    # Tareas de ejemplo que se cargan al iniciar la app
    # para que el usuario vea de inmediato cómo funciona
    TAREAS_EJEMPLO: list[str] = [
        "Estudiar POO - Semana 13",
        "Entregar tarea en GitHub",
        "Revisar apuntes de tkinter",
        "Practicar con widgets de tkinter",
    ]

    def __init__(self, root: tk.Tk) -> None:
        self.root: tk.Tk = root

        # Configuración de la ventana principal
        self.root.title("Lista de Tareas Pendientes")
        self.root.geometry("460x460")
        self.root.resizable(False, False)

        # Instancia del servicio que maneja las tareas
        self.gestor: GestorDatos = GestorDatos()

        # ── Sección de entrada ──────────────────────────────────────────
        # 1. Etiqueta descriptiva
        self.etiqueta: tk.Label = tk.Label(
            self.root, text="Nueva tarea:"
        )
        self.etiqueta.pack(pady=(18, 4))

        # 2. Campo de texto para ingresar la tarea
        self.campo_texto: tk.Entry = tk.Entry(self.root, width=44)
        self.campo_texto.pack(pady=4)

        # Agregar con la tecla Enter mejora la experiencia de uso
        self.campo_texto.bind("<Return>", lambda event: self.agregar_informacion())

        # ── Botones de acción ───────────────────────────────────────────
        frame_botones: tk.Frame = tk.Frame(self.root)
        frame_botones.pack(pady=8)

        # 3. Botón Agregar
        self.btn_agregar: tk.Button = tk.Button(
            frame_botones,
            text="Agregar",
            width=12,
            command=self.agregar_informacion,
        )
        self.btn_agregar.grid(row=0, column=0, padx=4)

        # 4. Botón Completar (marca la tarea seleccionada como hecha)
        self.btn_completar: tk.Button = tk.Button(
            frame_botones,
            text="✔ Completar",
            width=12,
            command=self.completar_tarea,
        )
        self.btn_completar.grid(row=0, column=1, padx=4)

        # 5. Botón Limpiar (elimina ítem seleccionado o borra el campo)
        self.btn_limpiar: tk.Button = tk.Button(
            frame_botones,
            text="Eliminar",
            width=12,
            command=self.limpiar_informacion,
        )
        self.btn_limpiar.grid(row=0, column=2, padx=4)

        # 6. Botón Eliminar Todo con confirmación
        self.btn_eliminar_todo: tk.Button = tk.Button(
            frame_botones,
            text="Eliminar todo",
            width=12,
            command=self.eliminar_todo,
        )
        self.btn_eliminar_todo.grid(row=1, column=0, columnspan=3, pady=(6, 0))

        # ── Lista de tareas ─────────────────────────────────────────────
        # 7. Listbox donde se visualizan las tareas
        self.lista_datos: tk.Listbox = tk.Listbox(
            self.root, width=54, height=10, font=("Courier", 11)
        )
        self.lista_datos.pack(pady=10)

        # ── Contador de tareas ──────────────────────────────────────────
        # 8. Etiqueta dinámica que siempre refleja el estado real del modelo
        self.etiqueta_contador: tk.Label = tk.Label(
            self.root, text="Total: 0 tareas"
        )
        self.etiqueta_contador.pack(pady=(0, 10))

        # Carga las tareas de ejemplo al iniciar para dar contexto real
        self._cargar_ejemplos()

    # ── Métodos de evento ───────────────────────────────────────────────

    def agregar_informacion(self) -> None:
        """
        Evento: se ejecuta al presionar 'Agregar' o la tecla Enter.
        Delega al servicio la validación de duplicados y actualiza la vista.
        """
        texto: str = self.campo_texto.get().strip()

        if not texto:
            messagebox.showwarning("Campo vacío", "Escribe una tarea antes de agregar.")
            return

        nueva_tarea: Dato = Dato(texto)
        fue_agregada: bool = self.gestor.agregar_dato(nueva_tarea)

        if fue_agregada:
            self.lista_datos.insert(tk.END, str(nueva_tarea))
            self.campo_texto.delete(0, tk.END)
            self._actualizar_contador()
        else:
            messagebox.showinfo(
                "Tarea duplicada",
                f'"{texto}" ya está en la lista.',
            )

    def completar_tarea(self) -> None:
        """
        Evento: se ejecuta al presionar '✔ Completar'.
        Marca la tarea seleccionada como completada en el modelo
        y actualiza su texto en la lista visual con el prefijo ✔.
        """
        seleccion: tuple = self.lista_datos.curselection()

        if not seleccion:
            messagebox.showwarning(
                "Sin selección", "Selecciona una tarea para marcarla como completada."
            )
            return

        indice: int = seleccion[0]
        cambio_exitoso: bool = self.gestor.marcar_completada_por_indice(indice)

        if cambio_exitoso:
            # Refresca el texto del ítem en la lista con el nuevo estado
            tarea: Dato = self.gestor.obtener_todos()[indice]
            self.lista_datos.delete(indice)
            self.lista_datos.insert(indice, str(tarea))
        else:
            messagebox.showinfo("Ya completada", "Esta tarea ya fue marcada como completada.")

    def limpiar_informacion(self) -> None:
        """
        Evento: se ejecuta al presionar 'Eliminar'.
        Comportamiento inteligente:
          - Si hay ítem seleccionado → lo elimina de la lista y del modelo.
          - Si no hay selección → borra el texto del campo de entrada.
        """
        seleccion: tuple = self.lista_datos.curselection()

        if seleccion:
            indice: int = seleccion[0]
            self.lista_datos.delete(indice)
            self.gestor.eliminar_dato_por_indice(indice)
            self._actualizar_contador()
        else:
            self.campo_texto.delete(0, tk.END)

    def eliminar_todo(self) -> None:
        """
        Evento: se ejecuta al presionar 'Eliminar todo'.
        Solicita confirmación antes de vaciar la lista completa.
        """
        if len(self.gestor) == 0:
            messagebox.showinfo("Lista vacía", "No hay tareas para eliminar.")
            return

        confirmacion: bool = messagebox.askyesno(
            "Confirmar",
            "¿Deseas eliminar todas las tareas de la lista?",
        )
        if confirmacion:
            self.lista_datos.delete(0, tk.END)
            self.gestor.eliminar_todos()
            self._actualizar_contador()

    # ── Métodos auxiliares privados ─────────────────────────────────────

    def _actualizar_contador(self) -> None:
        """
        Sincroniza la etiqueta del contador con el estado real del modelo.
        Usa len(gestor) que internamente llama a __len__ de GestorDatos.
        """
        total: int = len(self.gestor)
        texto_plural: str = "tarea" if total == 1 else "tareas"
        self.etiqueta_contador.config(text=f"Total: {total} {texto_plural}")

    def _cargar_ejemplos(self) -> None:
        """
        Precarga tareas reales de ejemplo al iniciar la aplicación.
        Permite ver de inmediato cómo funciona la interfaz sin necesidad
        de ingresar datos manualmente para probarla.
        """
        for texto in self.TAREAS_EJEMPLO:
            tarea: Dato = Dato(texto)
            self.gestor.agregar_dato(tarea)
            self.lista_datos.insert(tk.END, str(tarea))
        self._actualizar_contador()


# ── Punto de entrada ────────────────────────────────────────────────────

def main() -> None:
    """Inicializa la ventana principal de Tkinter y lanza el bucle de eventos."""
    ventana_principal: tk.Tk = tk.Tk()
    
    # Inicializa la aplicación GUI con la ventana principal
    app = AplicacionGUI(ventana_principal)
    
    # Lanza el bucle de eventos para mantener la ventana abierta
    ventana_principal.mainloop()

if __name__ == "__main__":
    main()