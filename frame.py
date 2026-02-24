import tkinter as tk

root = tk.Tk()
root.title("Esempio Frame")

frame_pulsanti = tk.Frame(root)
frame_pulsanti.pack(pady=20)

btn1 = tk.Button(frame_pulsanti, text="Ok")
btn1.pack(side="left", padx=10)

btn2 = tk.Button(frame_pulsanti, text="Annulla")
btn2.pack(side="left", padx=10)

root.mainloop()