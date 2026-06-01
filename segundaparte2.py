import tkinter as tk
from tkinter import ttk
from modelo import SistemaSalud, Estudiante, ControlSalud
# ===============================
# INTERFAZ (CLASE PRINCIPAL)
# ===============================

class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Salud Escolar")
        self.root.geometry("800x550")
        self.root.configure(bg="#F5F7FA")

        self.sistema = SistemaSalud()

        self.frame_principal = tk.Frame(root, bg="#F5F7FA")
        self.frame_principal.pack(fill="both", expand=True)

        self.crear_menu()
        self.vista_registrar_estudiante()

    def limpiar_frame(self):
        for widget in self.frame_principal.winfo_children():
            widget.destroy()

    # ---------------- MENU ----------------
    def crear_menu(self):
        menu = tk.Menu(self.root)

        menu.add_command(label="Registrar Estudiante", command=self.vista_registrar_estudiante)
        menu.add_command(label="Registrar Control", command=self.vista_registrar_control)
        menu.add_command(label="Lista de Estudiantes", command=self.vista_lista_estudiantes)

        self.root.config(menu=menu)

    # ---------------- REGISTRAR ESTUDIANTE ----------------
    def vista_registrar_estudiante(self):
        self.limpiar_frame()

        tk.Label(self.frame_principal, text="Registrar Estudiante",
                 font=("Arial", 16), bg="#F5F7FA").pack(pady=10)

        self.entries_est = {}
        campos = ["Código", "Nombre", "Edad", "Sexo", "Curso"]

        for campo in campos:
            tk.Label(self.frame_principal, text=campo, bg="#F5F7FA").pack()
            entry = tk.Entry(self.frame_principal)
            entry.pack()
            self.entries_est[campo] = entry

        tk.Button(self.frame_principal, text="Guardar",
                  bg="#4CAF50", fg="white",
                  command=self.guardar_estudiante).pack(pady=10)

    def guardar_estudiante(self):
        try:
            est = Estudiante(
                self.entries_est["Código"].get(),
                self.entries_est["Nombre"].get(),
                int(self.entries_est["Edad"].get()),
                self.entries_est["Sexo"].get(),
                self.entries_est["Curso"].get()
            )
            self.sistema.registrar_estudiante(est)

            for e in self.entries_est.values():
                e.delete(0, tk.END)

        except:
            pass

    # ---------------- REGISTRAR CONTROL ----------------
    def vista_registrar_control(self):
        self.limpiar_frame()

        tk.Label(self.frame_principal, text="Registrar Control",
                 font=("Arial", 16), bg="#F5F7FA").pack(pady=10)

        tk.Label(self.frame_principal, text="Estudiante").pack()

        self.combo = ttk.Combobox(self.frame_principal)
        self.combo['values'] = [f"{e._codigo} - {e._nombre}" for e in self.sistema.obtener_estudiantes()]
        self.combo.pack()

        self.entries_ctrl = {}
        campos = ["Fecha", "Peso", "Talla", "Observación"]

        for campo in campos:
            tk.Label(self.frame_principal, text=campo, bg="#F5F7FA").pack()
            entry = tk.Entry(self.frame_principal)
            entry.pack()
            self.entries_ctrl[campo] = entry

        self.resultado_label = tk.Label(self.frame_principal, text="", bg="#F5F7FA", font=("Arial", 12))
        self.resultado_label.pack(pady=10)

        tk.Button(self.frame_principal, text="Resultado",
                  bg="#FF9800", fg="white",
                  command=self.calcular_resultado).pack(pady=5)

        tk.Button(self.frame_principal, text="Guardar",
                  bg="#2196F3", fg="white",
                  command=self.guardar_control).pack(pady=5)

    def calcular_resultado(self):
        try:
            control = ControlSalud(
                self.entries_ctrl["Fecha"].get(),
                float(self.entries_ctrl["Peso"].get()),
                float(self.entries_ctrl["Talla"].get()),
                self.entries_ctrl["Observación"].get()
            )

            imc = round(control.calcular_imc(), 2)
            estado = control.estado_nutricional()

            self.resultado_label.config(text=f"IMC: {imc} | Estado: {estado}")
        except:
            self.resultado_label.config(text="Datos inválidos")

    def guardar_control(self):
        try:
            codigo = self.combo.get().split(" - ")[0]

            control = ControlSalud(
                self.entries_ctrl["Fecha"].get(),
                float(self.entries_ctrl["Peso"].get()),
                float(self.entries_ctrl["Talla"].get()),
                self.entries_ctrl["Observación"].get()
            )

            self.sistema.registrar_control(codigo, control)

            for e in self.entries_ctrl.values():
                e.delete(0, tk.END)

            self.resultado_label.config(text="Guardado correctamente")

        except:
            self.resultado_label.config(text="Error al guardar")

    # ---------------- LISTA ----------------
    def vista_lista_estudiantes(self):
        self.limpiar_frame()

        tk.Label(self.frame_principal, text="Lista de Estudiantes",
                 font=("Arial", 16), bg="#F9F9F9").pack(pady=10)

        frame_tabla = tk.Frame(self.frame_principal)
        frame_tabla.pack(fill="both", expand=True)
        scroll = tk.Scrollbar(frame_tabla)
        scroll.pack(side="right", fill="y")
        tabla = ttk.Treeview(
            frame_tabla,
            columns=("Codigo", "Nombre", "Edad", "Curso", "IMC", "Estado"),
            show="headings",
            yscrollcommand=scroll.set
        )

        scroll.config(command=tabla.yview)

        columnas = ("Codigo", "Nombre", "Edad", "Curso", "IMC", "Estado")

        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=100)

        tabla.pack(fill="both", expand=True)

        for est in self.sistema.obtener_estudiantes():
            imc, estado = est.ultimo_resultado()
            tabla.insert("", "end", values=(
                est._codigo,
                est._nombre,
                est._edad,
                est._curso,
                imc,
                estado
            ))


# ===============================
# EJECUCIÓN
# ===============================
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()