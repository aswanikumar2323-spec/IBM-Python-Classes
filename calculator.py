from tkinter import *

a=Tk()

a.title("calculator")
a.geometry("800x800")

a.config(bg="#3F7A7A")


def add():
    num1=int(a1.get())
    num2=int(a2.get())

    result=num1+num2
    outputtext.delete(1.0,END)
    outputtext.insert(END,f"Additon Result={result}")

def sub():
    num1=float(a1.get())
    num2=float(a2.get())

    result=num1-num2
    outputtext.delete(1.0,END)
    outputtext.insert(END,f"Subtraction Result={result}")

def mul():
    num1=int(a1.get())
    num2=int(a2.get())

    result=num1*num2
    outputtext.delete(1.0,END)
    outputtext.insert(END,f"Multiplication Result={result}")


def div():
    num1=int(a1.get())
    num2=int(a2.get())

    if(num2==0):
        outputtext.delete(1.0,END)
        outputtext.insert("Divison by zero error")
    else:
        result=num1/num2
        outputtext.delete(1.0,END)
        outputtext.insert(END,f"Divison Result={result}")
    

    
def mod():
    num1=int(a1.get())
    num2=int(a2.get())

    result=num1%num2
    outputtext.delete(1.0,END)
    outputtext.insert(END,f"Modulas Result={result}")
def powe():
    num1=int(a1.get())
    num2=int(a2.get())

    result=num1**num2
    outputtext.delete(1.0,END)
    outputtext.insert(END,f"Power Result={result}")


a1=StringVar()
a2=StringVar()

l= Label(text="Welcome to calculator",font="times 20 bold",fg="white",bg="#3F7A7A").place(x=100,y=30)

l1= Label(text="Enter your first number",font="times 12 bold",fg="white",bg="#3F7A7A").place(x=100,y=150)

e1=Entry(a,font="times 10 bold",width=30,textvariable=a1).place(x=300,y=150)

l2= Label(text="Enter your first number",font="times 12 bold",fg="white",bg="#3F7A7A").place(x=100,y=200)

e2=Entry(a,font="times 10 bold",width=30,textvariable=a2).place(x=300,y=200)




outputtext=Text(a,height=10,width=20)
outputtext.place(x=100,y=250)

b1=Button(a,text="+",font="elepahant 10 bold",width=3,height=2,command=add).place(x=300,y=250)
b2=Button(a,text="-",font="elepahant 10 bold",width=3,height=2,command=sub).place(x=350,y=250)
b3=Button(a,text="*",font="elepahant 10 bold",width=3,height=2,command=mul).place(x=400,y=250)
b4=Button(a,text="/",font="elepahant 10 bold",width=3,height=2,command=div).place(x=300,y=300)
b5=Button(a,text="%",font="elepahant 10 bold",width=3,height=2,command=mod).place(x=350,y=300)
b6=Button(a,text="**",font="elepahant 10 bold",width=3,height=2,command=powe).place(x=400,y=300)
b7=Button(a,text="Exit",font="elepahant 10 bold",width=4,height=2,command=exit).place(x=345,y=350)

a.mainloop()