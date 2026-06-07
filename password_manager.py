from tkinter import *
from tkinter import messagebox
import pyperclip

window = Tk()
window.title("Password Manager")
window.config(padx=40, pady=40, bg="white")


# Set Up
canvas = Canvas(height=200, width=200, background="white", highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(column=1, row=0, pady=20)



# Password Generator

def generate():
    import random
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)


    password = "".join(password_list)
    password_input.insert(0, password)
    pyperclip.copy(password)



def save_info():
    user_email = email_input.get()
    user_password = password_input.get()
    user_website = website_input.get()



    if not user_email or not user_password or not user_website:
        messagebox.showerror("Error", "Please fill all fields")
        return

    else:
        with open("data", "a") as file:
            file.write(f"{user_website} | {user_email} | {user_password}")
            is_ok = messagebox.askokcancel(title=user_website,
                                           message=f"These are the detail entered: \nEmail: {user_email}\nPassword: {user_password}\nPassword: {user_password}")
            email_input.delete(0, END)
            password_input.delete(0, END)
            website_input.delete(0, END)











website = Label(text="Website", bg="white")
website.grid(column=0, row=1, sticky="w")

website_input = Entry(width=35)
website_input.grid(column=1, row=1, sticky="w", pady=5)
website_input.focus()


email_username = Label(text="Email/Username", bg="white")
email_username.grid(column=0, row=2, sticky="w")

email_input = Entry(width=35)
email_input.grid(column=1, row=2, sticky="w", pady=5)


password_label = Label(text="Password", bg="white")
password_label.grid(column=0, row=3, sticky="w")

password_frame = Frame(bg="white")
password_frame.grid(column=1, row=3, sticky="w", pady=5)

password_input = Entry(password_frame, width=21)
password_input.grid(column=0, row=0, padx=(0, 5))

gen_button = Button(password_frame,text="Generate Password", width=14, command=generate)
gen_button.grid(column=1, row=0)

add_button = Button(text="Add", width=36, command=save_info)
add_button.grid(column=1, row=4, pady=5, sticky=W)
