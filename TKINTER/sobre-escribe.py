import tkinter as tk

def guardar():
    nombre = entry_nombre.get()

    if nombre.strip() != "":
        nombre_modificado = nombre.upper()  # convertir a mayúsculas

        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, nombre_modificado)

ventana = tk.Tk()
ventana.title("Sobrescribir Nombre")
ventana.geometry("300x200")

tk.Label(ventana, text="Nombre:").pack(pady=5)

entry_nombre = tk.Entry(ventana)
entry_nombre.pack(pady=5)

tk.Button(ventana, text="Guardar", command=guardar).pack(pady=10)

ventana.mainloop()