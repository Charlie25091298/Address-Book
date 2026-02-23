import tkinter
import tkinter.messagebox

screen = tkinter.Tk()
screen.geometry("600x600")
screen.title("Address Book")

addresses = {}
def add():
    name = nameEntry.get()
    address = addressEntry.get()
    mobile = mobileEntry.get()
    email = emailEntry.get()
    birthday = birthdayEntry.get()
    addresses[name] = [address,mobile,email,birthday]
    update()
    

def update():
    listBox.delete(0,tkinter.END)
    for key in addresses.keys() :
        listBox.insert(tkinter.END,key)

def show(event):
    index = listBox.curselection()
    name = listBox.get(index)
    information = addresses.get(name)
    informationMessage = f"Name: {name}\n Address: {information[0]}\n Mobile: {information[1]}\n Email: {information[2]}\n Birthday: {information[3]}"
    tkinter.messagebox.showinfo("Contact Information",informationMessage)


addressbookTitle = tkinter.Label(screen,text="My Address Book")
openButton = tkinter.Button(screen,text="Open")
nameText = tkinter.Label(screen,text="Name:")
addressText = tkinter.Label(screen,text="Address:")
mobileText = tkinter.Label(screen,text="Mobile Number:")
emailText = tkinter.Label(screen,text="Email:")
birthdayText = tkinter.Label(screen,text="Birthday:")
editButton = tkinter.Button(screen,text="Edit")
deleteButton = tkinter.Button(screen,text="Delete")
updateButton = tkinter.Button(screen,text="Update/Add",command=add)
saveButton = tkinter.Button(screen,text="Save",padx=50,bg="green")
nameEntry = tkinter.Entry(screen)
addressEntry = tkinter.Entry(screen)
mobileEntry = tkinter.Entry(screen)
emailEntry = tkinter.Entry(screen)
birthdayEntry = tkinter.Entry(screen)
listBox = tkinter.Listbox(screen,width=30,height=30)

listBox.bind("<<ListboxSelect>>",show)

addressbookTitle.place(x=250,y=10)
openButton.place(x=350,y=10)
nameText.place(x=400,y=100)
addressText.place(x=400,y=175)
mobileText.place(x=360,y=250)
emailText.place(x=400,y=325)
birthdayText.place(x=400,y=400)
editButton.place(x=100,y=550)
deleteButton.place(x=150,y=550)
updateButton.place(x=550,y=550)
saveButton.place(x=300,y=575)
nameEntry.place(x=450,y=100)
addressEntry.place(x=450,y=175)
mobileEntry.place(x=450,y=250)
emailEntry.place(x=450,y=325)
birthdayEntry.place(x=450,y=400)
listBox.place(x=50,y=100,width=250,height=300)


screen.mainloop()