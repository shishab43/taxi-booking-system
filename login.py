import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


# Function to handle login
def login():
    email = email_entry.get()
    password = password_entry.get()
    role = role_combobox.get()  # Get the selected role

    if not email or not password:
        messagebox.showerror("Error", "Please enter both email and password")
        return

   

    try:
        connection = db_connection()
        cursor = connection.cursor()

        # Check if the email, password, and role exist in the database
        query = "SELECT * FROM users WHERE email=%s AND password=%s AND role=%s"
        cursor.execute(query, (email,role))
        user = cursor.fetchone()

        if user:
            messagebox.showinfo("Login Successful", f"Welcome, {user[1]}!")
            # Retrieve the customer ID
            customer_id = get_customer_id(email)
            if customer_id:
                open_dashboard_page(customer_id)  # Pass the customer ID to the dashboard page
            else:
                messagebox.showerror("Error", "Could not retrieve customer ID.")
        else:
            messagebox.showerror("Login Failed", "Invalid credentials or role.")

    except mysql.connector.Error as err:
        messagebox.showerror("Error", f"Database error: {err}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

# Function to connect to the MySQL database
def db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",    # replace with your MySQL username
        password="12345",# replace with your MySQL password
        database="taxi_booking"
    )

# Function to get customer ID
def get_customer_id(email):
    try:
        connection = db_connection()
        cursor = connection.cursor()

        # Correct SQL query with parameterized input
        query = "SELECT customerId FROM customers WHERE email = %s"
        cursor.execute(query, (email,))

        # Fetching the customer ID
        result = cursor.fetchone()

        # If a result is found, return the customerId, else return None
        if result:
            return result[0]
        else:
            return None
    except mysql.connector.Error as err:
        messagebox.showerror("Error", f"Database error: {err}")
        return None
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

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
    password_entry = tk.Entry(root, font=("Arial", 16), width=30, bg="#1b263b", fg="white", insertbackground="white", relief="flat",
                              show="*")
    password_entry.pack(pady=10)

    tk.Label(root, text="Role", font=("Arial", 14), bg="#0d1b2a", fg="#dbe2ef").pack(pady=5)
    global role_combobox
    role_combobox = ttk.Combobox(root, font=("Arial", 14), width=30, values=["Admin", "Driver", "Customer"], state="readonly")
    role_combobox.pack(pady=10)
    role_combobox.current(0)  # Default to "Admin"

    global show_password_button
    show_password_button = tk.Button(root, text="Show Password", font=("Arial", 12, "bold"), bg="#f0a500",
                                     fg="#0d1b2a", relief="flat", command=toggle_password)
    show_password_button.pack(pady=5)

    remember_var = tk.IntVar()
    remember_me_checkbox = tk.Checkbutton(root, text="Remember me", variable=remember_var, font=("Arial", 12), bg="#0d1b2a", 
                                          fg="#dbe2ef", activebackground="#0d1b2a", activeforeground="#dbe2ef", selectcolor="#1b263b")
    remember_me_checkbox.pack()

    login_button = tk.Button(root, text="Login", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a", 
                             width=20, relief="flat", command=open_dashboard_page)
    login_button.pack(pady=30)

    register_label = tk.Label(root, text=" Create an Account ?", font=("Arial", 12), bg="#0d1b2a", fg="#f0a500", cursor="hand2")
    register_label.pack(pady=20)
    register_label.bind("<Button-1>")

# Function to open the dashboard page
def open_dashboard_page(customer_id):
    for widget in root.winfo_children():
        widget.destroy()
        
    print(customer_id)

    header_label = tk.Label(root, text="Dashboard", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=20)

    main_frame = tk.Frame(root, bg="#0d1b2a")
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Profile Section (Left)
    profile_frame = tk.Frame(main_frame, bg="#1b263b", relief="solid", bd=2)
    profile_frame.pack(side="left", fill="y", padx=10, pady=10)

    tk.Label(profile_frame, text="Profile", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500").pack(pady=10)
    profile_data = {
        "Full Name": customer_id[1],
        "Phone Number": customer_id[5],
        "Email Address": customer_id[3]
    }
    for key, value in profile_data.items():
        tk.Label(profile_frame, text=f"{key}:", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
        tk.Label(profile_frame, text=value, font=("Arial", 14), bg="#1b263b", fg="white").pack(anchor="w", padx=20)

    # Booking Section (Right)
    booking_frame = tk.Frame(main_frame, bg="#1b263b", relief="solid", bd=2)
    booking_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

    bookride = tk.Label(booking_frame, text="Book a Ride", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500").pack(pady=10)

    tk.Label(booking_frame, text="Pickup Location", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
    global pickupentry
    pickupentry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    pickupentry.pack(fill="x", padx=10, pady=5)

    tk.Label(booking_frame, text="Dropoff Location", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
    global dropoffentry
    dropoffentry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    dropoffentry.pack(fill="x", padx=10, pady=5)

    tk.Label(booking_frame, text="Pickup Date", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
    global pickup_date_entry
    pickup_date_entry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    pickup_date_entry.pack(fill="x", padx=10, pady=5)

    tk.Label(booking_frame, text="Pickup Time", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
    global pickup_time_entry
    pickup_time_entry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    pickup_time_entry.pack(fill="x", padx=10, pady=5)

    booknow_button = tk.Button(booking_frame, text="Book Now", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a",
                               command=lambda: bookingsend(customer_id)).pack(pady=20)

    tk.Button(root, text="Logout", command=open_login, font=("Arial", 16, "bold"), bg="#dbe2ef", fg="#0d1b2a").pack(pady=20)

def bookingsend(customer_id):
    # Retrieve data from entry fields
    pickup_location = pickupentry.get()
    dropoff_location = dropoffentry.get()
    pickup_date = pickup_date_entry.get()
    pickup_time = pickup_time_entry.get()

    # Validate input
    if not pickup_location or not dropoff_location or not pickup_date or not pickup_time:
        messagebox.showerror("Input Error", "Please enter all the details!")
        return

    try:
        # Connect to the database
        conn = db_connection()
        cursor = conn.cursor()

        # Insert data into the Booking table
        STRSQL = """
        INSERT INTO Booking (pickupLocation, dropoffLocation, bookingDate, bookingTime, customerId, driverId, adminId)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (pickup_location, dropoff_location, pickup_date, pickup_time, customer_id, None, None)
        
        cursor.execute(STRSQL, values)
        conn.commit()  # Commit the transaction

        messagebox.showinfo("Success", "Booking successfully created!")
        # Clear all the entry fields after successful booking
        pickupentry.delete(0, 'end')
        dropoffentry.delete(0, 'end')
        pickup_date_entry.delete(0, 'end')
        pickup_time_entry.delete(0, 'end')
    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", f"Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def open_login():
    for widget in root.winfo_children():
        widget.destroy()
    open_login_page()

# Root window setup
root = tk.Tk()
root.geometry("900x700")
root.title("Taxi Booking System")
root.configure(bg="#0d1b2a")

# Open the login page
open_login_page()

# Start the app
root.mainloop()
