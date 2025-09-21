import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import sys

# Function to open the Admin Dashboard
def open_admin_dashboard(global_email):
    print(f"Admin Email: {global_email}")

    # Root window setup
    root = tk.Tk()
    root.geometry("900x700")
    root.title("Admin Dashboard")
    root.configure(bg="#0d1b2a")

    # Data containers
    customers = []
    drivers = []
    bookings = []

    # Function to fetch data from the database
    def fetch_data():
        nonlocal customers, drivers, bookings
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="12345", database="taxi_booking"
            )
            cursor = conn.cursor()

            # Queries to fetch data
            cursor.execute("SELECT id, name, email, phone FROM customers")
            customers = cursor.fetchall()

            cursor.execute("SELECT id, name, email, phone FROM drivers")
            drivers = cursor.fetchall()

            cursor.execute(
                "SELECT BookingId, customerId, pickupLocation, dropoffLocation, bookingDate, bookingTime, bookingStatus, driverId FROM booking"
            )
            bookings = cursor.fetchall()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error connecting to the database: {err}")
        finally:
            cursor.close()
            conn.close()

    fetch_data()

    # Helper function to clear the content frame
    def clear_frame():
        for widget in content_frame.winfo_children():
            widget.destroy()

    # Display Booking History
    def booking_history():
        clear_frame()
        tk.Label(content_frame, text="Booking History", font=("Arial", 20, "bold")).pack(pady=10)

        tree = ttk.Treeview(content_frame, columns=("ID", "Customer", "Pickup", "Dropoff", "Date", "Time", "Driver", "Status"), show="headings")
        tree.pack(fill="both", expand=True, padx=20, pady=20)

        for col in tree["columns"]:
            tree.heading(col, text=col)

        for booking in bookings:
            customer_name = next((c[1] for c in customers if c[0] == booking[1]), "Unknown")
            driver_name = next((d[1] for d in drivers if d[0] == booking[7]), "Unassigned")
            tree.insert("", "end", values=(booking[0], customer_name, booking[2], booking[3], booking[4], booking[5], driver_name,
                                           booking[6]))

    # Manage Bookings (Assign Drivers)
    def manage_bookings():
        clear_frame()
        tk.Label(content_frame, text="Manage Bookings", font=("Arial", 20, "bold")).pack(pady=10)

        tree = ttk.Treeview(content_frame, columns=("ID", "Customer", "Pickup", "Dropoff", "Status", "Driver"), show="headings")
        tree.pack(fill="both", expand=True, padx=20, pady=20)

        for col in tree["columns"]:
            tree.heading(col, text=col)

        for booking in bookings:
            customer_name = next((c[1] for c in customers if c[0] == booking[1]), "Unknown")
            driver_name = next((d[1] for d in drivers if d[0] == booking[7]), "Unassigned")
            tree.insert("", "end", values=(booking[0], customer_name, booking[2], booking[3], booking[6], driver_name))

        def assign_driver():
            selected_item = tree.focus()
            if not selected_item:
                messagebox.showwarning("Selection Error", "Please select a booking to assign a driver.")
                return

            selected_booking = tree.item(selected_item, "values")
            if selected_booking[4] != "Pending":
                messagebox.showerror("Assignment Error", "Driver can only be assigned to pending bookings.")
                return

            def save_driver():
                selected_driver = driver_var.get()
                if not selected_driver:
                    messagebox.showerror("Input Error", "Please select a driver.")
                    return

                driver_id = next((d[0] for d in drivers if d[1] == selected_driver), None)
                if driver_id is None:
                    messagebox.showerror("Error", "Selected driver not found.")
                    return

                try:
                    conn = mysql.connector.connect(
                        host="localhost", user="root", password="12345", database="taxi_booking"
                    )
                    cursor = conn.cursor()
                    print(selected_booking[0])
                    print(selected_driver)
                    update_query = "UPDATE booking SET driverId = %s, driverName=%s,bookingStatus = 'Assigned' WHERE bookingId = %s"
                    cursor.execute(update_query, (driver_id,selected_driver, selected_booking[0]))
                    conn.commit()

                    messagebox.showinfo("Success", f"Driver {selected_driver} assigned successfully!")
                    
                    # Refresh data and reload view
                    fetch_data()
                    manage_bookings()

                except mysql.connector.Error as err:
                    messagebox.showerror("Database Error", f"Error updating booking: {err}")
                finally:
                    cursor.close()
                    conn.close()

            # Assign Driver Window
            assign_window = tk.Toplevel(root)
            assign_window.title("Assign Driver")
            assign_window.geometry("300x200")

            tk.Label(assign_window, text="Select Driver:", font=("Arial", 14)).pack(pady=10)
            driver_var = tk.StringVar()
            driver_dropdown = ttk.Combobox(assign_window, textvariable=driver_var, state="readonly")
            driver_dropdown["values"] = [d[1] for d in drivers]
            driver_dropdown.pack(pady=10)

            tk.Button(assign_window, text="Assign", font=("Arial", 12), command=save_driver).pack(pady=10)

        tk.Button(content_frame, text="Assign Driver", font=("Arial", 12), bg="#f0a500", fg="black", command=assign_driver).pack(pady=10)

    # Display Analytics
    def view_analytics():
        clear_frame()
        tk.Label(content_frame, text="Analytics", font=("Arial", 20, "bold")).pack(pady=10)

        completed = len([b for b in bookings if b[6] == "Completed"])
        pending = len([b for b in bookings if b[6] == "Pending"])
        total_bookings = len(bookings)

        tk.Label(content_frame, text=f"Total Bookings: {total_bookings}", font=("Arial", 14)).pack(pady=5)
        tk.Label(content_frame, text=f"Completed Bookings: {completed}", font=("Arial", 14)).pack(pady=5)
        tk.Label(content_frame, text=f"Pending Bookings: {pending}", font=("Arial", 14)).pack(pady=5)

    # Sidebar Menu
    sidebar = tk.Frame(root, bg="#1b263b", width=200)
    sidebar.pack(side="left", fill="y")

    tk.Label(sidebar, text="Admin Dashboard", font=("Arial", 18, "bold"), bg="#1b263b", fg="white").pack(pady=20)
    tk.Button(sidebar, text="Booking History", font=("Arial", 14), bg="#f0a500", fg="black", command=booking_history).pack(fill="x", pady=10)
    tk.Button(sidebar, text="Manage Bookings", font=("Arial", 14), bg="#f0a500", fg="black", command=manage_bookings).pack(fill="x", pady=10)
    tk.Button(sidebar, text="Analytics", font=("Arial", 14), bg="#f0a500", fg="black", command=view_analytics).pack(fill="x", pady=10)
    tk.Button(sidebar, text="Logout", font=("Arial", 14), bg="#d32f2f", fg="white", command=root.destroy).pack(fill="x", pady=10)

    # Content Frame
    content_frame = tk.Frame(root, bg="#f7f7f7")
    content_frame.pack(side="right", expand=True, fill="both")

    # Default View
    booking_history()

    root.mainloop()

# Main Execution
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error: Email not provided.")
        sys.exit(1)
    email = sys.argv[1]
    open_admin_dashboard(email)
