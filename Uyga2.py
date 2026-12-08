from tkinter import *
oyna = Tk()
oyna.title("Juft sonlar")
oyna.geometry("300x200")
son = Entry(oyna, font=("Arial", 14))
son.pack(pady=15)
natija = Label(oyna, font=("Arial", 14))
natija.pack(pady=10)
def chiqar():
    sonlar = son.get().split()
    juft = []
    for i in sonlar:
        if int(i) % 2 == 0:
            juft.append(i)
    natija.config(text=" ".join(juft))
Button(oyna, text="Chiqarish", command=chiqar).pack()
oyna.mainloop()
