## 📚 Library Management System 

A robust and user-friendly desktop application for managing library records, built with Python's native GUI toolkit, Tkinter, and a MySQL database backend.
This project is a comprehensive Library Management System designed to handle the core operations of a library. It provides a clean graphical user interface for librarians to manage member data, track book borrowing, and maintain records efficiently. The system performs full CRUD (Create, Read, Update, Delete) operations on a dedicated MySQL database.

---

## 🚀 Features

- 👥 **Member Information** : Add, update, and view detailed member information, including member type, name, address, and mobile number.
- 📖 **Book Issuing** : A simple interface to select a book from a predefined list, which automatically populates borrowing details like Book ID, title, author, and price.
- 📅 **Date Management** : Automatically calculates and sets the 'Date Borrowed' and 'Date Due' (15-day period).
- 💾 **Persistent Storage** : All records are securely stored in a MySQL database.
- 📊 **Data Table Display** : All library records are fetched and displayed in a clear, scrollable table.
- 🖱️ **Easy Editing** : Simply click on any record in the table to load its details into the form for quick updates or deletion.
- 📋 **Details Display** : A "Show Data" feature that presents a neat summary of the selected member and book in a text box.
- 🔒 **CRUD Operations** : Full functionality to Add, Show, Update, and Delete library records.

--- 

## 🛠️ Tech Stack

- **Language** : Python 3
- **GUI Library** : Tkinter
- **Database** : MySQL
- **MySQL Connector** : mysql-connector-python library

---

## ⚙️ Getting Started

- Follow these instructions to set up and run the project on your local machine.

**1. Prerequisites**
Make sure you have the following installed:
- Python 3.7 or newer
- MySQL Server

**2. Install Dependencies**
This project requires the mysql-connector-python library.
- pip install mysql-connector-python

**3. Database Setup**
You need to set up the MySQL database and the required table before running the application.
- a. Connect to MySQL: Open your MySQL client (e.g., MySQL Workbench or the command line) and log in as an administrator.
- b. Create the Database:
{ SQL
CREATE DATABASE LMS;
}
- c. Use the Database:
{ SQL
USE LMS;
}
- d. Create the library Table: Execute the following SQL command to create the table that matches the application's structure.
{ SQL
CREATE TABLE library (
    MemberType VARCHAR(255),
    PRN_NO VARCHAR(255) PRIMARY KEY,
    ROLL_ID VARCHAR(255),
    FirstName VARCHAR(255),
    LastName VARCHAR(255),
    Address1 VARCHAR(255),
    Address2 VARCHAR(255),
    PostID VARCHAR(255),
    Mobile VARCHAR(255),
    Bookid VARCHAR(255),
    booktitle VARCHAR(255),
    Author VARCHAR(255),
    DateBorrowed VARCHAR(255),
    DateDue VARCHAR(255),
    daysonbook INT,
    latereturnfine VARCHAR(255),
    dateoverdue VARCHAR(255),
    finalprice VARCHAR(255)

);
}

**4. Configure Database Credentials**

**5. Run the Application**
Once the setup is complete, run the Python script from your terminal:

---

## 📝 Usage Guide

- **Add Member** : Fill member & book details → Click ADD DATA
- **Show Records** : Display all members → Click SHOW DATA
- **Update Records** : Select member → Modify → Click UPDATE
- **Delete Records** : Select member → Click DELETE
- **Reset Form** : Clears all fields → Click RESET
- **Exit Application**: Click EXIT

- **Tip**: Selecting a book from the list auto-fills ID, Author, Price, Borrowed & Due Dates, Fine, and Overdue Status.

---

## ✨ Future Enhancements

- Search/filter functionality for books and members.
- Export transactions to PDF or Excel.
- Multi-user authentication & roles.
- Barcode scanner integration for books & members.
- Modern GUI with ttkbootstrap or PyQt5.
