
from utils.db import initialize_database
from utils.operations import (
    add_student,
    view_all_students,
    search_student,
    update_student,
    delete_student
)


def print_banner():
    print("\n" + "═" * 50)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("      Python + MySQL | CRUD Project")
    print("═" * 50)


def print_menu():
    print("\n  ┌─────────────────────────────────┐")
    print("  │         MAIN MENU               │")
    print("  ├─────────────────────────────────┤")
    print("  │  1. Add Student                 │")
    print("  │  2. View All Students           │")
    print("  │  3. Search Student by ID        │")
    print("  │  4. Update Student Details      │")
    print("  │  5. Delete Student              │")
    print("  │  6. Exit                        │")
    print("  └─────────────────────────────────┘")


def main():
    print_banner()
    print("\n  Connecting to database...")
    initialize_database()

    while True:
        print_menu()
        choice = input("\n  Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("\n  Thank you for using Student Management System!")
            print("  Goodbye!\n")
            break
        else:
            print("\n  [!] Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()