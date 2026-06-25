import tkinter as tk
import winsound
import keyboard

ventana = tk.Tk()

ventana.title("requiem")

ventana.geometry("500x400")
ventana.minsize(400, 400)

ventana.iconbitmap(r"C:\Users\maxyc\OneDrive\Desktop\mochila\python\DeathCount\GatoPendejo.ico")

ventana.configure(bg="black")

death = 0

mute = False

def Requiem(event):
    global death
    death += 1
    Cuenta.config(text=death)
    if mute == False:
        winsound.PlaySound(r"C:\Users\maxyc\OneDrive\Desktop\mochila\python\DeathCount\GatoPendejo.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)


keyboard.on_press_key("p", Requiem)



Cuenta = tk.Label(ventana,
                  text= death,
                  font=("arial", 40, "bold"),
                  fg="gold",
                  bg="black"
)
Cuenta.pack(expand=True)

imanomute = tk.PhotoImage(file=r"C:\Users\maxyc\OneDrive\Desktop\mochila\python\DeathCount\nomute.png")
imamute = tk.PhotoImage(file=r"C:\Users\maxyc\OneDrive\Desktop\mochila\python\DeathCount\mute.png")


def mutear():
    global mute
    mute = not mute
    if mute:
        sshh.configure(image=imamute)
    else:
        sshh.configure(image=imanomute)







sshh = tk.Button(ventana)
sshh.configure(width=50, height=50, bg="gold", image=imanomute, command=mutear,)
sshh.place(x=0, y=0)













ventana.mainloop()