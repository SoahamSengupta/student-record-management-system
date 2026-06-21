# Student Record Management System

A console-based Student Record Management System developed using Python and MySQL. The application allows users to manage student records through CRUD operations and perform basic academic analysis.

## Features

- Add Student
- View All Students
- Update Student Details
- Delete Student
- Search Student by ID
- Display Top Performer
- Calculate Average Marks
- Exception Handling for Database Errors

## Technologies Used

- Python
- MySQL
- mysql-connector-python

## Database Schema

Table: students

| Column | Type |
|----------|----------|
| student_id | INT (Primary Key, Auto Increment) |
| name | VARCHAR(100) |
| email | VARCHAR(100) UNIQUE |
| course | VARCHAR(100) |
| marks | DECIMAL(5,2) |

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Execute schema.sql in MySQL Workbench

4. Update database credentials in database.py

5. Run the application

```bash
python main.py
```

## Project Structure

student-record-management-system/

├── main.py

├── database.py

├── schema.sql

├── requirements.txt

└── README.md

## Future Enhancements

- GUI using Tkinter
- Export Student Data to CSV
- Authentication System
- Course-wise Student Filtering