import tkinter as tk

ventana = tk.Tk()

ventana.title("requiem")

ventana.geometry("500x400")
ventana.minsize(400, 400)

ventana.iconbitmap(r"C:\Users\maxyc\OneDrive\Desktop\mochila\python\DeathCount\GatoPendejo.ico")

ventana.configure(bg="black")

#ventana.resizable(False, False) para bloquear el tamaño

frame1 = tk.Frame(ventana)
frame1.configure(width=200, height=200, bg="gold", bd=5)
frame1.pack()
frame2 = tk.Frame(frame1)
frame2.configure(width=100, height=100, bg="black", bd=5)
frame2.pack()

boton = tk.Button(frame2)
boton.configure(width=50, height=50, bg="gold", bd=1, text="Puto")
boton.pack()






ventana.mainloop()