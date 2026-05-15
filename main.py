import mysql.connector
from mysql.connector import Error
from datetime import date
from tabulate import tabulate

# --- 1. Connection to database ---
def create_connection():
    """Establish and return a connection to the MySQL database."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            port=3307,        
            user='root',      
            password='',      
            database='medical_service'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

# --- 2. Insert patients and doctors ---
def add_patients(connection):
    """Add 3 patients using keyboard input."""
    cursor = connection.cursor()
    print("\n--- Adding 3 Patients ---")
    for i in range(3):
        print(f"Patient {i+1}:")
        name = input("Full Name: ")
        dob = input("Date of Birth (YYYY-MM-DD): ")
        gender = input("Gender (Male/Female): ")
        address = input("Address: ")
        # Using default values for optional fields like phone/email to save time during the exam
        
        query = "INSERT INTO patients (full_name, date_of_birth, gender, address) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (name, dob, gender, address))
    
    connection.commit()
    print("3 patients added successfully.")

def add_doctors(connection):
    """Add 5 doctors using keyboard input."""
    cursor = connection.cursor()
    print("\n--- Adding 5 Doctors ---")
    for i in range(5):
        print(f"Doctor {i+1}:")
        name = input("Full Name: ")
        spec = input("Specialization: ")
        phone = input("Phone Number: ")
        email = input("Email: ")
        exp = int(input("Years of Experience: "))
        
        query = "INSERT INTO doctors (full_name, specialization, phone_number, email, years_of_experience) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (name, spec, phone, email, exp))
    
    connection.commit()
    print("5 doctors added successfully.")

# --- 3. Insert appointments ---
def add_appointments(connection):
    """Add 3 appointments for 3 patients."""
    cursor = connection.cursor()
    print("\n--- Adding 3 Appointments ---")
    for i in range(3):
        print(f"Appointment {i+1}:")
        p_id = int(input("Patient ID (e.g., 1, 2, 3): "))
        d_id = int(input("Doctor ID (e.g., 1, 2, 3): "))
        app_date = input("Appointment Date (YYYY-MM-DD HH:MM:SS): ")
        reason = input("Reason: ")
        
        query = "INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (p_id, d_id, app_date, reason))
        
    connection.commit()
    print("3 appointments added successfully.")

# --- 4. Make a report ---
def show_report(connection):
    """Generate and display the general appointment report."""
    cursor = connection.cursor()
    query = """
        SELECT 
            a.appointment_id as 'No', 
            p.full_name as 'Patient name', 
            YEAR(p.date_of_birth) as 'Birthday', 
            p.gender as 'Gender', 
            p.address as 'Address', 
            d.full_name as 'Doctor name', 
            a.reason as 'Reason', 
            DATE(a.appointment_date) as 'Date'
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
    """
    cursor.execute(query)
    records = cursor.fetchall()
    
    headers = ["No", "Patient name", "Birthday", "Gender", "Address", "Doctor name", "Reason", "Date"]
    print("\n--- General Appointment Report ---")
    print(tabulate(records, headers=headers, tablefmt="grid"))

# --- 5. Get all appointments today ---
def show_todays_appointments(connection):
    """Fetch and display appointments scheduled for today."""
    cursor = connection.cursor()
    today_str = date.today().strftime('%Y-%m-%d')
    
    query = """
        SELECT 
            p.address as 'Address',
            a.appointment_id as 'No', 
            p.full_name as 'Patient name', 
            YEAR(p.date_of_birth) as 'Birthday', 
            p.gender as 'Gender', 
            d.full_name as 'Doctor name', 
            a.status as 'Status',
            a.reason as 'Note'
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
        WHERE DATE(a.appointment_date) = %s
    """
    cursor.execute(query, (today_str,))
    records = cursor.fetchall()
    
    headers = ["Address", "No", "Patient name", "Birthday", "Gender", "Doctor name", "Status", "Note"]
    print(f"\n--- Appointments for Today ({today_str}) ---")
    print(tabulate(records, headers=headers, tablefmt="grid"))

# --- Main Execution ---
if __name__ == '__main__':
    conn = create_connection()
    if conn:
        print("Connected to MySQL Database!")
        
        add_patients(conn)
        add_doctors(conn)
        add_appointments(conn)
        
        # Display the reports
        show_report(conn)
        show_todays_appointments(conn)
        
        conn.close()