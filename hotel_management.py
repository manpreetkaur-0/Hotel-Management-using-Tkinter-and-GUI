import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Database connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="hotel_management"
    )

# Functions for database operations
def add_guest(name, check_in, check_out, room_number):
    db = connect_db()
    cursor = db.cursor()
    sql = "INSERT INTO guests (name, check_in, check_out, room_number) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (name, check_in, check_out, room_number))
    db.commit()
    db.close()
    messagebox.showinfo("Success", "Guest added successfully!")

def view_guests():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM guests")
    rows = cursor.fetchall()
    db.close()
    return rows

def delete_guest(guest_id):
    db = connect_db()
    cursor = db.cursor()
    sql = "DELETE FROM guests WHERE id = %s"
    cursor.execute(sql, (guest_id,))
    db.commit()
    db.close()
    messagebox.showinfo("Success", "Guest deleted successfully!")

# GUI Setup
class HotelManagementApp:
    def __init__(self, master):
        self.master = master
        master.title("Hotel Management System")

        self.name_label = tk.Label(master, text="Guest Name")
        self.name_label.pack()
        self.name_entry = tk.Entry(master)
        self.name_entry.pack()

        self.check_in_label = tk.Label(master, text="Check-in Date (YYYY-MM-DD)")
        self.check_in_label.pack()
        self.check_in_entry = tk.Entry(master)
        self.check_in_entry.pack()

        self.check_out_label = tk.Label(master, text="Check-out Date (YYYY-MM-DD)")
        self.check_out_label.pack()
        self.check_out_entry = tk.Entry(master)
        self.check_out_entry.pack()

        self.room_number_label = tk.Label(master, text="Room Number")
        self.room_number_label.pack()
        self.room_number_entry = tk.Entry(master)
        self.room_number_entry.pack()

        self.add_button = tk.Button(master, text="Add Guest", command=self.add_guest)
        self.add_button.pack()

        self.view_button = tk.Button(master, text="View Guests", command=self.view_guests)
        self.view_button.pack()

        self.delete_button = tk.Button(master, text="Delete Guest", command=self.delete_guest)
        self.delete_button.pack()

        self.guest_listbox = tk.Listbox(master)
        self.guest_listbox.pack()

    def add_guest(self):
        name = self.name_entry.get()
        check_in = self.check_in_entry.get()
        check_out = self.check_out_entry.get()
        room_number = self.room_number_entry.get()

        add_guest(name, check_in, check_out, room_number)

    def view_guests(self):
        guests = view_guests()
        self.guest_listbox.delete(0, tk.END)  # Clear the listbox
        for guest in guests:
            self.guest_listbox.insert(tk.END, guest)

    def delete_guest(self):
        selected_guest = self.guest_listbox.curselection()
        if selected_guest:
            guest_id = self.guest_listbox.get(selected_guest)[0]  # Get the ID
            delete_guest(guest_id)
            self.view_guests()  # Refresh the guest list

if __name__ == "__main__":
    root = tk.Tk()
    app = HotelManagementApp(root)
    root.mainloop()
