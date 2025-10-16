from tkinter import *
from tkinter import ttk
import tkinter.messagebox
import mysql.connector
from tkinter import messagebox
import tkinter
import datetime


class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1550x800+0+0")

        # ================= Variables =================
        self.member_var = StringVar()
        self.prn_var = StringVar()
        self.id_var = StringVar()
        self.firstname_var = StringVar()
        self.lastname_var = StringVar()
        self.address1_var = StringVar()
        self.address2_var = StringVar()
        self.postcode_var = StringVar()
        self.mobile_var = StringVar()
        self.bookid_var = StringVar()
        self.booktitle_var = StringVar()
        self.auther_var = StringVar()
        self.dateborrowed_var = StringVar()
        self.datedue_var = StringVar()
        self.daysonbook_var = StringVar()
        self.latereturnfine_var = StringVar()
        self.dateoverdue_var = StringVar()
        self.finalprice_var = StringVar()

        # ================= Label Title =================
        LblTitle = Label(self.root, text="LIBRARY MANAGEMENT SYSTEM", bg="POWDER BLUE", fg="green", bd=17,
                         relief=RIDGE, font=("times new roman", 50, "bold"), padx=2, pady=6)
        LblTitle.pack(side=TOP, fill=X)

        # ================= DATA FRAME =================
        frame = Frame(self.root, bd=10, relief=RIDGE, padx=20, bg="powder blue")
        frame.place(x=0, y=120, width=1358, height=395)

        dataframeleft = LabelFrame(frame, text="Library membership information", bg="powder blue", fg="green",
                                   bd=10, relief=RIDGE, font=("TIMES NEW ROMAN", 15))
        dataframeleft.place(x=0, y=4, width=850, height=360)

        # ========== Left Form Inputs ==========
        lblMember = Label(dataframeleft, font=("arial", 12, "bold"), text="Member Type", padx=2, pady=6, bg="powder blue")
        lblMember.grid(row=0, column=0, sticky=W)
        comMember = ttk.Combobox(dataframeleft, textvariable=self.member_var, state="readonly",
                                 font=("arial", 12, "bold"), width=27)
        comMember['value'] = ("Admin Staff", "Lecturer", "Student")
        comMember.current(0)
        comMember.grid(row=0, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="PRN No:", padx=2, bg="powder blue").grid(row=1, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.prn_var, font=("arial", 13, "bold"), width=29).grid(row=1, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="ID/Roll No:", padx=2, pady=4, bg="powder blue").grid(row=2, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.id_var, font=("arial", 13, "bold"), width=29).grid(row=2, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="First Name", padx=2, pady=6, bg="powder blue").grid(row=3, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.firstname_var, font=("arial", 13, "bold"), width=29).grid(row=3, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="Last Name", padx=2, pady=6, bg="powder blue").grid(row=4, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.lastname_var, font=("arial", 13, "bold"), width=29).grid(row=4, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="Address 1", padx=2, pady=6, bg="powder blue").grid(row=5, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.address1_var, font=("arial", 13, "bold"), width=29).grid(row=5, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="Address 2", padx=2, pady=6, bg="powder blue").grid(row=6, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.address2_var, font=("arial", 13, "bold"), width=29).grid(row=6, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="Post Code", padx=2, pady=4, bg="powder blue").grid(row=7, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.postcode_var, font=("arial", 13, "bold"), width=29).grid(row=7, column=1)

        Label(dataframeleft, font=("arial", 12, "bold"), text="Mobile", padx=2, pady=6, bg="powder blue").grid(row=8, column=0, sticky=W)
        Entry(dataframeleft, textvariable=self.mobile_var, font=("arial", 13, "bold"), width=29).grid(row=8, column=1)

        lblBookId=Label (dataframeleft, font=("arial", 12, "bold"), text="Book Id:", padx=2,bg="powder blue")
        lblBookId.grid(row=0,column=2, sticky=W)
        txtBookId=Entry (dataframeleft, textvariable=self.bookid_var,font=("arial", 12, "bold"), width=29)
        txtBookId.grid(row=0,column=3)

        lblBookTitle=Label (dataframeleft, font=("arial", 12, "bold"), text="Book Title:", padx=2, pady =6, bg="powder blue")
        lblBookTitle.grid(row=1,column=2, sticky=W)
        txtBookTitle=Entry (dataframeleft,textvariable=self.booktitle_var, font=("arial", 12, "bold"), width=29)
        txtBookTitle.grid(row=1,column=3)

        lblAuther=Label (dataframeleft, font=("arial", 12, "bold"),text="Author Name:", padx=2, pady=6, bg="powder blue")
        lblAuther.grid(row=2,column=2, sticky=W)
        txtAuther =Entry (dataframeleft,textvariable=self.auther_var, font=("arial", 12, "bold"), width=29)
        txtAuther.grid(row=2,column=3)

        lb1DateBorrowed=Label (dataframeleft, font=("arial", 12, "bold"),text="Date Borrowed:", padx=2,pady=6,bg="powder blue")
        lb1DateBorrowed.grid(row=3,column=2,sticky=W)
        txtDateBorrowed=Entry (dataframeleft, textvariable=self.dateborrowed_var,font=("arial", 12, "bold"), width=29)
        txtDateBorrowed.grid(row=3,column=3,sticky=W)

        lblDateDue=Label (dataframeleft, font=("arial", 12, "bold"), text="Date Due:", padx=2, pady=6, bg="powder blue")
        lblDateDue.grid(row=4,column=2, sticky=W)
        txtDateDue =Entry (dataframeleft, textvariable=self.datedue_var,font=("arial", 12, "bold"), width=29)
        txtDateDue.grid(row=4,column=3)

        lb1DaysOnBook=Label (dataframeleft, font=("arial", 12, "bold"), text="Days On Book:", padx=2, pady=6,bg="powder blue")
        lb1DaysOnBook.grid(row=5,column=2, sticky=W)
        txtDaysOnBook=Entry (dataframeleft,textvariable=self.daysonbook_var, font=("arial", 12, "bold"), width=29)
        txtDaysOnBook.grid(row=5,column=3)

        lblLateReturnFine=Label (dataframeleft, font=("arial", 12, "bold"), text="Late Return Fine:", padx=2, pady=6,bg="powder blue")
        lblLateReturnFine.grid(row=6,column=2,sticky=W)
        txtLateReturnFine=Entry (dataframeleft, textvariable=self.latereturnfine_var,font=("arial", 12, "bold"), width=29)
        txtLateReturnFine.grid(row=6,column=3)

        lblLateReturnFine=Label (dataframeleft, font=("arial", 12, "bold"), text="Date Over Due:", padx=2, pady=6,bg="powder blue")
        lblLateReturnFine.grid(row=7,column=2,sticky=W)
        txtLateReturnFine=Entry (dataframeleft,textvariable=self.dateoverdue_var, font=("arial", 12, "bold"), width=29)
        txtLateReturnFine.grid(row=7,column=3)

        lblActualPrice=Label(dataframeleft, font=("arial", 12, "bold"), text="Actual Price:", padx=2, pady=6, bg="powder blue")
        lblActualPrice.grid(row=8,column=2, sticky=W)
        txtActualPrice=Entry (dataframeleft,textvariable=self.finalprice_var, font=("arial", 12, "bold"), width=29)
        txtActualPrice.grid(row=8,column=3)


        # ===== Right Frame - Book Details =====
        DataFrameRight = LabelFrame(frame, text="BOOK DETAILS", bg="powder blue", fg="green", bd=10, relief=RIDGE,
                                    font=("times new roman", 16, "bold"))
        DataFrameRight.place(x=860, y=4, width=450, height=360)

        self.txtBox = Text(DataFrameRight, font=("times new roman", 10), width=30, height=20, padx=2, pady=6)
        self.txtBox.grid(row=0, column=2)

        ListScrollbar = Scrollbar(DataFrameRight)
        ListScrollbar.grid(row=0, column=1, sticky="ns")

        ListBooks = ['Python Programming', 'DBMS', 'Web Tech.', "Computer Networking", 'Python CookBook',
                     "Computer Graphics", "Harry Potter-I", "Harry Potter-II", 'Harry Potter-III', "Harry Potter-IV",
                     "Harry Potter-V", "Harry Potter-VI", "Harry Potter-VII", "Harry Potter-VIII", "Atomic Habits"]
        
        def SelectBook(event=""):
            value=str(listBox.get(listBox.curselection()))
            x=value
            if(x=='Python Programming'):
                self.bookid_var.set("BKID00001")
                self.booktitle_var.set("Python programming")
                self.auther_var.set("Dr.Carynthia")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.799")

            elif(x=='DBMS'):
                self.bookid_var.set("BKID00002")
                self.booktitle_var.set("Database System Concepts")
                self.auther_var.set("Dr.Sunita")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.899")

            elif(x=='Web Tech.'):
                self.bookid_var.set("BKID00003")
                self.booktitle_var.set("Web Technology")
                self.auther_var.set("Dr.Gauri")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.799")

            elif(x=='Computer Networking'):
                self.bookid_var.set("BKID00004")
                self.booktitle_var.set("Computer Networking")
                self.auther_var.set("Dr.Pooja")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.659")

            elif(x=='Python CookBook'):
                self.bookid_var.set("BKID00006")
                self.booktitle_var.set("Python CookBook")
                self.auther_var.set("Dr.O'Reilly")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.2,280")

            elif(x=='Computer Graphics'):
                self.bookid_var.set("BKID00007")
                self.booktitle_var.set("Concepts of Computer Graphics")
                self.auther_var.set("Dr.Prerna")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.659")

            elif(x=='Harry Potter-I'):
                self.bookid_var.set("BKID00008")
                self.booktitle_var.set("Philosopher's Stone")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-II'):
                self.bookid_var.set("BKID00009")
                self.booktitle_var.set("Chamber of secrets")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-III'):
                self.bookid_var.set("BKID00010")
                self.booktitle_var.set("Prisoner of Azkaban")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-IV'):
                self.bookid_var.set("BKID00011")
                self.booktitle_var.set("Goblet of Fire")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-V'):
                self.bookid_var.set("BKID00012")
                self.booktitle_var.set("Order of the Pheonix")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-VI'):
                self.bookid_var.set("BKID00013")
                self.booktitle_var.set("Half-Blood Prince")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-VII'):
                self.bookid_var.set("BKID00014")
                self.booktitle_var.set("Deathly Hoallows")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Harry Potter-VIII'):
                self.bookid_var.set("BKID00015")
                self.booktitle_var.set("The Cursed Child")
                self.auther_var.set("J.K.Rowling")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.370")

            elif(x=='Atomic Habits'):
                self.bookid_var.set("BKID00016")
                self.booktitle_var.set("Atomic Habits")
                self.auther_var.set("James Clear")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook_var.set(15)
                self.latereturnfine_var.set("Rs.50")
                self.dateoverdue_var.set("NO")
                self.finalprice_var.set("Rs.767")

        listBox = Listbox(DataFrameRight, font=("arial", 15), width=19, height=13)
        listBox.grid(row=0, column=0, padx=4)
        listBox.bind("<<ListboxSelect>>", lambda e: self.SelectBook(listBox))
        ListScrollbar.config(command=listBox.yview)

        for item in ListBooks:
            listBox.insert(END, item)

        # ===== Buttons =====
        FrameButton = Frame(self.root, bd=10, relief=RIDGE, padx=20, bg="Powder blue")
        FrameButton.place(x=0, y=515, width=1358, height=65)

        Button(FrameButton, command=self.add_data, text="ADD DATA", font=("times new roman", 16, "bold"), width=17, bg="blue", fg="white").grid(row=0, column=0)
        Button(FrameButton, command=self.showData, text="SHOW DATA", font=("times new roman", 16, "bold"), width=17, bg="blue", fg="white").grid(row=0, column=1)
        Button(FrameButton, command=self.update, text="UPDATE", font=("times new roman", 16, "bold"), width=17, bg="blue", fg="white").grid(row=0, column=2)
        Button(FrameButton, command=self.delete, text="DELETE", font=("times new roman", 16, "bold"), width=17, bg="blue", fg="white").grid(row=0, column=3)
        Button(FrameButton, command=self.reset, text="RESET", font=("times new roman", 16, "bold"), width=17, bg="blue", fg="white").grid(row=0, column=4)
        Button(FrameButton, command=self.iExit, text="EXIT", font=("times new roman", 16, "bold"), width=17, bg="blue", fg="white").grid(row=0, column=5)

        # ===== Table =====
        FrameDetails = Frame(self.root, bd=10, relief=RIDGE, padx=20, bg="Powder blue")
        FrameDetails.place(x=0, y=575, width=1358, height=195)

        Table_Frame = Frame(FrameDetails, bd=5, relief=RIDGE, bg="Powder blue")
        Table_Frame.place(x=0, y=2, width=1300, height=100)

        xscroll = ttk.Scrollbar(Table_Frame, orient=HORIZONTAL)
        yscroll = ttk.Scrollbar(Table_Frame, orient=VERTICAL)

        self.library_table = ttk.Treeview(Table_Frame, columns=("membertype", "prnno", "rollid", "firstname", "lastname",
            "address1", "address2", "postid", "mobile", "bookid", "booktitle", "author",
            "dateborrowed", "datedue", "daysonbook", "latereturnfine", "dateoverdue", "finalprice"),
            xscrollcommand=xscroll.set, yscrollcommand=yscroll.set)

        xscroll.pack(side=BOTTOM, fill=X)
        yscroll.pack(side=RIGHT, fill=Y)
        xscroll.config(command=self.library_table.xview)
        yscroll.config(command=self.library_table.yview)

        headings = ["Member Type", "PRN No", "Roll ID", "First Name", "Last Name", "Address1", "Address2",
                    "PostID", "Mobile", "Book ID", "Book Title", "Author", "Date Borrowed",
                    "Date Due", "Days on Book", "Late Return Fine", "Date Overdue", "Final Price"]

        for col, head in zip(self.library_table["columns"], headings):
            self.library_table.heading(col, text=head)
            self.library_table.column(col, width=100)

        self.library_table["show"] = "headings"
        self.library_table.pack(fill=BOTH, expand=1)
        self.library_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    # ========== Your full SelectBook logic here ==========
    def SelectBook(self, listBox):
        try:
            value = str(listBox.get(listBox.curselection()))
        except:
            return
        today = datetime.datetime.today()
        due = today + datetime.timedelta(days=15)
        self.dateborrowed_var.set(today.strftime("%d-%m-%Y"))
        self.datedue_var.set(due.strftime("%d-%m-%Y"))
        self.daysonbook_var.set(15)
        self.latereturnfine_var.set("Rs.50")
        self.dateoverdue_var.set("NO")

        books = {
            'Python Programming': ("BKID00001", "Python programming", "Dr.Carynthia", "Rs.799"),
            'DBMS': ("BKID00002", "Database System Concepts", "Dr.Sunita", "Rs.899"),
            'Web Tech.': ("BKID00003", "Web Technology", "Dr.Gauri", "Rs.799"),
            'Computer Networking': ("BKID00004", "Computer Networking", "Dr.Pooja", "Rs.659"),
            'Python CookBook': ("BKID00006", "Python CookBook", "Dr.O'Reilly", "Rs.2280"),
            'Computer Graphics': ("BKID00007", "Concepts of Computer Graphics", "Dr.Prerna", "Rs.659"),
            'Harry Potter-I': ("BKID00008", "Philosopher's Stone", "J.K.Rowling", "Rs.370"),
            'Harry Potter-II': ("BKID00009", "Chamber of Secrets", "J.K.Rowling", "Rs.370"),
            'Harry Potter-III': ("BKID00010", "Prisoner of Azkaban", "J.K.Rowling", "Rs.370"),
            'Harry Potter-IV': ("BKID00011", "Goblet of Fire", "J.K.Rowling", "Rs.370"),
            'Harry Potter-V': ("BKID00012", "Order of the Phoenix", "J.K.Rowling", "Rs.370"),
            'Harry Potter-VI': ("BKID00013", "Half-Blood Prince", "J.K.Rowling", "Rs.370"),
            'Harry Potter-VII': ("BKID00014", "Deathly Hallows", "J.K.Rowling", "Rs.370"),
            'Harry Potter-VIII': ("BKID00015", "The Cursed Child", "J.K.Rowling", "Rs.370"),
            'Atomic Habits': ("BKID00016", "Atomic Habits", "James Clear", "Rs.767")
        }
        if value in books:
            self.bookid_var.set(books[value][0])
            self.booktitle_var.set(books[value][1])
            self.auther_var.set(books[value][2])
            self.finalprice_var.set(books[value][3])

    # ===== CRUD Methods =====
    def add_data(self):
        conn = mysql.connector.connect(host="localhost", username=" ", password=" ", database=" ")
        my_cursor = conn.cursor()
        my_cursor.execute("""INSERT INTO library (MemberType, PRN_NO, ROLL_ID, FirstName, LastName, Address1, Address2,
            PostID, Mobile, Bookid, booktitle, Author, DateBorrowed, DateDue, daysonbook,
            latereturnfine, dateoverdue, finalprice)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""", (
            self.member_var.get(), self.prn_var.get(), self.id_var.get(), self.firstname_var.get(),
            self.lastname_var.get(), self.address1_var.get(), self.address2_var.get(),
            self.postcode_var.get(), self.mobile_var.get(), self.bookid_var.get(),
            self.booktitle_var.get(), self.auther_var.get(), self.dateborrowed_var.get(),
            self.datedue_var.get(), self.daysonbook_var.get(), self.latereturnfine_var.get(),
            self.dateoverdue_var.get(), self.finalprice_var.get()))
        conn.commit()
        self.fetch_data()
        conn.close()
        messagebox.showinfo("Success", "Member inserted successfully")

    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Aaryan@2005", database="LMS")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM library")
        rows = my_cursor.fetchall()
        self.library_table.delete(*self.library_table.get_children())
        for row in rows:
            self.library_table.insert("", END, values=row)
        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.library_table.focus()
        content = self.library_table.item(cursor_row)
        row = content['values']
        if row:
            self.member_var.set(row[0]); self.prn_var.set(row[1]); self.id_var.set(row[2])
            self.firstname_var.set(row[3]); self.lastname_var.set(row[4])
            self.address1_var.set(row[5]); self.address2_var.set(row[6]); self.postcode_var.set(row[7])
            self.mobile_var.set(row[8]); self.bookid_var.set(row[9]); self.booktitle_var.set(row[10])
            self.auther_var.set(row[11]); self.dateborrowed_var.set(row[12]); self.datedue_var.set(row[13])
            self.daysonbook_var.set(row[14]); self.latereturnfine_var.set(row[15]); self.dateoverdue_var.set(row[16])
            self.finalprice_var.set(row[17])

    def update(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Aaryan@2005", database="LMS")
        my_cursor = conn.cursor()
        my_cursor.execute("""UPDATE library SET MemberType=%s, ROLL_ID=%s, FirstName=%s, LastName=%s,
            Address1=%s, Address2=%s, PostID=%s, Mobile=%s, Bookid=%s, booktitle=%s, Author=%s,
            DateBorrowed=%s, DateDue=%s, daysonbook=%s, latereturnfine=%s, dateoverdue=%s, finalprice=%s
            WHERE PRN_NO=%s""", (
            self.member_var.get(), self.id_var.get(), self.firstname_var.get(), self.lastname_var.get(),
            self.address1_var.get(), self.address2_var.get(), self.postcode_var.get(), self.mobile_var.get(),
            self.bookid_var.get(), self.booktitle_var.get(), self.auther_var.get(), self.dateborrowed_var.get(),
            self.datedue_var.get(), self.daysonbook_var.get(), self.latereturnfine_var.get(),
            self.dateoverdue_var.get(), self.finalprice_var.get(), self.prn_var.get()))
        conn.commit()
        self.fetch_data()
        self.reset()
        conn.close()
        messagebox.showinfo("Success", "Member updated successfully")

    def delete(self):
        if not self.prn_var.get():
            messagebox.showerror("Error", "Select a member to delete")
            return
        conn = mysql.connector.connect(host="localhost", username="root", password="Aaryan@2005", database="LMS")
        my_cursor = conn.cursor()
        my_cursor.execute("DELETE FROM library WHERE PRN_NO=%s", (self.prn_var.get(),))
        conn.commit()
        self.fetch_data()
        self.reset()
        conn.close()
        messagebox.showinfo("Success", "Member deleted")

    def showData(self):
        self.txtBox.delete("1.0", END)
        details = [
            ("Member Type", self.member_var.get()), ("PRN No", self.prn_var.get()), ("ID No", self.id_var.get()),
            ("First Name", self.firstname_var.get()), ("Last Name", self.lastname_var.get()),
            ("Address1", self.address1_var.get()), ("Address2", self.address2_var.get()),
            ("Post Code", self.postcode_var.get()), ("Mobile", self.mobile_var.get()),
            ("Book Id", self.bookid_var.get()), ("Book Title", self.booktitle_var.get()), ("Author", self.auther_var.get()),
            ("Date Borrowed", self.dateborrowed_var.get()), ("Date Due", self.datedue_var.get()),
            ("Days On Book", self.daysonbook_var.get()), ("Late Return Fine", self.latereturnfine_var.get()),
            ("Date Overdue", self.dateoverdue_var.get()), ("Final Price", self.finalprice_var.get())
        ]
        for label, value in details:
            self.txtBox.insert(END, f"{label}:\t\t{value}\n")

    def reset(self):
        for var in [self.member_var, self.prn_var, self.id_var, self.firstname_var, self.lastname_var,
                    self.address1_var, self.address2_var, self.postcode_var, self.mobile_var, self.bookid_var,
                    self.booktitle_var, self.auther_var, self.dateborrowed_var, self.datedue_var,
                    self.daysonbook_var, self.latereturnfine_var, self.dateoverdue_var, self.finalprice_var]:
            var.set("")
        self.txtBox.delete("1.0", END)

    def iExit(self):
        if tkinter.messagebox.askyesno("Library Management System", "Do You Want To Exit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    obj = LibraryManagementSystem(root)
    root.mainloop()
