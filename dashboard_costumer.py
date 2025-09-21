import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector
import sys

# Function to open the dashboard page
def open_dashboard_page(global_email):
    # Root window setup
    root = tk.Tk()
    root.geometry("900x700")
    root.title("Customer Dashboard")
    root.configure(bg="#0d1b2a")

    print(f"{global_email} in dashboard")
    
    def booking():
        pickup_location = pickupentry.get()
        dropoff_location = dropoffentry.get()
        pickup_date = pickup_date_entry.get()
        pickup_time = pickup_time_entry.get()
        customer_id = profile_data['Customer Id']
        customer_name = profile_data['Full Name']
        try: 
            conn = mysql.connector.connect(host='localhost', user='root', password='12345', database='taxi_booking') 
            cursor = conn.cursor()
            query = """
                INSERT INTO booking 
                (customerId, pickupLocation, dropoffLocation, bookingDate, bookingTime, bookingStatus, customerName) 
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (customer_id, pickup_location, dropoff_location, pickup_date, pickup_time, "Pending", customer_name))
            conn.commit()
            messagebox.showinfo("Success", "Booking Successful")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")
            print(f"Error: {err}")  
        finally:
            cursor.close()
            conn.close()

    def view_ride_history():
        ride_history_window = tk.Toplevel(root)
        ride_history_window.title("Ride History")
        ride_history_window.geometry("800x600")
        ride_history_window.configure(bg="#1b263b")

        tk.Label(ride_history_window, text="Ride History", font=("Arial", 20, "bold"), bg="#1b263b", fg="#f0a500").pack(pady=10)

        # Table to display ride history
        tree = ttk.Treeview(
            ride_history_window, 
            columns=("ID", "Pickup", "Dropoff", "Date", "Time", "Status"), 
            show="headings"
        )
        tree.pack(fill="both", expand=True, padx=20, pady=20)

        for col in tree["columns"]:
            tree.heading(col, text=col)
            tree.column(col, anchor="center")

        # Fetch ride history data
        try:
            conn = mysql.connector.connect(host='localhost', user='root', password='12345', database='taxi_booking')
            cursor = conn.cursor()
            query = "SELECT BookingId, pickupLocation, dropoffLocation, bookingDate, bookingTime, bookingStatus FROM booking WHERE customerId = %s"
            print(profile_data["Customer Id"])    #1
            cursor.execute(query, (profile_data['Customer Id'],))
            rides = cursor.fetchall()
            for ride in rides:
                tree.insert("", "end", values=ride)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error fetching ride history: {err}")
        finally:
            cursor.close()
            conn.close()

        # Action buttons for pending rides
        def update_ride_status(status):
            selected_item = tree.focus()
            if not selected_item:
                messagebox.showwarning("Selection Error", "Please select a ride.")
                return
            
            ride_data = tree.item(selected_item, "values")

            
            try:
                conn = mysql.connector.connect(host='localhost', user='root', password='12345', database='taxi_booking')
                cursor = conn.cursor()
                query = "UPDATE booking SET bookingStatus = %s WHERE bookingId = %s"
                cursor.execute(query, (status, ride_data[0]))
                conn.commit()
                messagebox.showinfo("Success", f"Ride marked as {status}.")
                # Refresh table
                tree.delete(*tree.get_children())
                cursor.execute(query, (profile_data['Customer Id'],))
                rides = cursor.fetchall()
                for ride in rides:
                    tree.insert("", "end", values=ride)

            finally:
                cursor.close()
                conn.close()

        # Buttons to mark rides as completed or cancelled
        tk.Button(
            ride_history_window, text="Mark as Completed", font=("Arial", 14), bg="#f0a500", fg="#0d1b2a",
            command=lambda: update_ride_status("Completed")
        ).pack(side="left", padx=10, pady=10)

        tk.Button(
            ride_history_window, text="Mark as Cancelled", font=("Arial", 14), bg="#d32f2f", fg="white",
            command=lambda: update_ride_status("Cancelled")
        ).pack(side="left", padx=10, pady=10)

    # Database connection
    conn = mysql.connector.connect(host='localhost', user='root', password='12345', database='taxi_booking')
    cur = conn.cursor()
    cur.execute("SELECT * FROM customers WHERE email=%s LIMIT 1", (global_email,))
    data = cur.fetchone()
    if not data:
        print("Error: No customer found with this email.")
        return

    # Profile Data
    profile_data = {
        "Customer Id": data[0],
        "Full Name": data[1],  # Adjust based on your database schema
        "Phone Number": data[5],
        "Email Address": data[3],
    }

    # Header Label
    header_label = tk.Label(root, text="Dashboard", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=20)

    main_frame = tk.Frame(root, bg="#0d1b2a")
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Profile Section
    profile_frame = tk.Frame(main_frame, bg="#1b263b", relief="solid", bd=2)
    profile_frame.pack(side="left", fill="y", padx=10, pady=10)

    tk.Label(profile_frame, text="Profile", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500").pack(pady=10)
    for key, value in profile_data.items():
        tk.Label(profile_frame, text=f"{key}:", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
        tk.Label(profile_frame, text=value, font=("Arial", 14), bg="#1b263b", fg="white").pack(anchor="w", padx=20)

    # Booking Section
    booking_frame = tk.Frame(main_frame, bg="#1b263b", relief="solid", bd=2)
    booking_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

    bookride = tk.Label(booking_frame, text="Book a Ride", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500")
    bookride.pack(pady=10)

    # Pickup Location
    pickup_label = tk.Label(booking_frame, text="Pickup Location", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef")
    pickup_label.pack(anchor="w", padx=10, pady=5)

    pickupentry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    pickupentry.pack(fill="x", padx=10, pady=5)

    # Dropoff Location
    dropoff_label = tk.Label(booking_frame, text="Dropoff Location", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef")
    dropoff_label.pack(anchor="w", padx=10, pady=5)

    dropoffentry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    dropoffentry.pack(fill="x", padx=10, pady=5)

    # Pickup Date
    pickup_date_label = tk.Label(booking_frame, text="Pickup Date", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef")
    pickup_date_label.pack(anchor="w", padx=10, pady=5)

    pickup_date_entry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    pickup_date_entry.pack(fill="x", padx=10, pady=5)

    # Pickup Time
    pickup_time_label = tk.Label(booking_frame, text="Pickup Time", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef")
    pickup_time_label.pack(anchor="w", padx=10, pady=5)

    pickup_time_entry = tk.Entry(booking_frame, font=("Arial", 14), bg="#0d1b2a", fg="white", insertbackground="white")
    pickup_time_entry.pack(fill="x", padx=10, pady=5)

    # Book Now Button
    booknow_button = tk.Button(booking_frame, text="Book Now", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a", command=booking)
    booknow_button.pack(pady=20)

    # Ride History Button
    ride_history_button = tk.Button(root, text="View Ride History", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a",
                                    command=view_ride_history)
    ride_history_button.pack(pady=10)
    tk.Button(root, text="Logout", font=("Arial", 14), bg="#d32f2f", fg="white", command=root.destroy).pack(pady=10)


    root.mainloop()

# Main Execution
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error: Email not provided.")
        sys.exit(1)
    email = sys.argv[1]
    open_dashboard_page(email)
