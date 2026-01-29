from tkinter import*
scr=Tk()
scr.title("Evet Handler")
scr.geometry("100x100")
def kpress(event):
    print(event.char)
scr.bind("<Key>",kpress)
def click(event):
    print("\nThe button was clicked!!!")
btn=Button(text="Click ME!!!")
btn.pack()
btn.bind("<Button-1>",click)
scr.mainloop()
