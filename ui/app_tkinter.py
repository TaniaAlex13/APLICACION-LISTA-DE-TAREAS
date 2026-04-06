import tkinter as tk
from tkinter import messagebox

class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Lista de Tareas")

        # Campo de entrada
        self.entry = tk.Entry(self.root, width=40)
        self.entry.pack(pady=10)

        # Botones
        tk.Button(self.root, text="Agregar", command=self.agregar_tarea).pack()
        tk.Button(self.root, text="Completar", command=self.completar_tarea).pack()
        tk.Button(self.root, text="Eliminar", command=self.eliminar_tarea).pack()

        # Lista de tareas
        self.lista = tk.Listbox(self.root, width=50)
        self.lista.pack(pady=10)

        # 🔥 ATAJOS DE TECLADO (AQUÍ ESTÁ EL ERROR QUE TENÍAS)
        self.root.bind("<Return>", lambda event: self.agregar_tarea())
        self.root.bind("<c>", lambda event: self.completar_tarea())
        self.root.bind("<Delete>", lambda event: self.eliminar_tarea())
        self.root.bind("<Escape>", lambda event: self.root.quit())

        # Mostrar lista inicial
        self.actualizar_lista()

    def agregar_tarea(self):
        texto = self.entry.get()
        if texto.strip() != "":
            self.servicio.agregar_tarea(texto)
            self.entry.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Escribe una tarea")

    def completar_tarea(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.completar_tarea(seleccion[0])
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecciona una tarea")

    def eliminar_tarea(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.eliminar_tarea(seleccion[0])
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecciona una tarea")

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for tarea in self.servicio.obtener_tareas():
            if tarea.completada:
                self.lista.insert(tk.END, str(tarea))
                self.lista.itemconfig(tk.END, fg="green")
            else:
                self.lista.insert(tk.END, str(tarea))
                

