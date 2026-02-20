from tkinter import *
from tkinter import messagebox

def em():
    if (E1.get() == "" or s.get() == "" or E2.get() == ""):
        messagebox.showerror("Error", "Every field should be filled")
    else:
        t1.insert(END, f"Name :{E1.get()} | Age :{s.get()} | Course : {E2.get()}\n")
        messagebox.showinfo("Success", "Successfully added a student")
        E1.delete(0,END)
        E2.delete(0,END)
def de():
    select = t1.curselection()
    if select:
        t1.delete(select[0])
        messagebox.showinfo("Deleted", "deleted successfully")
    else:
        messagebox.showerror("Error", "Select a student to delete")
obj = Tk()
obj.title("Student Management System")
obj.geometry("1000x1000")

Label(obj, text = "Student Management System", font = ("Arial",30,"bold")).pack(pady = 10)

f1 = Frame(obj, bd = 5)
f1.pack()

uname = Label(f1, text = "Name")
uname.grid(row = 1,column = 0, pady = 5)
E1 = Entry(f1)
E1.grid(row = 1, column =  1)

a1 = Label(f1, text = "Age")
a1.grid(row = 2,column = 0, pady = 5)
s = Scale(f1, from_=5, to = 30, orient = HORIZONTAL, resolution = 1)
s.grid(row = 2, column = 1)

c1 = Label(f1, text = "Course")
c1.grid(row = 3,column = 0, pady = 5)
E2 = Entry(f1)
E2.grid(row = 3, column = 1)

Button(obj, text = "Add Student", command = em).pack(pady = 10)
t1 = Listbox(obj, height = 30, width = 300, bd = 5)
t1.pack(pady = 10)

Button(obj, text = "Delete selected", command = de).pack(pady = 10)
obj.mainloop()