import tkinter as tk
import random

ventana = tk.Tk()

ventana.title("mayor de edad?")
ventana.geometry("500x300")

def cara():
    print(random.choice(["cara", "cruz"]))

etiqueta =tk.Label(ventana, text="pulsa para lanzar la moneda", font=("Comic sans", 14))
etiqueta.pack()

frame = tk.Frame(ventana, bg="#0092FF", padx=15, pady=15)
frame.pack(pady=5)

tk.Button(frame, text="Lanzar", bg="white", fg="black", padx= 10, pady=5, command=cara).pack(pady=15)

ventana.mainloop()