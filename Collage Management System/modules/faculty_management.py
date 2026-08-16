# modules/faculty_management.py

from tkinter import ttk, filedialog
import customtkinter as ctk
from tkinter import messagebox
from database import connect_db
import os


class FacultyManagement:

    def __init__(self, parent):

        self.parent = parent
        self.photo_path = ""

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

        # =========================
        # TITLE
        # =========================

        title = ctk.CTkLabel(
            self.frame,
            text="Faculty Management System",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=10)

        # =========================
        # FORM FRAME
        # =========================

        form_frame = ctk.CTkFrame(self.frame)
        form_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # ROW 1

        self.emp_id_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Employee ID"
        )
        self.emp_id_entry.grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

        self.name_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Full Name"
        )
        self.name_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        self.gender_menu = ctk.CTkOptionMenu(
            form_frame,
            values=["Male", "Female", "Other"]
        )
        self.gender_menu.grid(
            row=0,
            column=2,
            padx=10,
            pady=10
        )

        # ROW 2

        self.department_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Department"
        )
        self.department_entry.grid(
            row=1,
            column=0,
            padx=10,
            pady=10
        )

        self.designation_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Designation"
        )
        self.designation_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        self.qualification_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Qualification"
        )
        self.qualification_entry.grid(
            row=1,
            column=2,
            padx=10,
            pady=10
        )

        # ROW 3

        self.email_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Email"
        )
        self.email_entry.grid(
            row=2,
            column=0,
            padx=10,
            pady=10
        )

        self.phone_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Phone Number"
        )
        self.phone_entry.grid(
            row=2,
            column=1,
            padx=10,
            pady=10
        )

        self.salary_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Salary"
        )
        self.salary_entry.grid(
            row=2,
            column=2,
            padx=10,
            pady=10
        )

        # ROW 4

        self.address_entry = ctk.CTkEntry(
            form_frame,
            width=520,
            placeholder_text="Address"
        )
        self.address_entry.grid(
            row=3,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

        ctk.CTkButton(
            form_frame,
            text="Upload Photo",
            command=self.upload_photo
        ).grid(
            row=3,
            column=2,
            padx=10,
            pady=10
        )

        self.photo_label = ctk.CTkLabel(
            form_frame,
            text="No Photo Selected"
        )

        self.photo_label.grid(
            row=4,
            column=0,
            columnspan=3,
            pady=5
        )

        # =========================
        # BUTTON FRAME
        # =========================

        button_frame = ctk.CTkFrame(self.frame)

        button_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        ctk.CTkButton(
            button_frame,
            text="Add Faculty",
            command=self.add_faculty
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            button_frame,
            text="Update Faculty",
            command=self.update_faculty
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            button_frame,
            text="Delete Faculty",
            command=self.delete_faculty
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            button_frame,
            text="Clear",
            command=self.clear_form
        ).pack(
            side="left",
            padx=5
        )

        self.search_entry = ctk.CTkEntry(
            button_frame,
            width=250,
            placeholder_text="Search Faculty"
        )

        self.search_entry.pack(
            side="right",
            padx=5
        )

        ctk.CTkButton(
            button_frame,
            text="Search",
            command=self.search_faculty
        ).pack(
            side="right",
            padx=5
        )

        # =========================
        # TABLE FRAME
        # =========================

        table_frame = ctk.CTkFrame(self.frame)

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        columns = (
            "Employee ID",
            "Name",
            "Department",
            "Designation",
            "Phone",
            "Salary"
        )

        self.faculty_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.faculty_table.heading(
                col,
                text=col
            )

            self.faculty_table.column(
                col,
                width=150
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.faculty_table.yview
        )

        self.faculty_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.faculty_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.faculty_table.bind(
            "<<TreeviewSelect>>",
            self.select_faculty
        )

        self.load_faculty()
    # =========================
# LOAD FACULTY
# =========================

    def load_faculty(self):

        for row in self.faculty_table.get_children():
            self.faculty_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                employee_id,
                full_name,
                department,
                designation,
                phone,
                salary
                FROM faculty
            """)

            rows = cursor.fetchall()

            for row in rows:

                self.faculty_table.insert(
                    "",
                    "end",
                    values=row
                )

            conn.close()

        except Exception as e:

            print(e)

    # =========================
    # ADD FACULTY
    # =========================

    def add_faculty(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO faculty
                (
                    employee_id,
                    full_name,
                    gender,
                    email,
                    phone,
                    department,
                    designation,
                    qualification,
                    salary,
                    address,
                    photo_path
                )
                VALUES
                (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                self.emp_id_entry.get(),
                self.name_entry.get(),
                self.gender_menu.get(),
                self.email_entry.get(),
                self.phone_entry.get(),
                self.department_entry.get(),
                self.designation_entry.get(),
                self.qualification_entry.get(),
                self.salary_entry.get(),
                self.address_entry.get(),
                self.photo_path
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Faculty Added Successfully"
            )

            self.clear_form()
            self.load_faculty()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # UPDATE FACULTY
    # =========================

    def update_faculty(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE faculty
                SET
                full_name=%s,
                gender=%s,
                email=%s,
                phone=%s,
                department=%s,
                designation=%s,
                qualification=%s,
                salary=%s,
                address=%s,
                photo_path=%s
                WHERE employee_id=%s
            """,
            (
                self.name_entry.get(),
                self.gender_menu.get(),
                self.email_entry.get(),
                self.phone_entry.get(),
                self.department_entry.get(),
                self.designation_entry.get(),
                self.qualification_entry.get(),
                self.salary_entry.get(),
                self.address_entry.get(),
                self.photo_path,
                self.emp_id_entry.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Faculty Updated Successfully"
            )

            self.load_faculty()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # DELETE FACULTY
    # =========================

    def delete_faculty(self):

        emp_id = self.emp_id_entry.get()

        if not emp_id:
            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete this faculty?"
        )

        if not confirm:
            return

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM faculty WHERE employee_id=%s",
                (emp_id,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Faculty Deleted Successfully"
            )

            self.clear_form()
            self.load_faculty()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # SEARCH FACULTY
    # =========================

    def search_faculty(self):

        keyword = self.search_entry.get()

        for row in self.faculty_table.get_children():
            self.faculty_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                employee_id,
                full_name,
                department,
                designation,
                phone,
                salary
                FROM faculty
                WHERE employee_id LIKE %s
                OR full_name LIKE %s
            """,
            (
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            rows = cursor.fetchall()

            for row in rows:

                self.faculty_table.insert(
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
        # =========================
# SELECT FACULTY
# =========================

    def select_faculty(self, event):

        selected = self.faculty_table.focus()

        if not selected:
            return

        data = self.faculty_table.item(selected)["values"]

        if not data:
            return

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                employee_id,
                full_name,
                gender,
                email,
                phone,
                department,
                designation,
                qualification,
                salary,
                address,
                photo_path
                FROM faculty
                WHERE employee_id=%s
            """, (data[0],))

            row = cursor.fetchone()

            conn.close()

            if row:

                self.clear_form()

                self.emp_id_entry.insert(0, row[0])
                self.name_entry.insert(0, row[1])
                self.gender_menu.set(row[2])

                self.email_entry.insert(0, row[3])
                self.phone_entry.insert(0, row[4])

                self.department_entry.insert(0, row[5])
                self.designation_entry.insert(0, row[6])

                self.qualification_entry.insert(0, row[7])

                self.salary_entry.insert(0, row[8])

                self.address_entry.insert(0, row[9])

                self.photo_path = row[10] if row[10] else ""

                if self.photo_path:
                    self.photo_label.configure(
                        text=os.path.basename(self.photo_path)
                    )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # CLEAR FORM
    # =========================

    def clear_form(self):

        self.emp_id_entry.delete(0, "end")
        self.name_entry.delete(0, "end")

        self.email_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")

        self.department_entry.delete(0, "end")
        self.designation_entry.delete(0, "end")

        self.qualification_entry.delete(0, "end")

        self.salary_entry.delete(0, "end")

        self.address_entry.delete(0, "end")

        self.gender_menu.set("Male")

        self.photo_path = ""

        self.photo_label.configure(
            text="No Photo Selected"
        )

    # =========================
    # UPLOAD PHOTO
    # =========================

    def upload_photo(self):

        file_path = filedialog.askopenfilename(
            title="Select Faculty Photo",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if file_path:

            self.photo_path = file_path

            self.photo_label.configure(
                text=os.path.basename(file_path)
            )

    # =========================
    # OPTIONAL REFRESH BUTTON
    # =========================

    def refresh_table(self):

        self.load_faculty()

    # =========================
    # OPTIONAL TOTAL FACULTY
    # =========================

    def get_total_faculty(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM faculty"
            )

            total = cursor.fetchone()[0]

            conn.close()

            return total

        except:
            return 0