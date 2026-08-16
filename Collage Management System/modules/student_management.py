from tkinter import filedialog
import os
from tkinter import ttk
import customtkinter as ctk
from tkinter import messagebox
from database import connect_db


class StudentManagement:

    def __init__(self, parent):

        self.parent = parent

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

    def upload_photo(self):

        file_path = filedialog.askopenfilename(
            title="Select Student Photo",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if file_path:

            self.photo_path = file_path

            filename = os.path.basename(file_path)

            self.photo_label.configure(
                text=filename
            )

    def __init__(self, parent):

        self.parent = parent

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

        # =========================
        # TITLE
        # =========================
        title = ctk.CTkLabel(
            self.frame,
            text="Student Management System",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=10)

        # =========================
        # FORM FRAME
        # =========================
        form_frame = ctk.CTkFrame(self.frame)
        form_frame.pack(fill="x", padx=20, pady=10)

        self.roll_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Roll Number"
        )
        self.roll_entry.grid(row=0, column=0, padx=10, pady=10)

        self.name_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Full Name"
        )
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        self.gender_menu = ctk.CTkOptionMenu(
            form_frame,
            values=["Male", "Female", "Other"]
        )
        self.gender_menu.grid(row=0, column=2, padx=10, pady=10)

        self.email_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Email"
        )
        self.email_entry.grid(row=1, column=0, padx=10, pady=10)

        self.phone_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Phone Number"
        )
        self.phone_entry.grid(row=1, column=1, padx=10, pady=10)

        self.course_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Course"
        )
        self.course_entry.grid(row=1, column=2, padx=10, pady=10)

        self.sem_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Semester"
        )
        self.sem_entry.grid(row=2, column=0, padx=10, pady=10)

        self.address_entry = ctk.CTkEntry(
            form_frame,
            width=520,
            placeholder_text="Address"
        )
        self.address_entry.grid(
            row=2,
            column=1,
            columnspan=2,
            padx=10,
            pady=10
        )
        self.photo_path = ""

        ctk.CTkButton(
            form_frame,
            text="Upload Photo",
            command=self.upload_photo
        ).grid(row=3, column=0, pady=10)

        self.photo_label = ctk.CTkLabel(
            form_frame,
            text="No Photo Selected"
        )
        self.photo_label.grid(row=3, column=1, padx=10)
        # =========================
        # BUTTONS
        # =========================
        button_frame = ctk.CTkFrame(self.frame)
        button_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(
            button_frame,
            text="Add Student",
            command=self.add_student
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Update Student",
            command=self.update_student
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete Student",
            command=self.delete_student
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Clear",
            command=self.clear_form
        ).pack(side="left", padx=5)

        self.search_entry = ctk.CTkEntry(
            button_frame,
            width=250,
            placeholder_text="Search Roll No or Name"
        )
        self.search_entry.pack(side="right", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Search",
            command=self.search_student
        ).pack(side="right", padx=5)

        # =========================
        # TABLE
        # =========================
        table_frame = ctk.CTkFrame(self.frame)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = (
            "Roll No",
            "Name",
            "Gender",
            "Email",
            "Phone",
            "Course",
            "Semester",
            "Address"
        )

        self.student_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.student_table.heading(col, text=col)
            self.student_table.column(col, width=120)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.student_table.yview
        )

        self.student_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.student_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.student_table.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

        self.load_students()

    # ===================================
    # LOAD STUDENTS
    # ===================================

    def load_students(self):

        for item in self.student_table.get_children():
            self.student_table.delete(item)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                roll_no,
                full_name,
                gender,
                email,
                phone,
                course,
                semester,
                address
                FROM students
            """)

            rows = cursor.fetchall()

            for row in rows:
                self.student_table.insert(
                    "",
                    "end",
                    values=row
                )

            conn.close()

        except Exception as e:
            print(e)

    # ===================================
    # ADD STUDENT
    # ===================================

    def add_student(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO students
                (
                    roll_no,
                    full_name,
                    gender,
                    email,
                    phone,
                    course,
                    semester,
                    address
                )
                VALUES
                (%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                self.roll_entry.get(),
                self.name_entry.get(),
                self.gender_menu.get(),
                self.email_entry.get(),
                self.phone_entry.get(),
                self.course_entry.get(),
                self.sem_entry.get(),
                self.address_entry.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Student Added Successfully"
            )

            self.clear_form()
            self.load_students()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ===================================
    # UPDATE STUDENT
    # ===================================

    def update_student(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE students
                SET
                full_name=%s,
                gender=%s,
                email=%s,
                phone=%s,
                course=%s,
                semester=%s,
                address=%s
                WHERE roll_no=%s
            """,
            (
                self.name_entry.get(),
                self.gender_menu.get(),
                self.email_entry.get(),
                self.phone_entry.get(),
                self.course_entry.get(),
                self.sem_entry.get(),
                self.address_entry.get(),
                self.roll_entry.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Student Updated Successfully"
            )

            self.load_students()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ===================================
    # DELETE STUDENT
    # ===================================

    def delete_student(self):

        roll = self.roll_entry.get()

        if not roll:
            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete this student?"
        )

        if not confirm:
            return

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM students WHERE roll_no=%s",
                (roll,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Student Deleted Successfully"
            )

            self.clear_form()
            self.load_students()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ===================================
    # SEARCH STUDENT
    # ===================================

    def search_student(self):

        keyword = self.search_entry.get()

        for item in self.student_table.get_children():
            self.student_table.delete(item)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                roll_no,
                full_name,
                gender,
                email,
                phone,
                course,
                semester,
                address
                FROM students
                WHERE roll_no LIKE %s
                OR full_name LIKE %s
            """,
            (
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            rows = cursor.fetchall()

            for row in rows:
                self.student_table.insert(
                    "",
                    "end",
                    values=row
                )

            conn.close()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ===================================
    # TABLE SELECT
    # ===================================

    def select_student(self, event):

        selected = self.student_table.focus()

        if not selected:
            return

        data = self.student_table.item(selected)["values"]

        if not data:
            return

        self.clear_form()

        self.roll_entry.insert(0, data[0])
        self.name_entry.insert(0, data[1])
        self.gender_menu.set(data[2])
        self.email_entry.insert(0, data[3])
        self.phone_entry.insert(0, data[4])
        self.course_entry.insert(0, data[5])
        self.sem_entry.insert(0, data[6])
        self.address_entry.insert(0, data[7])

    # ===================================
    # CLEAR FORM
    # ===================================

    def clear_form(self):

        self.roll_entry.delete(0, "end")
        self.name_entry.delete(0, "end")
        self.email_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.course_entry.delete(0, "end")
        self.sem_entry.delete(0, "end")
        self.address_entry.delete(0, "end")

        self.gender_menu.set("Male")