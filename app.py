import tkinter as tk

def mostra_testo():
    testo_inserito = input_testo.get()
    etichetta.config(text = testo_inserito)



root = tk.Tk()
root.title("Input Tkinter")

etichetta = tk.Label(root, text = "Scrivi qualcosa e premi il pulsante")
etichetta.pack(padx=20, pady=10)

input_testo = tk.Entry(root)
input_testo.pack(padx=20, pady=5)

bottone = tk.Button(root, text="Mostra testo", command=mostra_testo)
bottone.pack(padx=20, pady=10)

root.mainloop()
