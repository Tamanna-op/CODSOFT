import tkinter as tk
from tkinter import messagebox

class Calculator:
    """A simple calculator application using Tkinter."""

    def __init__(self, root):
        """Initializes the calculator's UI and functionality."""
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Style the main window
        self.root.configure(bg='#2e2e2e')

        # The entry widget to display the current expression and result
        self.entry = tk.Entry(
            root,
            width=15,
            font=("Arial", 24),
            bd=0, # Remove the border
            relief="flat",
            bg='#4e4e4e',
            fg='white',
            justify="right",
            insertbackground='white' # Color of the cursor
        )
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)
        self.entry.insert(tk.END, "0") # Start with a 0

        # The expression string to be evaluated
        self.current_expression = ""

        # Define the button layout
        self.buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

        # Create and place the buttons on the grid
        self.create_buttons()

    def create_buttons(self):
        """Creates the grid of calculator buttons."""
        
        # Styles for different button types
        btn_style = {'font': ('Arial', 18), 'bd': 0, 'relief': 'flat', 'fg': 'white', 'padx': 20, 'pady': 20}
        num_btn_bg = '#5e5e5e'
        op_btn_bg = '#ff9f0a'
        eq_btn_bg = '#007bff'
        clear_btn_bg = '#d63447'

        for (text, row, col) in self.buttons:
            # Determine the button's background color
            if text in "0123456789.":
                bg_color = num_btn_bg
            elif text == '=':
                bg_color = eq_btn_bg
            else:
                bg_color = op_btn_bg
            
            # Create the button
            btn = tk.Button(self.root, text=text, bg=bg_color, **btn_style)
            
            # Assign the correct command
            if text == '=':
                btn.configure(command=self.calculate)
            else:
                btn.configure(command=lambda char=text: self.on_button_click(char))
                
            # Place the button on the grid
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        # Add a clear button
        tk.Button(
            self.root,
            text="CLEAR",
            bg=clear_btn_bg,
            **btn_style,
            command=self.clear_entry
        ).grid(row=5, column=0, columnspan=2, sticky="nsew", padx=2, pady=2)
        
        # Add a backspace button
        tk.Button(
            self.root,
            text="Delete",
            bg=num_btn_bg,
            **btn_style,
            command=self.backspace
        ).grid(row=5, column=2, columnspan=2, sticky="nsew", padx=2, pady=2)

        # Configure row and column weights to make the grid expandable
        for i in range(6): # Rows 0 to 5
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(4): # Columns 0 to 3
            self.root.grid_columnconfigure(i, weight=1)

    def on_button_click(self, char):
        """Appends the clicked character to the expression."""
        # If the display shows "0", clear it before adding the new number
        if self.entry.get() == "0":
            self.clear_entry()
        
        self.current_expression += str(char)
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.current_expression)

    def calculate(self):
        """Evaluates the expression and displays the result."""
        try:
            # Use a safer way to evaluate the expression
            result = str(eval(self.current_expression))
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, result)
            self.current_expression = result
        except (SyntaxError, ZeroDivisionError, TypeError):
            messagebox.showerror("Error", "Invalid Expression")
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")
            self.current_expression = ""
            
    def clear_entry(self):
        """Clears the current expression and the display."""
        self.current_expression = ""
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, "0")

    def backspace(self):
        """Removes the last character from the expression."""
        self.current_expression = self.current_expression[:-1]
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.current_expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()