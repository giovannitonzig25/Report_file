import tkinter as tk

def saluta():
    print("Ciao!")

def bossetti():
    print("è INNOCENTE!!")

root = tk.Tk()
root.title("Pulsante")

bottone = tk.Button(root, text="Saluta", command=saluta)
bottone.pack()

bottone2= tk.Button(root, text="Ma quindi Bossetti...", command=bossetti)
bottone2.pack()

root.mainloop()
