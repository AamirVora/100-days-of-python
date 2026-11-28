from random import randint
from tkinter import messagebox
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

#Password Generator Project
import random

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [random.choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [random.choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [random.choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)

    password = "".join(password_list)

    print(f"Your password is: {password}")

    entry_3.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():

    email = entry_2.get().lower()
    password = entry_3.get().lower()
    website = entry_1.get().lower()
    new_data = {
        website:{
            "email": email,
            "password": password,
        }
     }


    if website == "" or  password == "":
        messagebox.showerror("Error", f"Please enter a Website and Password")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)

        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)

        else:
            data.update(new_data)

            with open("data.json", "w") as data_file:
                json.dump(data, data_file, indent=4)

        finally:
            entry_1.delete(0, "end")
            entry_3.delete(0, "end")


# ---------------------------- Search -------------------------------- #

def search():
    website = entry_1.get().lower()

    if website == "":
        messagebox.showerror("Error", f"Please enter a Website name for search")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            messagebox.showerror("Error", f"No file was found")
        else:
            if website in data:
                messagebox.showinfo("Found it", f" Email - {data[website]['email']},\n Passowrd - {data[website]['password']}")
            else:
                messagebox.showerror("Error", f"Website \"{website}\" does not exist")



# ---------------------------- UI SETUP ------------------------------- #
from tkinter import *

tk = Tk()
tk.title("Password Manager")
tk.config(padx=20, pady=20)

photo_image = PhotoImage(file="logo.png")

canvas = Canvas(width=200, height=200)
canvas.create_image(100, 100, image=photo_image)
canvas.grid(row=0, column=1)

label_1 = Label(text="Website:")
label_2 = Label(text="Email/Username:")
label_3 = Label(text="Password:")

label_1.grid(row=1, column=0)
label_2.grid(row=2, column=0)
label_3.grid(row=3, column=0)

entry_1 = Entry(width=35)
entry_2 = Entry(width=35)
entry_3 = Entry(width=21)

entry_1.grid(row=1, column=1, columnspan=2)
entry_2.grid(row=2, column=1, columnspan=2)
entry_3.grid(row=3, column=1)

button_1 = Button(text="Generate Password", command=generate_password)
button_2 = Button(text="Add", width=36, command=save)
button_3 = Button(text="Search", command=search)

button_1.grid(row=3, column=2)
button_2.grid(row=4, column=1, columnspan=2)
button_3.grid(row=1, column=3, columnspan=2)

tk.mainloop()
