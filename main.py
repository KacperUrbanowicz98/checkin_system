import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime
import os

#Main window with title and window size 400x300
window = tk.Tk()
window.title("Logowanie Operatora")
window.geometry("400x300")


#New window after correct sign in. Display HRID on the top of window
def open_scanner_window(hrid):
    scanner_window = tk.Tk()
    scanner_window.title("Skaner numerów seryjnych")
    scanner_window.geometry("400x300")

    label_operator = tk.Label(scanner_window, text=f"Zalogowany Operator: {hrid} ")
    label_operator.pack()

    label_serial = tk.Label(scanner_window, text="Zeskanuj numer seryjny: ")
    label_serial.pack()

    entry_serial = tk.Entry(scanner_window)
    entry_serial.pack()
    entry_serial.focus()

    def save_to_csv(event):
        serial_number = entry_serial.get()

        if not serial_number:
            messagebox.showwarning("Błąd", "Należy wprowadzić numer seryjny")
        else:
            now = datetime.now()
            formated_date = now.strftime("%d-%m-%Y %H:%M:%S")

            file_checker = os.path.exists("scans.csv")

            with open("scans.csv", "a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)

                if not file_checker:
                    writer.writerow(["Data i godzina", "HRID", "Numer seryjny"])

                writer.writerow([formated_date, hrid, serial_number])

            messagebox.showinfo("Sukces", f"Zapisano: {serial_number}")
            entry_serial.delete(0, tk.END)


    entry_serial.bind("<Return>", save_to_csv)
    scanner_window.mainloop()

#Capture HRID from the field and check if it is empty
def login():
    hrid = entry_hrid.get()
    if not hrid:
        messagebox.showwarning("Błąd", "Pole nie może być puste!")
    else:
        window.destroy()
        open_scanner_window(hrid)


#Creating a label for a text input field
label_hrid = tk.Label(window, text="Wprowadź numer HRID: ")
label_hrid.pack()

#Creating a text field for HRID
entry_hrid = tk.Entry(window)
entry_hrid.pack()
entry_hrid.focus()  # To ustawi focus na polu Entry

#Creating a button
button_login = tk.Button(window, text="Zaloguj się", command=login)
button_login.pack()

window.mainloop()