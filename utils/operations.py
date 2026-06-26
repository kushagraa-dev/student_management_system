
from utils.db import get_connection


def add_student():
    print("\n" + "─" * 40)
    print("  ADD NEW STUDENT")
    print("─" * 40)

    name   = input("  Enter Name   : ").strip()
    age    = input("  Enter Age    : ").strip()
    branch = input("  Enter Branch : ").strip()
    email  = input("  Enter Email  : ").strip()

    if not all([name, age, branch, email]):
        print("\n  [!] All fields are required. Student not added.")
        return

    if not age.isdigit() or not (1 <= int(age) <= 100):
        print("\n  [!] Age must be a number between 1 and 100.")
        return

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        sql    = "INSERT INTO students (name, age, branch, email) VALUES (%s, %s, %s, %s)"
        values = (name, int(age), branch, email)
        cursor.execute(sql, values)
        connection.commit()
        print(f"\n  [✓] Student '{name}' added successfully! (ID: {cursor.lastrowid})")
    except Exception as e:
        if "Duplicate entry" in str(e):
            print(f"\n  [!] A student with email '{email}' already exists.")
        else:
            print(f"\n  [ERROR] Could not add student: {e}")
    finally:
        cursor.close()
        connection.close()


def view_all_students():
    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students ORDER BY id")
        rows = cursor.fetchall()

        print("\n" + "─" * 75)
        print("  ALL STUDENTS")
        print("─" * 75)

        if not rows:
            print("  No students found. Add some students first!")
        else:
            print(f"  {'ID':<5} {'Name':<20} {'Age':<5} {'Branch':<20} {'Email':<25}")
            print("  " + "-" * 73)
            for row in rows:
                print(f"  {row[0]:<5} {row[1]:<20} {row[2]:<5} {row[3]:<20} {row[4]:<25}")

        print("─" * 75)
        print(f"  Total students: {len(rows)}")
    except Exception as e:
        print(f"\n  [ERROR] Could not fetch students: {e}")
    finally:
        cursor.close()
        connection.close()


def search_student():
    print("\n" + "─" * 40)
    print("  SEARCH STUDENT BY ID")
    print("─" * 40)

    student_id = input("  Enter Student ID: ").strip()

    if not student_id.isdigit():
        print("\n  [!] ID must be a number.")
        return

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        row = cursor.fetchone()

        if row:
            print("\n  ── Student Found ──────────────────────")
            print(f"  ID     : {row[0]}")
            print(f"  Name   : {row[1]}")
            print(f"  Age    : {row[2]}")
            print(f"  Branch : {row[3]}")
            print(f"  Email  : {row[4]}")
            print("  ───────────────────────────────────────")
        else:
            print(f"\n  [!] No student found with ID {student_id}.")
    except Exception as e:
        print(f"\n  [ERROR] Search failed: {e}")
    finally:
        cursor.close()
        connection.close()


def update_student():
    print("\n" + "─" * 40)
    print("  UPDATE STUDENT DETAILS")
    print("─" * 40)

    student_id = input("  Enter Student ID to update: ").strip()

    if not student_id.isdigit():
        print("\n  [!] ID must be a number.")
        return

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        row = cursor.fetchone()

        if not row:
            print(f"\n  [!] No student found with ID {student_id}.")
            return

        print(f"\n  Current data for ID {row[0]}:")
        print(f"  Name: {row[1]}  |  Age: {row[2]}  |  Branch: {row[3]}  |  Email: {row[4]}")
        print("\n  (Press Enter to keep current value)\n")

        new_name   = input(f"  New Name   [{row[1]}]: ").strip() or row[1]
        new_age    = input(f"  New Age    [{row[2]}]: ").strip() or str(row[2])
        new_branch = input(f"  New Branch [{row[3]}]: ").strip() or row[3]
        new_email  = input(f"  New Email  [{row[4]}]: ").strip() or row[4]

        if not new_age.isdigit() or not (1 <= int(new_age) <= 100):
            print("\n  [!] Invalid age entered.")
            return

        sql = "UPDATE students SET name=%s, age=%s, branch=%s, email=%s WHERE id=%s"
        cursor.execute(sql, (new_name, int(new_age), new_branch, new_email, student_id))
        connection.commit()

        if cursor.rowcount > 0:
            print(f"\n  [✓] Student ID {student_id} updated successfully!")
        else:
            print(f"\n  [!] No changes were made.")
    except Exception as e:
        if "Duplicate entry" in str(e):
            print(f"\n  [!] That email is already used by another student.")
        else:
            print(f"\n  [ERROR] Update failed: {e}")
    finally:
        cursor.close()
        connection.close()


def delete_student():
    print("\n" + "─" * 40)
    print("  DELETE STUDENT")
    print("─" * 40)

    student_id = input("  Enter Student ID to delete: ").strip()

    if not student_id.isdigit():
        print("\n  [!] ID must be a number.")
        return

    connection = get_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT name FROM students WHERE id = %s", (student_id,))
        row = cursor.fetchone()

        if not row:
            print(f"\n  [!] No student found with ID {student_id}.")
            return

        confirm = input(f"\n  Are you sure you want to delete '{row[0]}'? (yes/no): ").strip().lower()

        if confirm != "yes":
            print("\n  [!] Delete cancelled.")
            return

        cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
        connection.commit()
        print(f"\n  [✓] Student '{row[0]}' (ID: {student_id}) deleted successfully.")
    except Exception as e:
        print(f"\n  [ERROR] Delete failed: {e}")
    finally:
        cursor.close()
        connection.close()