from tkinter import * 

ms=Tk()
ms.title("waleed")
ms.geometry("500x500")

def Login():
    if n1.get()=="admin" :
        m1.config(text="Login Successful")
    else:
        m1.config(text="Invalid Credentials")


name= Label(ms, text='Username')
name.pack( padx=80, pady=5)
n1=Entry(ms)
n1.pack()

name= Label(ms ,text='Password ' )
name.pack(padx=80,pady=5)
e1=Entry(ms,show="*") 
e1.pack()

m1=Label(ms,text="")
m1.pack()


Button(ms, text="Login", command=Login).pack()
ms.mainloop()