from shutil import move
from tkinter import *
from tkinter import messagebox
from random import randint, choice, shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def generate():
  letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
             'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
             'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
  numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
  symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


  password_letter = [choice(letters) for _ in range(randint(8, 10))]
  password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
  password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

  password_list = password_letter + password_symbols + password_numbers
  shuffle(password_list)

  password = "".join(password_list)

  password_text.insert(0,password)
  pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
  website=website_text.get()
  username=username_text.get()
  password=password_text.get()

  if website=="" or password =="" or username =="":
    messagebox.showinfo(title="oops", message="Do not left fields empty!")
  else:
    is_okay=messagebox.askokcancel(title=website, message=f"These are the details\n"
                                                        f"{username}\n{password}\n Is it okay?")
    if is_okay:
      with open("datafile.txt", "a") as newfile:
        newfile.write(f"{website} | {username} | {password}\n")
        website_text.delete(0, END)
        password_text.delete(0, END)




# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)


canvas = Canvas(height=200, width=200)
lock = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=lock)
canvas.grid(column=1,row=0)


website_label = Label(text="Website:")
website_label.grid(column=0, row=1)

website_text = Entry(width=35)
website_text.focus()
website_text.grid(column=1, row=1, columnspan=2)




username_label = Label(text="Email/Username:")
username_label.grid(column=0, row=2)

username_text = Entry(width=35)
username_text.insert(0,"anup.sakhare@gmail.com")
username_text.grid(column=1, row=2, columnspan=2)


password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

password_text = Entry(width=21)
password_text.grid(column=1, row=3)

password_btn = Button(text="Generate Password", width=10, command=generate)
password_btn.grid(column=2, row=3)

add_btn = Button(text="Add", width=32, command=save_password)
add_btn.grid(column=1, row=4, columnspan=2)











window.mainloop()