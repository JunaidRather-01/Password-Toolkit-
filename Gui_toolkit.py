# Gui_toolkit.py
import sys
import os
sys.path.append(os.getcwd())  # Ensure Python sees all modules

import tkinter as tk
from tkinter import messagebox, scrolledtext

# Import your existing modules
from dictionary_generator import generate_dictionary, save_wordlist
from strength_analyzer import calculate_entropy, strength_rating
from hash_module import generate_sha256, generate_sha512_shadow
from attack_simulator import dictionary_attack_sha256, brute_force_sha256
from report_generator import generate_report

# ---------- Main Window ----------
root = tk.Tk()
root.title("Password Security Toolkit")
root.geometry("700x600")

header = tk.Label(root, text="Password Security Toolkit", font=("Arial", 18))
header.pack(pady=20)

# ---------- Module Functions ----------

# 1️⃣ Generate Dictionary
def generate_dictionary_gui():
    dict_win = tk.Toplevel(root)
    dict_win.title("Generate Dictionary")
    dict_win.geometry("400x300")

    tk.Label(dict_win, text="Enter base words (comma separated):").pack()
    base_words_entry = tk.Entry(dict_win, width=40)
    base_words_entry.pack(pady=5)

    tk.Label(dict_win, text="Enter years (comma separated):").pack()
    years_entry = tk.Entry(dict_win, width=40)
    years_entry.pack(pady=5)

    tk.Label(dict_win, text="Enter numbers (comma separated):").pack()
    numbers_entry = tk.Entry(dict_win, width=40)
    numbers_entry.pack(pady=5)

    def run_dictionary():
        base_words = base_words_entry.get().split(",")
        years = years_entry.get().split(",")
        numbers = numbers_entry.get().split(",")
        wordlist = generate_dictionary(base_words, years, numbers)
        save_wordlist(wordlist)
        messagebox.showinfo("Success", "Wordlist generated and saved as wordlist.txt")

    tk.Button(dict_win, text="Generate", command=run_dictionary).pack(pady=20)

# 2️⃣ Analyze Password Strength
def analyze_strength_gui():
    strength_win = tk.Toplevel(root)
    strength_win.title("Password Strength Analyzer")
    strength_win.geometry("400x250")

    tk.Label(strength_win, text="Enter password:").pack()
    pwd_entry = tk.Entry(strength_win, width=30, show="*")
    pwd_entry.pack(pady=5)

    def run_strength():
        password = pwd_entry.get()
        entropy = calculate_entropy(password)
        rating = strength_rating(entropy)
        messagebox.showinfo("Password Strength", f"Entropy: {entropy} bits\nStrength: {rating}")

    tk.Button(strength_win, text="Analyze", command=run_strength).pack(pady=20)

# 3️⃣ Generate SHA256 / SHA512 Shadow Hash
def generate_hash_gui():
    hash_win = tk.Toplevel(root)
    hash_win.title("Hash Generator")
    hash_win.geometry("400x250")

    tk.Label(hash_win, text="Enter password:").pack()
    pwd_entry = tk.Entry(hash_win, width=30, show="*")
    pwd_entry.pack(pady=5)

    output_box = scrolledtext.ScrolledText(hash_win, width=45, height=5)
    output_box.pack(pady=10)

    def run_hash():
        password = pwd_entry.get()
        sha256_hash = generate_sha256(password)
        sha512_hash = generate_sha512_shadow(password)
        output_box.delete(1.0, tk.END)
        output_box.insert(tk.END, f"SHA256: {sha256_hash}\nSHA512 Shadow: {sha512_hash}")

    tk.Button(hash_win, text="Generate Hashes", command=run_hash).pack(pady=5)

# 4️⃣ Dictionary Attack (SHA256)
def dictionary_attack_gui():
    attack_win = tk.Toplevel(root)
    attack_win.title("Dictionary Attack Simulation")
    attack_win.geometry("400x250")

    tk.Label(attack_win, text="Enter SHA256 hash:").pack()
    hash_entry = tk.Entry(attack_win, width=50)
    hash_entry.pack(pady=5)

    def run_attack():
        try:
            with open("wordlist.txt", "r") as f:
                wordlist = f.read().splitlines()
        except FileNotFoundError:
            messagebox.showerror("Error", "wordlist.txt not found! Generate dictionary first.")
            return

        hash_value = hash_entry.get()
        result, time_taken = dictionary_attack_sha256(hash_value, wordlist)
        if result:
            messagebox.showinfo("Success", f"Password found: {result}\nTime taken: {time_taken} sec")
        else:
            messagebox.showinfo("Result", "Password not found in dictionary.")

    tk.Button(attack_win, text="Run Dictionary Attack", command=run_attack).pack(pady=20)

# 5️⃣ Brute Force Attack (SHA256)
def brute_force_attack_gui():
    brute_win = tk.Toplevel(root)
    brute_win.title("Brute Force Simulation")
    brute_win.geometry("400x250")

    tk.Label(brute_win, text="Enter SHA256 hash:").pack()
    hash_entry = tk.Entry(brute_win, width=50)
    hash_entry.pack(pady=5)

    def run_brute():
        hash_value = hash_entry.get()
        result, time_taken = brute_force_sha256(hash_value)
        if result:
            messagebox.showinfo("Success", f"Password found: {result}\nTime taken: {time_taken} sec")
        else:
            messagebox.showinfo("Result", "Password not found (try smaller length).")

    tk.Button(brute_win, text="Run Brute Force Attack", command=run_brute).pack(pady=20)

# 6️⃣ Generate Audit Report
def generate_report_gui():
    try:
        generate_report()
        messagebox.showinfo("Success", "Audit report generated as audit_report.txt")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate report:\n{str(e)}")

# ---------- Buttons ----------
btn1 = tk.Button(root, text="Generate Dictionary", width=30, command=generate_dictionary_gui)
btn1.pack(pady=5)

btn2 = tk.Button(root, text="Analyze Password Strength", width=30, command=analyze_strength_gui)
btn2.pack(pady=5)

btn3 = tk.Button(root, text="Generate SHA256 / SHA512 Hash", width=30, command=generate_hash_gui)
btn3.pack(pady=5)

btn4 = tk.Button(root, text="Dictionary Attack Simulation", width=30, command=dictionary_attack_gui)
btn4.pack(pady=5)

btn5 = tk.Button(root, text="Brute Force Attack Simulation", width=30, command=brute_force_attack_gui)
btn5.pack(pady=5)

btn6 = tk.Button(root, text="Generate Audit Report", width=30, command=generate_report_gui)
btn6.pack(pady=5)

btn7 = tk.Button(root, text="Exit", width=30, command=root.destroy)
btn7.pack(pady=20)

# ---------- Run GUI ----------
root.mainloop()