# Kirill Kaminskyi M16P1.py 12/07/2026

#used the M3P3 to complete the assigment

import tkinter as tk
root = tk.Tk()

root.title("Split Amount Between Three Friends")
root.geometry("400x250")
label = tk.Label(root, text = "Enter the total amount earned:")
label.pack()

amount_entry = tk.Entry(root)
amount_entry.pack()

result_label = tk.Label(root, text = "")
result_label.pack()

# Calculates each friend's share and saves the results to a file.
def calculate_share():
    amount_earned = float(amount_entry.get())
    each_receives = amount_earned / 3
    result_label.config(text = f"Each friend receives: ${each_receives:,.2f}")
    with open("results.txt", "a") as file:
        file.write(f"Total earned: ${amount_earned:.2f}, Each friend receives: ${each_receives:.2f}\n")

calculate_button = tk.Button(root, text = "Calculate", command = calculate_share)
calculate_button.pack()

root.mainloop()