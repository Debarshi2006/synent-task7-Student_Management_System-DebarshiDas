import json
import os

class StudentManagementSystem:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self._load_data()

    def _load_data(self):
        """Loads student records from the JSON file."""
        if not os.path.exists(self.filename):
            return {}
        try:
            with open(self.filename, 'r') as file:
                return json.load(file)
        except json.JSONDecodeError:
            print(window_msg := "Warning: Data file corrupted. Starting with an empty database.")
            return {}

    def _save_data(self):
        """Saves current student records to the JSON file."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.students, file, indent=4)
        except IOError:
            print("Error: Could not save data to file.")

    def add_student(self, student_id, name, age, grade, email):
        """Adds a new student record."""
        if student_id in self.students:
            print(f"Error: Student ID '{student_id}' already exists!")
            return False
        
        self.students[student_id] = {
            "name": name,
            "age": int(age),
            "grade": grade,
            "email": email
        }
        self._save_data()
        print(f"Student '{name}' added successfully!")
        return True

    def update_student(self, student_id):
        """Updates specific fields of an existing student record."""
        if student_id not in self.students:
            print(f"Error: Student ID '{student_id}' not found.")
            return False

        print("\n--- Leave blank and press Enter to keep current value ---")
        current = self.students[student_id]
        
        name = input(f"Enter new name ({current['name']}): ").strip() or current['name']
        age_input = input(f"Enter new age ({current['age']}): ").strip()
        age = int(age_input) if age_input else current['age']
        grade = input(f"Enter new grade/class ({current['grade']}): ").strip() or current['grade']
        email = input(f"Enter new email ({current['email']}): ").strip() or current['email']

        self.students[student_id] = {
            "name": name,
            "age": age,
            "grade": grade,
            "email": email
        }
        self._save_data()
        print(f" Student ID '{student_id}' updated successfully!")
        return True

    def delete_student(self, student_id):
        """Deletes a student record by ID."""
        if student_id not in self.students:
            print(f" Error: Student ID '{student_id}' not found.")
            return False

        confirm = input(f"Are you sure you want to delete {self.students[student_id]['name']}? (y/n): ").lower()
        if confirm == 'y':
            del self.students[student_id]
            self._save_data()
            print(f" Student ID '{student_id}' deleted successfully.")
            return True
        print(" Deletion canceled.")
        return False

    def view_all_students(self):
        """Displays all student records in a clean tabular format."""
        if not self.students:
            print(" No student records found.")
            return

        print("\n" + "="*70)
        print(f"{'ID':<10} | {'Name':<20} | {'Age':<5} | {'Grade':<10} | {'Email':<20}")
        print("="*70)
        for s_id, info in self.students.items():
            print(f"{s_id:<10} | {info['name']:<20} | {info['age']:<5} | {info['grade']:<10} | {info['email']:<20}")
        print("="*70 + "\n")


def main():
    sms = StudentManagementSystem()

    while True:
        print("\n --- Student Management System ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()

        if choice == '1':
            print("\n Add New Student")
            s_id = input("Enter Student ID: ").strip()
            if not s_id: 
                print("ID cannot be empty."); continue
            name = input("Enter Name: ").strip()
            try:
                age = int(input("Enter Age: ").strip())
            except ValueError:
                print(" Invalid input: Age must be an integer."); continue
            grade = input("Enter Grade/Class (e.g., A, 10th): ").strip()
            email = input("Enter Email: ").strip()
            
            sms.add_student(s_id, name, age, grade, email)

        elif choice == '2':
            print("\n Update Student Record")
            s_id = input("Enter Student ID to update: ").strip()
            sms.update_student(s_id)

        elif choice == '3':
            print("\n Delete Student Record")
            s_id = input("Enter Student ID to delete: ").strip()
            sms.delete_student(s_id)

        elif choice == '4':
            sms.view_all_students()

        elif choice == '5':
            print(" Exiting system. Goodbye!")
            break
        else:
            print(" Invalid choice! Please select between 1 and 5.")

if __name__ == "__main__":
    main()