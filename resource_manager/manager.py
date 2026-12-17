import csv
from datetime import date
from pathlib import Path
from uuid import uuid4

from .storage import load_data, save_data


class ClassroomResourceManager:
    def __init__(self):
        self.resources = load_data("resources.json")
        self.students = load_data("students.json")
        self.issues = load_data("issue_records.json")

    def _save_resources(self):
        save_data("resources.json", self.resources)

    def _save_students(self):
        save_data("students.json", self.students)

    def _save_issues(self):
        save_data("issue_records.json", self.issues)

    @staticmethod
    def _required(value, field_name):
        value = str(value).strip()
        if not value:
            raise ValueError(f"{field_name} is required.")
        return value

    @staticmethod
    def _find_record(records, record_id, record_name):
        for record in records:
            if record["id"] == record_id:
                return record
        raise ValueError(f"{record_name} not found.")

    @staticmethod
    def _parse_date(value):
        try:
            return date.fromisoformat(value)
        except (TypeError, ValueError):
            raise ValueError("Date must be in YYYY-MM-DD format.")

    def add_resource(self, title, category, subject, quantity, location):
        title = self._required(title, "Title")
        category = self._required(category, "Category")
        subject = self._required(subject, "Subject")
        location = self._required(location, "Location")

        try:
            quantity = int(quantity)
        except (TypeError, ValueError):
            raise ValueError("Quantity must be a whole number.")

        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")

        resource = {
            "id": uuid4().hex[:8].upper(),
            "title": title,
            "category": category,
            "subject": subject,
            "total_quantity": quantity,
            "available_quantity": quantity,
            "location": location,
            "created_at": date.today().isoformat()
        }

        self.resources.append(resource)
        self._save_resources()
        return resource

    def update_resource(self, resource_id, title, category,
                        subject, total_quantity, location):
        resource = self._find_record(
            self.resources, resource_id, "Resource"
        )

        title = self._required(title, "Title")
        category = self._required(category, "Category")
        subject = self._required(subject, "Subject")
        location = self._required(location, "Location")

        try:
            total_quantity = int(total_quantity)
        except (TypeError, ValueError):
            raise ValueError("Quantity must be a whole number.")

        issued_quantity = (
            resource["total_quantity"] - resource["available_quantity"]
        )

        if total_quantity < issued_quantity or total_quantity < 1:
            raise ValueError(
                f"Total quantity cannot be less than {issued_quantity} "
                "currently issued copies."
            )

        resource.update({
            "title": title,
            "category": category,
            "subject": subject,
            "total_quantity": total_quantity,
            "available_quantity": total_quantity - issued_quantity,
            "location": location
        })

        self._save_resources()
        return resource

    def delete_resource(self, resource_id):
        resource = self._find_record(
            self.resources, resource_id, "Resource"
        )

        if resource["available_quantity"] != resource["total_quantity"]:
            raise ValueError(
                "Cannot delete a resource while copies are issued."
            )

        self.resources.remove(resource)
        self._save_resources()

    def register_student(self, name, roll_number, department, email):
        name = self._required(name, "Student name")
        roll_number = self._required(roll_number, "Roll number")
        department = self._required(department, "Department")
        email = self._required(email, "Email")

        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Enter a valid email address.")

        if any(
            student["roll_number"].lower() == roll_number.lower()
            for student in self.students
        ):
            raise ValueError("This roll number is already registered.")

        student = {
            "id": uuid4().hex[:8].upper(),
            "name": name,
            "roll_number": roll_number,
            "department": department,
            "email": email
        }

        self.students.append(student)
        self._save_students()
        return student

    def issue_resource(self, resource_id, student_id, due_date):
        resource = self._find_record(
            self.resources, resource_id, "Resource"
        )
        self._find_record(self.students, student_id, "Student")

        due = self._parse_date(due_date)

        if due < date.today():
            raise ValueError("Due date cannot be in the past.")

        if resource["available_quantity"] <= 0:
            raise ValueError("No copies of this resource are available.")

        issue = {
            "id": uuid4().hex[:8].upper(),
            "resource_id": resource_id,
            "student_id": student_id,
            "issue_date": date.today().isoformat(),
            "due_date": due.isoformat(),
            "return_date": None,
            "status": "Issued"
        }

        resource["available_quantity"] -= 1
        self.issues.append(issue)

        self._save_resources()
        self._save_issues()
        return issue

    def return_resource(self, issue_id):
        issue = self._find_record(
            self.issues, issue_id, "Issue record"
        )

        if issue["status"] == "Returned":
            raise ValueError("This resource has already been returned.")

        resource = self._find_record(
            self.resources, issue["resource_id"], "Resource"
        )

        issue["status"] = "Returned"
        issue["return_date"] = date.today().isoformat()
        resource["available_quantity"] += 1

        self._save_resources()
        self._save_issues()
        return issue

    def get_resources(self):
        return sorted(
            self.resources,
            key=lambda item: item["title"].lower()
        )

    def get_students(self):
        return sorted(
            self.students,
            key=lambda item: item["name"].lower()
        )

    def search_resources(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return self.get_resources()

        return [
            resource for resource in self.resources
            if keyword in resource["title"].lower()
            or keyword in resource["category"].lower()
            or keyword in resource["subject"].lower()
        ]

    def get_active_issues(self):
        return [
            issue for issue in self.issues
            if issue["status"] == "Issued"
        ]

    def get_overdue_issues(self):
        today = date.today()

        return [
            issue for issue in self.get_active_issues()
            if self._parse_date(issue["due_date"]) < today
        ]

    def get_student_history(self, student_id):
        self._find_record(self.students, student_id, "Student")

        return [
            issue for issue in self.issues
            if issue["student_id"] == student_id
        ]

    def get_summary(self):
        total_copies = sum(
            resource["total_quantity"] for resource in self.resources
        )
        available_copies = sum(
            resource["available_quantity"] for resource in self.resources
        )

        return {
            "resource_types": len(self.resources),
            "total_copies": total_copies,
            "available_copies": available_copies,
            "issued_copies": total_copies - available_copies,
            "registered_students": len(self.students),
            "active_issues": len(self.get_active_issues()),
            "overdue_issues": len(self.get_overdue_issues())
        }

    def export_issues_csv(self):
        reports_dir = Path(__file__).resolve().parent.parent / "reports"
        reports_dir.mkdir(exist_ok=True)

        file_path = reports_dir / "issue_report.csv"

        students = {s["id"]: s for s in self.students}
        resources = {r["id"]: r for r in self.resources}

        fields = [
            "issue_id", "student_name", "roll_number",
            "resource_title", "subject", "issue_date",
            "due_date", "return_date", "status"
        ]

        with file_path.open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for issue in self.issues:
                student = students.get(issue["student_id"], {})
                resource = resources.get(issue["resource_id"], {})

                writer.writerow({
                    "issue_id": issue["id"],
                    "student_name": student.get("name", "Unknown"),
                    "roll_number": student.get("roll_number", ""),
                    "resource_title": resource.get("title", "Deleted"),
                    "subject": resource.get("subject", ""),
                    "issue_date": issue["issue_date"],
                    "due_date": issue["due_date"],
                    "return_date": issue["return_date"] or "",
                    "status": issue["status"]
                })

        return file_path
