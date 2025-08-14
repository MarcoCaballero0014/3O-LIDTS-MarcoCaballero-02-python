import tkinter as ttk 

ventana = ttk.Tk()
ventana.title("Pracrica 02 Python")
ventana.geometry("520x480")
Etiqueta1 = ttk.Label(ventana,text="ingresar nombre: ")
Etiqueta1.place(x=120, y=75)
entrada = ttk.Entry()
entrada.place(x=120,y=100, width=200)
btnAceptar = ttk.Button(text="Aceptar")
btnAceptar.place(x=120, y=125)
btnCancelar = ttk.Button(text="Cancelar")
btnCancelar.place(x=180, y=125)
ventana.mainloop()