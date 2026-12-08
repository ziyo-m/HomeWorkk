from tkinter import *
oyna = Tk()
oyna.title("Matn hisoblagich")
oyna.geometry("350x250")
matn = Entry(oyna, font=("Arial", 13), width=30)
matn.pack(pady=15)
natija = Label(oyna, font=("Arial", 12), justify=LEFT)
natija.pack(pady=15)
def hisobla():
    text = matn.get()
    soz = len(text.split())
    harf = sum(1 for i in text if i.isalpha())
    belgi = sum(1 for i in text if not i.isalpha() and not i.isspace())
    natija.config(
        text=f"So'zlar soni: {soz}\n"
             f"Harflar soni: {harf}\n"
             f"Belgilar soni: {belgi}"
    )
Button(oyna, text="Hisoblash", command=hisobla).pack()
oyna.mainloop()


