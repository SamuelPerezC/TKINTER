#from usuario_modelo import Usuario
import tkinter as ventana

obj_ventana = ventana.Tk()
obj_ventana.title("registro usuario")
obj_ventana.config(width= 1200, height= 1000, bg = "black")
obj_ventana.resizable(False,False)

titulo_label=ventana.Label(obj_ventana, text= "registrar usuario")
titulo_label.config(bg="black", font=("Arial", 20),fg="green")
titulo_label.pack()
seccion1=ventana.Frame(obj_ventana)
seccion1.pack()
titulo_seccion1=ventana.Label(seccion1,text="Datos de usuario")
titulo_seccion1.pack()
label_nombre=ventana.Label(seccion1, text="Digite el nombre")
label_nombre.pack()
entry_nombre=ventana.Entry(seccion1)
entry_nombre.pack()
boton_enviar=ventana.Button(seccion1,text="Guardar", command=lambda: print("nombre:", entry_nombre.get()))
boton_enviar.pack()
boton_borrar=ventana.Button(seccion1,text="Borrar info", command=lambda: entry_nombre.delete(0, ventana.END) )
boton_borrar.pack()

obj_ventana.mainloop()