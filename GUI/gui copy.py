import tkinter

root = tkinter.Tk()

root.title("Rezervační systém")

root.geometry("760x500")

frame = tkinter.LabelFrame(root, text="Nová rezervace", padx=15, pady=15)
frame.pack(padx=15, pady=15, fill="x")

text = tkinter.Label(frame, text="jméno:")
text.pack()

entry = tkinter.Entry(frame)
entry.pack()

text = tkinter.Button(frame, text="Datum(YYY-MM-DD):")
text.pack()

entry = tkinter.Button(frame)
entry.pack()

text = tkinter.Label(frame, text="Příchod(HH:MM):")
text.pack()

entry = tkinter.Button(frame)
entry.pack()

text = tkinter.Label(frame, text="odchod(HH:MM):")
text.pack()

entry = tkinter.Button(frame)
entry.pack()

button = tkinter.Button(frame, text="Přidat rezervaci")
button.pack()

tree = ttk.Treeview(root, columns=("id", "name", "datum", "příchod", "odchod"), show="headings")
tree.heading("id", text="ID")
tree.heading("name", text="Jméno")
tree.heading("datum", text="datum")
tree.heading("prichod", text="prichod")
tree.heading("odchod", text="odchod")
tree.pack(fill="both", expand=True)

root.mainloop()