import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime
import subprocess
import sys

 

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
    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    dob = dob_entry.get()
    phone = phone_entry.get()

    print(f"Customer Registration Data - Name: {name}, Email: {email}, Password: {password}, DOB: {dob}, Phone: {phone}")

    if not name or not email or not password or not phone or not dob:
        messagebox.showerror("Registration Failed", "All fields are required!")
    else:
        try:
            # Convert dob to the correct format
            dob = datetime.strptime(dob, "%d/%m/%Y").strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Registration Failed", "Invalid date format. Please use DD/MM/YYYY.")
            return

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

            messagebox.showinfo("Registration Successful", f"Welcome, {name}! You registered as a Customer.")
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

    print(f"Driver Registration Data - Name: {name}, Email: {email}, Password: {password}, DOB: {dob}, Phone: {phone}, License Number: {license_number},Car Details: {car_details}")

    if not name or not email or not password or not phone or not license_number or not car_details or not dob:
        messagebox.showerror("Registration Failed", "All fields are required!")
    else:
        try:
            # Convert dob to the correct format
            dob = datetime.strptime(dob, "%d/%m/%Y").strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Registration Failed", "Invalid date format. Please use DD/MM/YYYY.")
            return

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
            open_login_page()  # Open login page



def validate_login():
    email = email_entry.get()
    password = password_entry.get()
    role = role_combobox.get()
    print(email)
    
    if not email or not password or not role:
        messagebox.showerror("Login Failed", "All fields are required!")
        return
    else:
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user = "root",
                password = "12345",
                database = "taxi_booking"
            )
            cursor = conn.cursor()
            if role=="Customer":
                #check customer table
                customer_query = """SELECT * FROM customers WHERE email = %s AND password = %s"""
                cursor.execute(customer_query, (email, password))
                customer_result = cursor.fetchone()
                print(customer_result )
                if customer_result:
                    global_email = email
                    # from dashbaord_costumer import open_dashboard_page
                    open_customer(global_email)
                    messagebox.showinfo("Login Successful", f"welcome {global_email}")
                    return

            # Check Driver Table
            if role=="Driver":
                driver_query = """SELECT * FROM drivers WHERE email = %s AND password = %s"""
                cursor.execute(driver_query, (email, password))
                driver_result = cursor.fetchone()
                if driver_result:
                    print(f"{driver_result} driver in main")
                    global_email = email
                    print(f"{global_email} driver in main")
                    
                    open_driver(global_email)
                    messagebox.showinfo("Login Successful", f"Welcome, {global_email}")
                    return
            if role=="Admin":
                # Check Admin Table
                admin_query = """SELECT * FROM Admin WHERE email = %s AND password = %s"""
                cursor.execute(admin_query, (email, password))
                admin_result = cursor.fetchone()
                if admin_result:
                    global_email = email
                    messagebox.showinfo("Login Successful", f"Welcome, {global_email}")
                    open_admin(global_email)
                    return
        
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")

        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

def open_customer(global_email):
    print(f" In main {global_email}")
        # Destroy the current main window
    root.destroy()
    subprocess.Popen(["python","dashboard_costumer.py",global_email])
    
def open_driver(global_email):
    print(f" In main {global_email} open driver")
        # Destroy the current main window
    root.destroy()
    subprocess.Popen(["python","driver_dashboard.py",global_email])

    
def open_admin(global_email):
    print(f" In main {global_email} admin ")
    root.destroy()
    subprocess.Popen(["python","admin.py",global_email])


# Function to toggle password visibility
def toggle_password():
    if password_entry.cget('show') == '*':
        password_entry.config(show="")
        show_password_button.config(text="Hide Password")
    else:
        password_entry.config(show="*")
        show_password_button.config(text="Show Password")

