import random as rm
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# Character pools for password generation
letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
symbols = list("!@#$%^&*()_+-=[]{}|;:,.<>/?")
numbers = list("1234567890")

def generate_password():
    """Generates a password based on user input and displays it."""
    try:
        # Get the desired password length from the input field
        total_length = int(length_entry.get())

        # Validate that the password length is at least 4
        if total_length < 4:
            messagebox.showerror("Invalid Input", "Password must be at least 4 characters long.")
            return

        # Determine the number of letters, symbols, and numbers
        n_letter = total_length // 2
        remaining = total_length - n_letter
        n_symbol = remaining // 2
        n_number = remaining - n_symbol

        # Create a list of characters based on the calculated counts
        password_chars = (
            [rm.choice(letters) for _ in range(n_letter)] +
            [rm.choice(symbols) for _ in range(n_symbol)] +
            [rm.choice(numbers) for _ in range(n_number)]
        )

        # Shuffle the list to randomize the character order
        rm.shuffle(password_chars)
        # Join the characters into a single string
        password = ''.join(password_chars)
        
        # Display the generated password in the UI
        password_var.set(password)
    except ValueError:
        # Handle cases where the user enters non-numeric input
        messagebox.showerror("Invalid Input", "Please enter a valid number.")


# Create the main application window
root = tk.Tk()
root.title("🛡️ Secure Password Generator")
root.geometry("430x500")
root.resizable(0,0)
root.config(bg="#123456") 
root.config(padx=10,pady=10)

# Apply a modern style to the widgets
style = ttk.Style(root)
style.theme_use("clam")
style.configure("TLabel", font=("Segoe UI", 12), background="#8ef5f8", foreground="black")
style.configure("TButton", font=("Segoe UI", 12, "bold"), padding=10, background="#00b3ff", foreground="white")
style.map("TButton", background=[('active', '#0056b3')])
style.configure("TEntry", font=("Segoe UI", 12), fieldbackground="white", foreground="#333333")

# Main Title for the application
title = ttk.Label(root, text="🛡️ Strong Password Generator", font=("Segoe UI", 18, "bold"))
title.grid(row=0, column=0, columnspan=2, pady=(20, 20), sticky="nsew")

# Label and input box for the password length
length_label = tk.Label(root, text="Password Length:",bg='#8ef5f8',fg='black',font=('calibri',17,'bold'))
length_label.grid(row=1, column=0, padx=(20, 10), pady=10, sticky="e")

length_entry = tk.Entry(root, width=20, bg="#72C7BD",fg='black',borderwidth=5,font=('calibri',10,'bold'))
length_entry.grid(row=1, column=1, padx=(10, 20), pady=5, sticky="w")

# Button to trigger password generation
generate_button = tk.Button(root, text="Generate Password" , font=('calibri',17,'bold') ,command=generate_password,borderwidth=10,bg="#38AC48",fg='black')
generate_button.grid(row=2, column=0, columnspan=2, pady=20,ipadx=3,ipady=3)

# A variable to hold the generated password string
password_var = tk.StringVar()
# Label to display the generated password
password_display = ttk.Label(root, textvariable=password_var, font=("Courier New", 16, "bold"), foreground="#28a745", relief="solid", padding="10", anchor="center")
password_display.grid(row=3, column=0, columnspan=2, pady=(10, 20), padx=20, sticky="ew")


# Start the application's main loop
root.mainloop()