import tkinter as tk

def guardar():
    print("Nombre:", entry_nombre.get())
    print("Tipo:", tipo_usuario.get())

ventana = tk.Tk()
ventana.title("Registro con opciones")
ventana.geometry("400x300")

frame = tk.Frame(ventana)
frame.pack(pady=20)

# Nombre
tk.Label(frame, text="Nombre:").grid(row=0, column=0)
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=0, column=1)

# Variable para guardar selección
tipo_usuario = tk.StringVar()
tipo_usuario.set("Estudiante")  # valor por defecto

# Texto lateral
tk.Label(frame, text="Tipo:").grid(row=1, column=0, pady=10)

# Opciones laterales
tk.Radiobutton(frame, text="Estudiante",
               variable=tipo_usuario,
               value="Estudiante").grid(row=1, column=1, sticky="w")

tk.Radiobutton(frame, text="Profesor",
               variable=tipo_usuario,
               value="Profesor").grid(row=2, column=1, sticky="w")

tk.Radiobutton(frame, text="Administrador",
               variable=tipo_usuario,
               value="Administrador").grid(row=3, column=1, sticky="w")

tk.Button(frame, text="Guardar", command=guardar).grid(row=4, column=0, columnspan=2, pady=15)

ventana.mainloop()