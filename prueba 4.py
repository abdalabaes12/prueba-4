import tkinter as tk
from tkinter import messagebox, ttk
import random

class Tarea:
    def __init__(self, materia, descripcion):
        self.materia = materia
        self.descripcion = descripcion

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tareas = []
        self.historial_estres = []

    def agregar_tarea(self, materia, descripcion):
        nueva_tarea = Tarea(materia, descripcion)
        self.tareas.append(nueva_tarea)
        
    def registrar_estres(self, nivel):
        self.historial_estres.append(nivel)

class SistemaApoyoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Apoyo Estudiantil ")
        self.root.geometry("450x550")
        self.root.configure(bg="#f8f9fa")
        
        self.estudiante = None
        
        self.consejos_bajos = ["¡Vas por excelente camino! Mantén ese ritmo.", "La constancia es la clave del éxito. ¡Sigue así!"]
        self.consejos_moderados = ["Organiza por prioridad. Roma no se construyó en un día.", "Toma descansos de 10 minutos por cada hora."]
        self.consejos_altos = ["Es momento de parar un poco y dormir tus horas.", "No cargues con todo tú solo; pide apoyo."]

        self.lbl_titulo = tk.Label(root, text="SISTEMA DE APOYO", font=("Helvetica", 14, "bold"), fg="#2c3e50", bg="#f8f9fa")
        self.lbl_titulo.pack(pady=15)
        
        self.frame_reg = tk.LabelFrame(root, text=" Registro de Usuario ", font=("Arial", 10, "bold"), bg="#ffffff", padx=10, pady=10)
        self.frame_reg.pack(fill="x", padx=20, pady=5)
        
        tk.Label(self.frame_reg, text="Nombre:", bg="#ffffff").grid(row=0, column=0, sticky="w")
        self.entry_nombre = tk.Entry(self.frame_reg, width=22, font=("Arial", 10))
        self.entry_nombre.grid(row=0, column=1, padx=5)
        
        self.btn_reg = tk.Button(self.frame_reg, text="Iniciar", bg="#3498db", fg="white", font=("Arial", 9, "bold"), command=self.registrar_usuario)
        self.btn_reg.grid(row=0, column=2, padx=5)
        
        self.frame_tar = tk.LabelFrame(root, text=" Nueva Tarea ", font=("Arial", 10, "bold"), bg="#ffffff", padx=10, pady=10)
        self.frame_tar.pack(fill="x", padx=20, pady=10)
        
        tk.Label(self.frame_tar, text="Materia:", bg="#ffffff").pack(anchor="w")
        self.entry_materia = tk.Entry(self.frame_tar, width=40, font=("Arial", 10))
        self.entry_materia.pack(pady=2)
        
        tk.Label(self.frame_tar, text="Descripción:", bg="#ffffff").pack(anchor="w")
        self.entry_desc = tk.Entry(self.frame_tar, width=40, font=("Arial", 10))
        self.entry_desc.pack(pady=2)
        
        self.btn_grabar_tarea = tk.Button(self.frame_tar, text="Guardar en Agenda", bg="#2ecc71", fg="white", font=("Arial", 9, "bold"), command=self.guardar_tarea)
        self.btn_grabar_tarea.pack(pady=8)
        
        self.frame_est = tk.LabelFrame(root, text=" Estado Emocional ", font=("Arial", 10, "bold"), bg="#ffffff", padx=10, pady=10)
        self.frame_est.pack(fill="x", padx=20, pady=5)
        
        tk.Label(self.frame_est, text="¿Estrés del 1 al 10?", bg="#ffffff").pack()
        self.escala_nivel = tk.Scale(self.frame_est, from_=1, to=10, orient="horizontal", length=350, bg="#ffffff", highlightthickness=0)
        self.escala_nivel.pack(pady=2)
        
        self.btn_evaluar = tk.Button(self.frame_est, text="Registrar Nivel de Estrés", bg="#e67e22", fg="white", font=("Arial", 9, "bold"), command=self.analizar_estres)
        self.btn_evaluar.pack(pady=5)
        
        self.btn_organizador = tk.Button(root, text="📊 ABRIR ORGANIZADOR DE DATOS", bg="#2c3e50", fg="white", font=("Helvetica", 11, "bold"), height=2, command=self.abrir_ventana_organizador)
        self.btn_organizador.pack(fill="x", padx=20, pady=20)

    def registrar_usuario(self):
        nombre = self.entry_nombre.get()
        if nombre:
            self.estudiante = Estudiante(nombre)
            messagebox.showinfo("Éxito", f"¡Hola, {nombre}! Sesión iniciada.")
        else:
            messagebox.showwarning("Atención", "Escribe tu nombre.")

    def guardar_tarea(self):
        if not self.estudiante:
            messagebox.showwarning("Error", "Primero debes iniciar sesión arriba.")
            return
        mat = self.entry_materia.get()
        desc = self.entry_desc.get()
        if mat and desc:
            self.estudiante.agregar_tarea(mat, desc)
            messagebox.showinfo("Éxito", "Tarea guardada.")
            self.entry_materia.delete(0, tk.END)
            self.entry_desc.delete(0, tk.END)
        else:
            messagebox.showwarning("Atención", "Llena todos los campos.")

    def analizar_estres(self):
        if not self.estudiante:
            messagebox.showwarning("Error", "Inicia sesión primero.")
            return
        nivel = self.escala_nivel.get()
        self.estudiante.registrar_estres(nivel)
        
        if nivel <= 4:
            consejo = random.choice(self.consejos_bajos)
            messagebox.showinfo("Estrés Bajo", f"Nivel {nivel}/10\n\n{consejo}")
        elif nivel <= 7:
            consejo = random.choice(self.consejos_moderados)
            messagebox.showwarning("Estrés Moderado", f"Nivel {nivel}/10\n\n{consejo}")
        else:
            consejo = random.choice(self.consejos_altos)
            messagebox.showerror("Estrés Alto", f"¡Alerta! Nivel {nivel}/10\n\n{consejo}")

    def abrir_ventana_organizador(self):
        if not self.estudiante:
            messagebox.showwarning("Error", "No hay datos que mostrar. Regístrate primero.")
            return
        
        ventana_datos = tk.Toplevel(self.root)
        ventana_datos.title(f"Organizador de Datos - {self.estudiante.nombre}")
        ventana_datos.geometry("600x450")
        ventana_datos.configure(bg="#ffffff")
        
        tk.Label(ventana_datos, text=f"EXPEDIENTE DE: {self.estudiante.nombre.upper()}", font=("Helvetica", 12, "bold"), bg="#ffffff", fg="#2c3e50").pack(pady=10)
        
        frame_tabla = tk.LabelFrame(ventana_datos, text=" 📝 Tareas Guardadas ", bg="#ffffff", font=("Arial", 10, "bold"))
        frame_tabla.pack(fill="both", expand=True, padx=15, pady=5)
        
        columnas = ("Materia", "Descripción Tarea")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=5)
        tabla.heading("Materia", text="MATERIA")
        tabla.heading("Descripción Tarea", text="DESCRIPCIÓN DE LA TAREA")
        tabla.column("Materia", width=150)
        tabla.column("Descripción Tarea", width=380)
        
        for t in self.estudiante.tareas:
            tabla.insert("", tk.END, values=(t.materia, t.descripcion))
        tabla.pack(fill="both", expand=True, padx=5, pady=5)
        
        frame_historial = tk.LabelFrame(ventana_datos, text=" 📊 Historial Clínico Emocional ", bg="#ffffff", font=("Arial", 10, "bold"))
        frame_historial.pack(fill="x", padx=15, pady=10)
        
        if len(self.estudiante.historial_estres) == 0:
            texto_estres = "No se han registrado mediciones de estrés en esta sesión."
        else:
            mediciones = [f"Medición #{i+1}: [{n}/10]" for i, n in enumerate(self.estudiante.historial_estres)]
            texto_estres = " -> ".join(mediciones)
            promedio = sum(self.estudiante.historial_estres) / len(self.estudiante.historial_estres)
            texto_estres += f"\n\n📈 Estrés Promedio de la Sesión: {promedio:.1f} / 10"
            
        lbl_historial = tk.Label(frame_historial, text=texto_estres, font=("Courier New", 10), bg="#f8f9fa", justify="left", anchor="w", padx=10, pady=10, bd=1, relief="solid")
        lbl_historial.pack(fill="x", padx=5, pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaApoyoGUI(root)
    root.mainloop()