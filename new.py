from tkinter import *
window=Tk()
window.title("Welcome to Timetable")
def enter():
    root=Tk()
    root.mainloop

b1=Button(window, text= "Enter",command=enter())
b1.pack()
window.mainloop

