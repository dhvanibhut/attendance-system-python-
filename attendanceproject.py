import csv
from datetime import datetime

students = {
    "101": "Dhvani Bhut",
    "102": "Krushi Ajani",
    "103": "Disha Akbari",
    "104": "Prachi Ajani",
    "105": "Atmika Devda",
    "106": "Jency Nonghanvadra",
    "107": "Payal Khunti",
    "108": "Ansoya Fefar",
    "109": "Sneha Parsana",
    "110": "Mamta Handa"
}

ATTENDANCE_FILE = 'attendance.csv'

def mark_attendance():
    print("\n Mark Attendance:")
    with open(ATTENDANCE_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        date_str = datetime.now().strftime("%Y-%m-%d")
        for roll, name in students.items():
            while True:
                status = input(f"Enter status for {name} (Roll: {roll}) [P/A]: ").strip().upper()
                if status in ['P', 'A']:
                    time = datetime.now().strftime("%H:%M:%S")
                    writer.writerow([roll, name, status, date_str, time])
                    break
                else:
                    print("Invalid input. Use 'P' for Present, 'A' for Absent.")

def search_attendance():
    keyword = input("Enter roll number or name to search: ").strip().lower()
    found = False
    try:
        with open(ATTENDANCE_FILE, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if keyword in row[0].lower() or keyword in row[1].lower():
                    print(f"Found: Roll: {row[0]}, Name: {row[1]}, Status: {row[2]}, Date: {row[3]}, Time: {row[4]}")
                    found = True
        if not found:
            print("No matching record found.")
    except FileNotFoundError:
        print("No attendance records found.")

def delete_attendance():
    date_to_delete = input("Enter date to delete records (YYYY-MM-DD): ").strip()
    updated_rows = []
    deleted = False

    try:
        with open(ATTENDANCE_FILE, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 5 and row[3] != date_to_delete:
                    updated_rows.append(row)
                else:
                    deleted = True

        with open(ATTENDANCE_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(updated_rows)

        if deleted:
            print(f"Attendance records for date '{date_to_delete}' deleted.")
        else:
            print("No matching records found for that date.")
    except FileNotFoundError:
        print("No attendance records found.")


def update_attendance():
    roll_no = input("Enter roll number to update: ").strip()
    date_input = input("Enter date to update (YYYY-MM-DD): ").strip()
    updated = False
    updated_rows = []

    try:
        with open(ATTENDANCE_FILE, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 5 and row[0] == roll_no and row[3] == date_input and not updated:
                    print(f"Existing Record -> Roll: {row[0]}, Name: {row[1]}, Status: {row[2]}, Date: {row[3]}, Time: {row[4]}")
                    new_status = input("Enter new status (P/A): ").strip().upper()
                    if new_status in ['P', 'A']:
                        row[2] = new_status
                        row[4] = datetime.now().strftime("%H:%M:%S") 
                        updated = True
                updated_rows.append(row)

        if updated:
            with open(ATTENDANCE_FILE, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(updated_rows)
            print("Attendance updated successfully.")
        else:
            print("No matching record found for update.")
    except FileNotFoundError:
        print("No attendance records found.")

def view_attendance_by_date():
    date_input = input("Enter date to filter (YYYY-MM-DD): ").strip()
    found = False
    student_records = {}  # Roll -> record

    try:
        with open(ATTENDANCE_FILE, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 5 and row[3] == date_input:
                    roll = row[0]
                    if roll not in student_records:  # only first entry per student
                        student_records[roll] = row
                        found = True

        print(f"\nAttendance for {date_input}:")
        print("Roll No        | Name                | Status     | Time")
        print("-" * 65)
        for row in student_records.values():
            print(f"{row[0]:<15} | {row[1]:<20} | {row[2]:<10} | {row[4]}")

        if not found:
            print(f"No attendance records found for {date_input}.")
    except FileNotFoundError:
        print("No attendance records found.")

def main():
    while True:
        print("\n====== Attendance Management System ======")
        print("1. Mark Attendance (Present/Absent)")
        print("2. Search Attendance")
        print("3. Delete Attendance")
        print("4. Update Attendance")
        print("5. View Attendance by Date")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            mark_attendance()
        elif choice == '2':
            search_attendance()
        elif choice == '3':
            delete_attendance()
        elif choice == '4':
            update_attendance()
        elif choice == '5':
            view_attendance_by_date()
        elif choice == '6':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1-6.")

if __name__ == '__main__':
    main()
