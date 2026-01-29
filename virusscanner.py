from tkinter import*
from tkinter import messagebox
scr=Tk()
scr.geometry("200x200")
def msg():
    messagebox.showwarning("Alert","Stop! Virus found")
btn=Button(scr,text="Scan For Virus",command=msg)
btn.place(x=40,y=80)
scr.mainloop()