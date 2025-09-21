import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# Function to connect to the database
def connect_to_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",  # Your MySQL host (default: localhost)
            user="root",       # Your MySQL username
            password="12345",  # Your MySQL password
            database="taxi_booking"  # Database name
        )
        return connection
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None

# Function to handle customer registration
def register_customer():
    # Step 1: Collect input
    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    dob = dob_entry.get()
    phone = phone_entry.get()

    print(f"Customer Registration Data - Name: {name}, Email: {email}, Password: {password}, DOB: {dob}, Phone: {phone}")
 # Step 2: Validate input
    if not name or not email or not password or not phone or not dob:
        messagebox.showerror("Registration Failed", "All fields are required!")
    else:
        # Connect to the database and insert customer data
        connection = connect_to_db()
        if connection:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO customers (name, email, password, phone, dob)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, email, password, phone, dob))
            connection.commit()
            connection.close()
# Step 4: Provide feedback and navigate
            messagebox.showinfo("Registration Successful", f"Welcome, {name}! You registered as a Customer.")
            root.destroy()  # Close registration window
            open_login_page()  # Open login page

# Function to handle driver registration
def register_driver():
    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    phone = phone_entry.get()
    dob = dob_entry.get()
    license_number = license_number_entry.get() if "license_number_entry" in globals() else ""
    car_details = car_details_entry.get() if "car_details_entry" in globals() else ""

    print(f"Driver Registration Data - Name: {name}, Email: {email}, Password: {password}, DOB: {dob}, Phone: {phone},
          License Number: {license_number}, Car Details: {car_details}")

    if not name or not email or not password or not phone or not license_number or not car_details or not dob:
        messagebox.showerror("Registration Failed", "All fields are required!")
    else:
        # Connect to the database and insert driver data
        connection = connect_to_db()
        if connection:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO drivers (name, email, password, phone, license_number, car_details, dob)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (name, email, password, phone, license_number, car_details, dob))
            connection.commit()
            connection.close()

            messagebox.showinfo("Registration Successful", f"Welcome, {name}! You registered as a Driver.")
            root.destroy()  # Close registration window
            open_login_page()  # Open login page

# Function to open the login page
def open_login_page():
    login_root = tk.Tk()
    login_root.title("Login - Taxi Booking System")
    login_root.geometry("1024x768")
    login_root.configure(bg="#0d1b2a")
    tk.Label(login_root, text="Login Page (Replace with actual login code)", font=("Arial", 20), bg="#0d1b2a", fg="white").pack(pady=50)
    login_root.mainloop()

# Function to open the registration page
def open_registration_page():
    global name_entry, email_entry, password_entry, dob_entry, phone_entry, license_number_entry, car_details_entry

    role = role_combobox.get()

    # Clear existing widgets
    for widget in root.winfo_children():
        widget.destroy()

    header_label = tk.Label(root, text="Registration", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=20)

    # Common fields
    tk.Label(root, text="Full Name", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    name_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    name_entry.pack(pady=2)

    tk.Label(root, text="Date Of Birth", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    dob_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    dob_entry.pack(pady=2)

    tk.Label(root, text="Email", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    email_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    email_entry.pack(pady=2)

    tk.Label(root, text="Password", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    password_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat",
                              show="*")
    password_entry.pack(pady=2)

    tk.Label(root, text="Phone Number", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    phone_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    phone_entry.pack(pady=2)

    # Role-specific fields
    if role == "Driver":
        tk.Label(root, text="Driver License Number", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
        license_number_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white",
                                        relief="flat")
        license_number_entry.pack(pady=2)

        tk.Label(root, text="Car Details", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
        car_details_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white",
                                     relief="flat")
        car_details_entry.pack(pady=2)

        register_button = tk.Button(root, text="Register as Driver", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a",
                                    width=20, relief="flat", command=register_driver)
    else:
        register_button = tk.Button(root, text="Register as Customer", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a",  width=20, relief="flat", command=register_customer)

    register_button.pack(pady=10)

    # Back Button
    back_button = tk.Button(root, text="Back to Role Selection", font=("Arial", 16, "bold"), bg="#dbe2ef", fg="#0d1b2a", width=20,relief="flat", command=open_role_selection)
    back_button.pack(pady=20)

# Function to open role selection page
def open_role_selection():
    global role_combobox

    # Clear existing widgets
    for widget in root.winfo_children():
        widget.destroy()

    header_label = tk.Label(root, text="Taxi Booking System", font=("Arial", 35, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=40)

    tk.Label(root, text="Select Role", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=10)
    role_combobox = ttk.Combobox(root, font=("Arial", 14), values=["Customer", "Driver"], state="readonly", width=28)
    role_combobox.pack(pady=10)

    next_button = tk.Button(root, text="Next", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a", width=20, relief="flat",command=open_registration_page)
    next_button.pack(pady=30)

# Create main window for registration page
root = tk.Tk()
root.title("Registration - Taxi Booking System")
root.geometry("1024x768")
root.configure(bg="#0d1b2a")

open_role_selection()

root.mainloop()
