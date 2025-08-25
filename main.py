from tkinter import *

def calculate():
    """Convert Miles into Km"""
    miles = float(input_box.get())
    km = miles*1.60934
    label_4.config(text=f"{km:.2f}")

window = Tk()
window.title("Miles to Km Converter.")
window.config(padx=20, pady=20)

# input_box
input_box = Entry(width=10)
input_box.grid(column=1, row=0)

# labels
label_1 = Label(text="Miles")
label_2 = Label(text="is equal to")
label_3 = Label(text="Km")
label_4 = Label(text=0)

label_1.grid(column=2, row=0)
label_2.grid(column=0, row=1)
label_3.grid(column=2, row=1)
label_4.grid(column=1, row=1)

label_list = [label_1, label_2, label_3, label_4]
for label in label_list:
    label.config(padx=10, pady=10)

# Button
button = Button(text="Calculate", command=calculate)
button.config(padx=5, pady=3)
button.grid(column=1, row=2)


window.mainloop()
