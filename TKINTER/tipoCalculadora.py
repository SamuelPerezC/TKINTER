import tkinter as tk

# -------- FUNCIONES --------
def agregar_valor(valor):
    entrada.insert(tk.END, valor)

def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, resultado)
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Error")

def borrar():
    entrada.delete(0, tk.END)

# -------- VENTANA --------
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("350x500")
ventana.config(bg="#2c3e50")

# Entrada
entrada = tk.Entry(
    ventana,
    font=("Arial", 22),
    bd=10,
    relief="ridge",
    justify="right"
)
entrada.pack(fill="x", padx=10, pady=15)

# Frame botones
frame_botones = tk.Frame(ventana, bg="#2c3e50")
frame_botones.pack()

# Configurar grid
for i in range(4):
    frame_botones.columnconfigure(i, weight=1)
    frame_botones.rowconfigure(i, weight=1)

# Botones
botones = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("C",4,2), ("+",4,3),
]

for (texto, fila, columna) in botones:
    if texto == "C":
        boton = tk.Button(frame_botones, text=texto, font=("Arial",18),
                          bg="#e74c3c", fg="white",
                          command=borrar)
    else:
        boton = tk.Button(frame_botones, text=texto, font=("Arial",18),
                          bg="#34495e", fg="white",
                          command=lambda t=texto: agregar_valor(t))

    boton.grid(row=fila, column=columna, sticky="nsew", padx=5, pady=5)

# Botón igual
boton_igual = tk.Button(frame_botones, text="=",
                        font=("Arial",18,"bold"),
                        bg="#27ae60", fg="white",
                        command=calcular)

boton_igual.grid(row=5, column=0, columnspan=4,
                 sticky="nsew", padx=5, pady=10)

ventana.mainloop()