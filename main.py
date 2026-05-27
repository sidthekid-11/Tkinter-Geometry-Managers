from tkinter import *
from datetime import date

window = Tk()

window.title("Age Calculator App")
window.geometry("400x400")

def age():
    n = e1.get()
    y = int(e2.get())

    current = date.today().year
    result = current - y

    label_result.config(text=f"Hello {n}, you are {result} years old")

Label(window, text="Name").pack()
e1 = Entry(window)
e1.pack()

Label(window, text="Birth Year").pack()
e2 = Entry(window)
e2.pack()

Button(window, text="Calculate Age", command=age).pack(pady=10)

label_result = Label(window, text="")
label_result.pack()

window.mainloop()