# Function to open the login page
def open_login_page():
    for widget in root.winfo_children():
        widget.destroy()

    header_label = tk.Label(root, text="Taxi Booking System", font=("Arial", 35, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=35)

    sub_header_label = tk.Label(root, text="Login", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="White")
    sub_header_label.pack(pady=20)

    tk.Label(root, text="Email Address", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    global email_entry
    email_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    email_entry.pack(pady=10)

    tk.Label(root, text="Password", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    global password_entry
    password_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat", show="*")
    password_entry.pack(pady=10)

    tk.Label(root, text="Role", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    global role_combobox
    role_combobox = ttk.Combobox(root, font=("Arial", 14), width=30, values=["Admin", "Driver", "Customer"], state="readonly")
    role_combobox.pack(pady=10)
    role_combobox.current(0)  # Default to "Admin"

    global show_password_button
    show_password_button = tk.Button(root, text="Show Password", font=("Arial", 12, "bold"), bg="#f0a500", fg="#0d1b2a", relief="flat", command=toggle_password)
    show_password_button.pack(pady=5)

    remember_var = tk.IntVar()
    remember_me_checkbox = tk.Checkbutton(root, text="Remember me", variable=remember_var, font=("Arial", 12), bg="#0d1b2a", fg="#dbe2ef", activebackground="#0d1b2a",
                                          activeforeground="#dbe2ef", selectcolor="#1b263b")
    remember_me_checkbox.pack()

    login_button = tk.Button(root, text="Login", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a", width=20, relief="flat", command=validate_login)
    login_button.pack(pady=30)

    register_label = tk.Label(root, text=" Create an Account ?", font=("Arial", 12), bg="#0d1b2a", fg="#f0a500", cursor="hand2")
    register_label.pack(pady=20)
    register_label.bind("<Button-1>", lambda event: open_role_selection())

# Function to open role selection
def open_role_selection():
    global role_combobox

    for widget in root.winfo_children():
        widget.destroy()

    header_label = tk.Label(root, text="Taxi Booking System", font=("Arial", 35, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=20)

    sub_header_label = tk.Label(root, text="Register", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="white")
    sub_header_label.pack(pady=20)

    tk.Label(root, text="Select Role", font=("Arial", 16), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    role_combobox = ttk.Combobox(root, font=("Arial", 14), width=30, values=["Driver", "Customer"], state="readonly")
    role_combobox.pack(pady=10)
    role_combobox.current(0)  # Default to "Driver"

    continue_button = tk.Button(root, text="Continue", font=("Arial", 18, "bold"), bg="#f0a500", fg="#0d1b2a", width=20, relief="flat", command=open_registration_page)
    continue_button.pack(pady=30)

    login_button = tk.Button(root, text="Back to Login", font=("Arial", 18, "bold"), bg="#dbe2ef", fg="#0d1b2a", width=20, relief="flat", command=open_login_page)
    login_button.pack(pady=20)

# Function to open registration page
def open_registration_page():
    global name_entry, email_entry, password_entry, dob_entry, phone_entry, license_number_entry, car_details_entry, gender_var, show_password_button

    role = role_combobox.get()

    for widget in root.winfo_children():
        widget.destroy()

    header_label = tk.Label(root, text="Registration", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=20)

    tk.Label(root, text="Full Name", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    name_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    name_entry.pack(pady=3)

    tk.Label(root, text="Date Of Birth (DD/MM/YYYY)", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    dob_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    dob_entry.pack(pady=3)

    tk.Label(root, text="Email Address", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    email_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    email_entry.pack(pady=3)

    tk.Label(root, text="Password", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    password_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat", show="*")
    password_entry.pack(pady=3)

    tk.Label(root, text="Phone Number", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    phone_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
    phone_entry.pack(pady=3)

    if role == "Driver":
        tk.Label(root, text="Driver License Number", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
        license_number_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
        license_number_entry.pack(pady=3)

        tk.Label(root, text="Car Details (Model/Color)", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
        car_details_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat")
        car_details_entry.pack(pady=3)

    tk.Label(root, text="Gender", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    gender_var = tk.StringVar()
    gender_frame = tk.Frame(root, bg="#0d1b2a")
    gender_frame.pack(pady=5)
    genders = ["Male", "Female", "Other"]
    for gender in genders:
        tk.Radiobutton(gender_frame, text=gender, variable=gender_var, value=gender, font=("Arial", 12), bg="#0d1b2a", fg="#dbe2ef",
                       selectcolor="#1b263b").pack(side="left", padx=10)

    if role == "Driver":
        register_button = tk.Button(root, text="Register as Driver", font=("Arial", 12, "bold"), bg="#f0a500", fg="#0d1b2a", width=18, relief="flat",
                                    command=register_driver)
    else:
        register_button = tk.Button(root, text="Register as Customer", font=("Arial", 12, "bold"), bg="#f0a500", fg="#0d1b2a", width=18, relief="flat",
                                    command=register_customer)

    register_button.pack(pady=5)


    back_button = tk.Button(root, text="Back ", font=("Arial", 12, "bold"), bg="#dbe2ef", fg="#0d1b2a", width=15, relief="flat", command=open_role_selection)
    back_button.pack(pady=5)


# Main application window
root = tk.Tk()
root.geometry("900x900")
root.title("Taxi Booking System")
root.configure(bg="#0d1b2a")

open_login_page()
root.mainloop()



        