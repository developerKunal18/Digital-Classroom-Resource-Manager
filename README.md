# Digital Classroom Resource Manager

A Python-based application for managing classroom learning resources,
student registrations, resource issuing, returns, and overdue records.

## Features

- Add, update, view, and delete classroom resources.
- Register and manage student records.
- Issue resources to registered students.
- Record resource returns.
- Track available and issued quantities.
- Search resources by title, category, and subject.
- Identify overdue resources.
- View individual student borrowing history.
- Generate dashboard summaries.
- Export borrowing records to CSV.
- Store information using JSON files.

## Technologies Used

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- Date and Time Handling

## Project Structure

```text
Classroom_Resource_Manager/
│
├── data/
│   ├── resources.json
│   ├── students.json
│   └── issue_records.json
│
├── reports/
│   └── .gitkeep
│
├── resource_manager/
│   ├── __init__.py
│   ├── storage.py
│   └── manager.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the project directory

```bash
cd Classroom_Resource_Manager
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Run the application

```bash
python main.py
```

No external packages are required.

## Application Workflow

1. Add classroom resources with their category, subject,
   quantity, and storage location.
2. Register students using their name, roll number,
   department, and email.
3. Select a resource and student to issue a copy.
4. Enter the expected return date.
5. Return the resource using its issue ID.
6. Check overdue resources and student borrowing history.
7. Export the borrowing report as a CSV file.

## Example

Add a resource:

```text
Resource title: Python Programming
Category: Textbook
Subject: Python
Total quantity: 10
Storage location: Computer Lab
```

Register a student:

```text
Student name: Rahul Sharma
Roll number: 101
Department: Computer Engineering
Email: rahul@example.com
```

Issue a resource:

```text
Enter resource ID: RESOURCE_ID
Enter student ID: STUDENT_ID
Enter due date (YYYY-MM-DD): 2027-01-05
```

The application creates an issue record and decreases
the available resource quantity.

## CSV Report

The exported report is saved at:

```text
reports/issue_report.csv
```

It includes student details, resource details, issue dates,
due dates, return dates, and issue status.

## Data Storage

The application stores information locally in JSON files:

- `resources.json` — classroom resource records.
- `students.json` — registered student records.
- `issue_records.json` — issue and return history.

These files are created automatically when the application runs.

## Future Improvements

- Add a graphical interface using Tkinter.
- Add teacher and administrator login.
- Send automatic return-date reminders.
- Generate PDF reports.
- Add resource reservation functionality.
- Add department-wise resource reports.
- Integrate a MySQL database.

## Learning Outcomes

This project demonstrates practical use of Python classes,
functions, JSON file handling, CSV export, exception handling,
data validation, unique identifiers, and date calculations.
