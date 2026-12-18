import sys

from student import Student, StudentManagement

# Main Function
def console_main():

    obj = StudentManagement()

    while True:

        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            obj.add_student()

        elif choice == "2":
            obj.display_students()

        elif choice == "3":
            obj.search_student()

        elif choice == "4":
            obj.update_student()

        elif choice == "5":
            obj.delete_student()

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


def gui_main():
    import tkinter as tk

    from gui import StudentManagementGUI

    root = tk.Tk()
    StudentManagementGUI(root)
    root.mainloop()


def main():
    Student.load()
    if "--console" in sys.argv:
        console_main()
    else:
        gui_main()


if __name__ == "__main__":
    main()
