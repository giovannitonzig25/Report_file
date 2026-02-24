import tkinter as tk

def somma():
    somma = int(input_testo1.get()) + int(input_testo2.get())
    etichetta.config(text = somma)



root = tk.Tk()
root.title("Input Tkinter")

frame = tk.Frame(root)
frame.place(relx=0.5, rely=0.1, anchor="center")

etichetta = tk.Label(frame, text = "inserisci in input i 2 numeri e io ti farò la somma")
etichetta.grid(row=0, column=0, columnspan=2, padx=20, pady=10)

input_testo1 = tk.Entry(frame)
input_testo1.grid(row=1, column=0, padx=20, pady=5)

input_testo2 = tk.Entry(frame)
input_testo2.grid(row=1, column=1, padx=20, pady=5)

bottone = tk.Button(frame, text="Fai la somma", command=somma)
bottone.grid(row=2, column=0, columnspan=2, padx=20, pady=10)

root.mainloop()

