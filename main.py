import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import random

class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("400x320")
        self.root.resizable(False, False)
        
        # Game Variables
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        
        # --- UI Layout ---
        # Title Label
        lbl_title = ttk.Label(root, text="Guess the Number! (1 - 100)", font=("Arial", 14, "bold"))
        lbl_title.pack(pady=15)
        
        # Input Frame
        frame_input = ttk.Frame(root, padding=10)
        frame_input.pack(pady=10)
        
        self.entry_guess = ttk.Entry(frame_input, width=10, font=("Arial", 14), justify="center")
        self.entry_guess.grid(row=0, column=0, padx=5)
        self.entry_guess.bind("<Return>", lambda event: self.check_guess())  # Allows pressing Enter key
        
        btn_guess = ttk.Button(frame_input, text="Guess", command=self.check_guess)
        btn_guess.grid(row=0, column=1, padx=5)
        
        # Feedback Display Message
        self.lbl_feedback = ttk.Label(root, text="Enter a number to start playing!", font=("Arial", 11), foreground="gray")
        self.lbl_feedback.pack(pady=15)
        
        # Attempts Tracker Label
        self.lbl_attempts = ttk.Label(root, text="Attempts: 0", font=("Arial", 10, "italic"))
        self.lbl_attempts.pack(pady=5)
        
        # Reset Game Button
        self.btn_reset = ttk.Button(root, text="Play Again", command=self.reset_game, state="disabled")
        self.btn_reset.pack(pady=10)

    def check_guess(self):
        try:
            user_guess = int(self.entry_guess.get())
            
            if user_guess < 1 or user_guess > 100:
                messagebox.showwarning("Out of Range", "Please enter a integer between 1 and 100.")
                return
                
            self.attempts += 1
            self.lbl_attempts.config(text=f"Attempts: {self.attempts}")
            
            if user_guess < self.secret_number:
                self.lbl_feedback.config(text="📉 Too Low! Try a higher number.", foreground="blue")
            elif user_guess > self.secret_number:
                self.lbl_feedback.config(text="📈 Too High! Try a lower number.", foreground="red")
            else:
                self.lbl_feedback.config(text=f"🎉 Correct! You guessed it in {self.attempts} attempts!", foreground="green")
                messagebox.showinfo("Winner!", f"Congratulations! The secret number was {self.secret_number}.")
                self.btn_reset.config(state="normal")
                self.entry_guess.config(state="disabled")
        
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer.")
            
        self.entry_guess.delete(0, tk.END)

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.lbl_attempts.config(text="Attempts: 0")
        self.lbl_feedback.config(text="New game started! Enter a number.", foreground="gray")
        self.entry_guess.config(state="normal")
        self.btn_reset.config(state="disabled")

if __name__ == "__main__":
    window = tk.Tk()
    app = GuessingGame(window)
    window.mainloop()
