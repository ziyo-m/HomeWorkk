from tkinter import *
oyna = Tk()
oyna.title("Kvadrat")
oyna.geometry("300x300")
son = Entry(oyna, font=("Arial", 14))
son.pack(pady=10)
natija = Label(oyna, font=("Courier New", 12))
natija.pack(pady=10)
def chiqar():
    n = int(son.get())
    kvadrat = ""
    for i in range(n):
        kvadrat += "*" * n + "\n"
    natija.config(text=kvadrat)
Button(oyna, text="Chiqarish", command=chiqar).pack()
oyna.mainloop()
