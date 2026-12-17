from resource_manager.manager import ClassroomResourceManager


manager = ClassroomResourceManager()


def line():
    print("-" * 65)


def show_resources():
    resources = manager.get_resources()

    line()
    print("CLASSROOM RESOURCES")
    line()

    if not resources:
        print("No resources found.")
        return

    for item in resources:
        print(
            f"ID: {item['id']} | {item['title']} | "
            f"{item['category']} | {item['subject']}"
        )
        print(
            f"Total: {item['total_quantity']} | "
            f"Available: {item['available_quantity']} | "
            f"Location: {item['location']}"
        )
        line()


def show_students():
    students = manager.get_students()

    line()
    print("REGISTERED STUDENTS")
    line()

    if not students:
        print("No students registered.")
        return

    for student in students:
        print(
            f"ID: {student['id']} | {student['name']} | "
            f"Roll No: {student['roll_number']} | "
            f"Department: {student['department']}"
        )


def add_resource():
    print("\nADD CLASSROOM RESOURCE")

    resource = manager.add_resource(
        input("Resource title: "),
        input("Category: "),
        input("Subject: "),
        input("Total quantity: "),
        input("Storage location: ")
    )

    print(f"Resource added successfully. ID: {resource['id']}")


def update_resource():
    show_resources()
    resource_id = input("Enter resource ID to update: ").strip()

    resource = next(
        (r for r in manager.resources if r["id"] == resource_id),
        None
    )

    if not resource:
        print("Resource not found.")
        return

    updated = manager.update_resource(
        resource_id,
        input(f"Title [{resource['title']}]: ") or resource["title"],
        input(f"Category [{resource['category']}]: ") or resource["category"],
        input(f"Subject [{resource['subject']}]: ") or resource["subject"],
        input(
            f"Total quantity [{resource['total_quantity']}]: "
        ) or resource["total_quantity"],
        input(f"Location [{resource['location']}]: ") or resource["location"]
    )

    print(f"Updated resource: {updated['title']}")


def delete_resource():
    show_resources()
    resource_id = input("Enter resource ID to delete: ").strip()
    manager.delete_resource(resource_id)
    print("Resource deleted successfully.")


def register_student():
    print("\nREGISTER STUDENT")

    student = manager.register_student(
        input("Student name: "),
        input("Roll number: "),
        input("Department: "),
        input("Email: ")
    )

    print(f"Student registered successfully. ID: {student['id']}")


def issue_resource():
    show_resources()
    show_students()

    resource_id = input("\nEnter resource ID: ").strip()
    student_id = input("Enter student ID: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    issue = manager.issue_resource(resource_id, student_id, due_date)

    print(f"Resource issued successfully. Issue ID: {issue['id']}")


def return_resource():
    active = manager.get_active_issues()

    line()
    print("ACTIVE ISSUES")
    line()

    if not active:
        print("No active issues.")
        return

    for issue in active:
        print(
            f"Issue ID: {issue['id']} | "
            f"Resource ID: {issue['resource_id']} | "
            f"Student ID: {issue['student_id']} | "
            f"Due: {issue['due_date']}"
        )

    issue_id = input("\nEnter issue ID to return: ").strip()
    manager.return_resource(issue_id)
    print("Resource returned successfully.")


def search_resources():
    keyword = input("Search by title, category, or subject: ")
    results = manager.search_resources(keyword)

    line()
    print("SEARCH RESULTS")
    line()

    if not results:
        print("No matching resources found.")
        return

    for resource in results:
        print(
            f"{resource['id']} | {resource['title']} | "
            f"{resource['subject']} | "
            f"Available: {resource['available_quantity']}"
        )


def show_overdue():
    overdue = manager.get_overdue_issues()

    line()
    print("OVERDUE RESOURCES")
    line()

    if not overdue:
        print("No overdue resources.")
        return

    for issue in overdue:
        print(
            f"Issue ID: {issue['id']} | "
            f"Student ID: {issue['student_id']} | "
            f"Resource ID: {issue['resource_id']} | "
            f"Due Date: {issue['due_date']}"
        )


def show_history():
    show_students()
    student_id = input("\nEnter student ID: ").strip()

    history = manager.get_student_history(student_id)

    line()
    print("STUDENT BORROWING HISTORY")
    line()

    if not history:
        print("No borrowing history found.")
        return

    for issue in history:
        print(
            f"Issue ID: {issue['id']} | "
            f"Resource ID: {issue['resource_id']} | "
            f"Issue Date: {issue['issue_date']} | "
            f"Due Date: {issue['due_date']} | "
            f"Status: {issue['status']}"
        )


def show_summary():
    summary = manager.get_summary()

    line()
    print("CLASSROOM RESOURCE SUMMARY")
    line()

    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def export_report():
    file_path = manager.export_issues_csv()
    print(f"CSV report exported successfully: {file_path}")


def menu():
    actions = {
        "1": add_resource,
        "2": show_resources,
        "3": update_resource,
        "4": delete_resource,
        "5": register_student,
        "6": show_students,
        "7": issue_resource,
        "8": return_resource,
        "9": search_resources,
        "10": show_overdue,
        "11": show_history,
        "12": show_summary,
        "13": export_report
    }

    while True:
        print("\n" + "=" * 65)
        print("       DIGITAL CLASSROOM RESOURCE MANAGER")
        print("=" * 65)

        print("1. Add Resource")
        print("2. View Resources")
        print("3. Update Resource")
        print("4. Delete Resource")
        print("5. Register Student")
        print("6. View Students")
        print("7. Issue Resource")
        print("8. Return Resource")
        print("9. Search Resources")
        print("10. View Overdue Resources")
        print("11. Student Borrowing History")
        print("12. Dashboard Summary")
        print("13. Export Issue Report")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Thank you for using Classroom Resource Manager.")
            break

        action = actions.get(choice)

        if not action:
            print("Invalid choice. Please try again.")
            continue

        try:
            action()
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    menu()
