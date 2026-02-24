import tkinter as tk

# -------- FUNCIONES --------
def guardar():
    print("Nombre:", entry_nombre.get())

def borrar():
    entry_nombre.delete(0, tk.END)

def sumar():
    try:
        resultado = float(entry_suma1.get()) + float(entry_suma2.get())
        label_resultado_suma.config(text="Resultado: " + str(resultado))
    except:
        label_resultado_suma.config(text="Error")

def restar():
    try:
        resultado = float(entry_resta1.get()) - float(entry_resta2.get())
        label_resultado_resta.config(text="Resultado: " + str(resultado))
    except:
        label_resultado_resta.config(text="Error")


# -------- VENTANA PRINCIPAL --------
ventana = tk.Tk()
ventana.title("REGISTRO + SUMA +RESTA")
ventana.geometry("500x500")

# ===============================
# 📌 SECCIÓN 1 - REGISTRO
# ===============================
frame_registro = tk.LabelFrame(ventana, text="Registro Usuario", padx=10, pady=10)
frame_registro.pack(pady=10, fill="x")

tk.Label(frame_registro, text="Nombre:").pack()
entry_nombre = tk.Entry(frame_registro)
entry_nombre.pack()

tk.Button(frame_registro, text="Guardar", command=guardar).pack(pady=5)
tk.Button(frame_registro, text="Borrar", command=borrar).pack()

# ===============================
# 📌 SECCIÓN 2 - SUMA
# ===============================
frame_suma = tk.LabelFrame(ventana, text="Sumar", padx=10, pady=10)
frame_suma.pack(pady=10, fill="x")

entry_suma1 = tk.Entry(frame_suma)
entry_suma1.pack()

entry_suma2 = tk.Entry(frame_suma)
entry_suma2.pack()

tk.Button(frame_suma, text="Sumar", command=sumar).pack(pady=5)

label_resultado_suma = tk.Label(frame_suma, text="Resultado:")
label_resultado_suma.pack()

# ===============================
# 📌 SECCIÓN 3 - RESTA
# ===============================
frame_resta = tk.LabelFrame(ventana, text="Restar", padx=10, pady=10)
frame_resta.pack(pady=10, fill="x")

entry_resta1 = tk.Entry(frame_resta)
entry_resta1.pack()

entry_resta2 = tk.Entry(frame_resta)
entry_resta2.pack()

tk.Button(frame_resta, text="Restar", command=restar).pack(pady=5)

label_resultado_resta = tk.Label(frame_resta, text="Resultado:")
label_resultado_resta.pack()

ventana.mainloop()