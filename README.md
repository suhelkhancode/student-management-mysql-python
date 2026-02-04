# Student Management System (Python & MySQL)

A console-based application to manage student records with persistent storage. This project demonstrates the integration of Python with a relational database using the `mysql-connector-python` library.

## 🚀 Features
* **Full CRUD Operations**: Create, Read, Update, and Delete student records directly from the CLI.
* **Database Persistence**: All data is stored in a MySQL database, ensuring it survives application restarts.
* **Error Handling**: Implements try-except blocks for robust database connection management.

## 🛠️ Tech Stack
* **Language**: Python
* **Database**: MySQL
* **Driver**: `mysql-connector-python`

## 📊 Database Schema
The system manages a `students` table with the following attributes:
| Field | Type | Description |
| :--- | :--- | :--- |
| **id** | INT | Primary Key (Auto-increment) |
| **name** | VARCHAR | Student Full Name |
| **age** | INT | Student Age |
| **gender**| VARCHAR | Gender Identity |
| **roll_number**| INT | Academic Roll Number |

## 💻 How to Use
1. **Setup Database**: Run the provided `setup_db.sql` in your MySQL Workbench or Shell.
2. **Install Dependencies**:
   ```bash
   pip install mysql-connector-python