import tkinter as tk
from tkinter import ttk, messagebox

# Funcion al presionar Aceptar
def aceptar():
    nombre = entrada.get()
    if nombre:
        messagebox.showinfo("Informacion", f"Hola, {nombre}!")
    else:
        messagebox.showwarning("Advertencia", "Por favor, ingresa tu nombre.")

# Funcion al presionar Cancelar
def cancelar():
    entrada.delete(0, tk.END)

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Interfaz Nivel Senior")
ventana.geometry("500x300")
ventana.configure(bg="#2b2b3f")  # Fondo oscuro moderno
ventana.resizable(False, False)

# Estilo ttk moderno
style = ttk.Style(ventana)
style.theme_use('clam')

style.configure("TLabel", background="#2b2b3f", foreground="#ffffff", font=("Helvetica", 14))
style.configure("TEntry", font=("Helvetica", 12))
style.map("TEntry",
          foreground=[('focus', '#ff6f61')],
          fieldbackground=[('!focus', '#3c3c55'), ('focus', '#4a4a70')])

style.configure("TButton",
                font=("Helvetica", 12, "bold"),
                foreground="#ffffff",
                background="#4caf50",
                borderwidth=0,
                focusthickness=3,
                focuscolor='none')
style.map("TButton",
          background=[('active', '#45a049')])

# Contenedor principal
frame = tk.Frame(ventana, bg="#2b2b3f")
frame.pack(expand=True)

# Etiqueta
lbl_nombre = ttk.Label(frame, text="Ingresa tu nombre:")
lbl_nombre.pack(pady=20)

# Entrada de texto
entrada = ttk.Entry(frame, width=30)
entrada.pack(pady=10, ipady=5)

# Frame de botones
frame_botones = tk.Frame(frame, bg="#2b2b3f")
frame_botones.pack(pady=30)

# Boton Aceptar
btn_aceptar = tk.Button(frame_botones, text="Aceptar", command=aceptar,
                        bg="#4caf50", fg="#ffffff", font=("Helvetica", 12, "bold"),
                        activebackground="#45a049", bd=0, width=12, relief="ridge")
btn_aceptar.pack(side=tk.LEFT, padx=15)

# Boton Cancelar
btn_cancelar = tk.Button(frame_botones, text="Cancelar", command=cancelar,
                         bg="#f44336", fg="#ffffff", font=("Helvetica", 12, "bold"),
                         activebackground="#da190b", bd=0, width=12, relief="ridge")
btn_cancelar.pack(side=tk.LEFT, padx=15)

ventana.mainloop()
