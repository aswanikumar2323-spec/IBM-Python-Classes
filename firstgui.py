import tkinter

from tkinter import *
o =Tk()
def printHello():
    l3=Label(o,text="Hello world")
    l3.pack()



o.title("Krupanidhi College")
o.geometry("500x500")
l1=Label(o,text="Welcome to Krupanidhi College")
l1.pack()
b1=Button(o,text="click me",command=printHello)
b1.pack()

b2=Button(o,text="quit",command=o.quit)
b2.pack()

b3=Button(o,text="destry",command=o.destroy)
b3.pack()

b4=Button(o,text="exit",command=exit)
b4.pack()
mainloop()