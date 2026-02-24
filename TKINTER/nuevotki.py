import tkinter as tk

# -------- FUNCIONES --------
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

def borrar():
    entry_nombre.delete(0, tk.END)

# -------- VENTANA PRINCIPAL --------
ventana = tk.Tk()
ventana.title("Sistema en Columnas")
ventana.geometry("900x400")
ventana.config(bg="#1e1e1e")  # Fondo oscuro

# Configurar columnas responsivas
ventana.columnconfigure(0, weight=1)
ventana.columnconfigure(1, weight=1)
ventana.columnconfigure(2, weight=1)

# ===============================
# 🟢 COLUMNA 1 - REGISTRO
# ===============================
frame_registro = tk.Frame(ventana, bg="#2ecc71", padx=20, pady=20)
frame_registro.grid(row=0, column=0, padx=10, pady=20, sticky="nsew")

tk.Label(frame_registro, text="REGISTRO", bg="#2ecc71",
         font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(frame_registro, text="Nombre:", bg="#2ecc71").pack()
entry_nombre = tk.Entry(frame_registro)
entry_nombre.pack(pady=5)

tk.Button(frame_registro, text="Borrar", command=borrar,
          bg="white").pack(pady=10)

# ===============================
# 🔵 COLUMNA 2 - SUMA
# ===============================
frame_suma = tk.Frame(ventana, bg="#3498db", padx=20, pady=20)
frame_suma.grid(row=0, column=1, padx=10, pady=20, sticky="nsew")

tk.Label(frame_suma, text="SUMA", bg="#3498db",
         font=("Arial", 16, "bold")).pack(pady=10)

entry_suma1 = tk.Entry(frame_suma)
entry_suma1.pack(pady=5)

entry_suma2 = tk.Entry(frame_suma)
entry_suma2.pack(pady=5)

tk.Button(frame_suma, text="Sumar", command=sumar,
          bg="white").pack(pady=10)

label_resultado_suma = tk.Label(frame_suma, text="Resultado:",
                                bg="#3498db")
label_resultado_suma.pack()

# ===============================
# 🔴 COLUMNA 3 - RESTA
# ===============================
frame_resta = tk.Frame(ventana, bg="#e74c3c", padx=20, pady=20)
frame_resta.grid(row=0, column=2, padx=10, pady=20, sticky="nsew")

tk.Label(frame_resta, text="RESTA", bg="#e74c3c",
         font=("Arial", 16, "bold")).pack(pady=10)

entry_resta1 = tk.Entry(frame_resta)
entry_resta1.pack(pady=5)

entry_resta2 = tk.Entry(frame_resta)
entry_resta2.pack(pady=5)

tk.Button(frame_resta, text="Restar", command=restar,
          bg="white").pack(pady=10)

label_resultado_resta = tk.Label(frame_resta, text="Resultado:",
                                 bg="#e74c3c")
label_resultado_resta.pack()

ventana.mainloop()