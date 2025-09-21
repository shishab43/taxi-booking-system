import tkinter as tk
from tkinter import messagebox
import mysql.connector
import sys

# Function to open the Driver Dashboard
def opendriver_dashboard(global_email):
# Root window setup
    root = tk.Tk()
    root.geometry("900x700")
    root.title("Driver Dashboard")
    root.configure(bg="#0d1b2a")
    print(f" Driver Id: {global_email} in dashboard")
    header_label = tk.Label(root, text="Driver Dashboard", font=("Arial", 28, "bold"), bg="#0d1b2a", fg="red")
    header_label.pack(pady=20)

    # Main Frame (Left for Profile, Right for Booking Information)
    main_frame = tk.Frame(root, bg="#0d1b2a")
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Profile Section (Left)
    profile_frame = tk.Frame(main_frame, bg="#1b263b", relief="solid", bd=2)
    profile_frame.pack(side="left", fill="y", padx=10, pady=10)

    tk.Label(profile_frame, text="Profile", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500").pack(pady=10)
   
    # Database connection
    conn = mysql.connector.connect(host='localhost', user='root', password='12345', database='taxi_booking')
    cur = conn.cursor()
    cur.execute("SELECT * FROM drivers WHERE email=%s LIMIT 1", (global_email,))
    data = cur.fetchone()
    if not data:
        print("Error: No Driver found with this email.")
        return

    # Profile Data
    profile_data = {
        "Driver Id": data[0],
        "Full Name": data[1],  # Adjust based on your database schema
        "Phone Number": data[7],
        "Email Address": data[3],
    }    
    # Extract Driver Id from profile_data
    driver_id = profile_data["Driver Id"]
    
    for key, value in profile_data.items():
        tk.Label(profile_frame, text=f"{key}:", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10, pady=5)
        tk.Label(profile_frame, text=value, font=("Arial", 14), bg="#1b263b", fg="white").pack(anchor="w", padx=20)

    # Booking Section (Right)
    booking_frame = tk.Frame(main_frame, bg="#1b263b", relief="solid", bd=2)
    booking_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)
    tk.Label(booking_frame, text="Booking Information", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500").pack(pady=10)

    # Ride Notification (Example: Incoming Ride)
    # Ride Notification (Example: Incoming Ride)
    try: 
        conn = mysql.connector.connect(host='localhost', user='root', password='12345', database='taxi_booking') 
        cursor = conn.cursor()

        # Corrected SQL query with the missing FROM keyword
        query = "SELECT * FROM booking WHERE driverId = %s"
        cursor.execute(query, (driver_id,))
        driver_ride_data = cursor.fetchall()  # Fetch all results

    except mysql.connector.Error as err:
        driver_ride_data = []  # Initialize as an empty list in case of error
        messagebox.showerror("Error", f"Error: {err}")
        print(f"Error: {err}")  

    finally:
        cursor.close()
        conn.close()
        
    # Assuming driver_ride_data is fetched from the database
    if driver_ride_data:
        # Create a frame for rides details (you can adjust the position of this frame as needed)
        ride_frame = tk.Frame(booking_frame, bg="#1b263b", relief="solid", bd=2)
        ride_frame.pack(side="top", fill="both", expand=True, padx=10, pady=10)

        # Loop through the driver_ride_data to display each ride in a new row
        for ride in driver_ride_data:
            # Example: ride contains data like (pickup_location, dropoff_location, distance, fare, pickup_time)
            ride_data = {
                "Pickup Location": ride[1],  # Adjust based on your database schema
                "Dropoff Location": ride[2],
                "Pickup Date": ride[3],
                "Pickup Time": ride[4]
            }

            # Create a frame for each ride
            ride_detail_frame = tk.Frame(ride_frame, bg="#1b263b", relief="solid", bd=2)
            ride_detail_frame.pack(fill="x", padx=10, pady=5)

            # Add a label to show the ride info
            ride_label = tk.Label(ride_detail_frame, text="Ride Details", font=("Arial", 16, "bold"), bg="#1b263b", fg="#f0a500")
            ride_label.pack(pady=10)

            # Loop through each ride's details and create labels for each key-value pair
            for key, value in ride_data.items():
                tk.Label(ride_detail_frame, text=f"{key}:", font=("Arial", 14), bg="#1b263b", fg="#dbe2ef").pack(anchor="w", padx=10,
                                                                                                                 pady=5)
                tk.Label(ride_detail_frame, text=value, font=("Arial", 14), bg="#1b263b", fg="white").pack(anchor="w", padx=20)
    else:
            # If no ride data found, display a label in the ride_frame
        ride_frame = tk.Frame(booking_frame, bg="#1b263b", relief="solid", bd=2)
        ride_frame.pack(side="top", fill="both", expand=True, padx=10, pady=10)

        # Add a label to indicate that no rides are available
        no_rides_label = tk.Label(ride_frame, text="No Rides Available", font=("Arial", 18, "bold"), bg="#1b263b", fg="#f0a500")
        no_rides_label.pack(pady=20)




    # Logout Button
    logout_button = tk.Button(root, text="Logout", font=("Arial", 16, "bold"), bg="#f0a500", fg="#0d1b2a")
    logout_button.pack(pady=20)
    tk.Button(root, text="Logout", font=("Arial", 14), bg="#d32f2f", fg="white", command=root.destroy).pack(pady=10)

    root.mainloop()

# Function to accept the ride
def accept_ride():
    messagebox.showinfo("Ride Accepted", "You have accepted the ride. Please proceed with the trip.")

# Function to reject the ride
def reject_ride():
    messagebox.showinfo("Ride Rejected", "You have rejected the ride.")

# Main Execution
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error: Email not provided.")
        sys.exit(1)
    email = sys.argv[1]
    print(f"{email}in driver main")
    opendriver_dashboard(email)


