from tkinter import *

a=Tk()
a.title("Signup form")

a.geometry("900x700")

def submit():
    print("connecting to the database.......")


a.config(bg="#668381")

l1=Label(a,text="Welcome to Krupanidhi college",bg="#668381",fg="white",font="Times 30 bold").place(x=200,y=30)

l2=Label(text="First Name :",font="Elephant 12 bold",bg="#668381",fg="white").place(x=150,y=150)

e1=Entry(a,font="times 10 bold",width=30).place(x=250,y=150)

l3=Label(text="Last Name :",font="Elephant 12 bold",bg="#668381",fg="white").place(x=150,y=200)

e2=Entry(a,font="times 10 bold",width=30).place(x=250,y=200)

l4=Label(text="Email :",font="Elephant 12 bold",bg="#668381",fg="white").place(x=150,y=250)

e3=Entry(a,font="times 10 bold",width=30).place(x=250,y=250)

l5=Label(text="Password :",font="Elephant 12 bold",bg="#668381",fg="white").place(x=150,y=300)

e4=Entry(a,font="times 10 bold",show="*",width=30).place(x=250,y=300)

b1=Button(a,text="submit",font="Elephant 10 bold",fg="white",bg="black",command=submit).place(x=270,y=350)
b2=Button(a,text="exit",font="Elephant 10 bold",fg="white",bg="black",command=exit).place(x=350,y=350)




a.mainloop()