# modules/marks_management.py

from tkinter import ttk
import customtkinter as ctk
from tkinter import messagebox
from database import connect_db


class MarksManagement:

    def __init__(self, parent):

        self.parent = parent

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

        # =========================
        # TITLE
        # =========================

        title = ctk.CTkLabel(
            self.frame,
            text="Marks Management System",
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

        self.subject_entry = ctk.CTkEntry(
            form_frame,
            width=250,
            placeholder_text="Subject Name"
        )
        self.subject_entry.grid(row=0, column=1, padx=10, pady=10)

        self.internal_entry = ctk.CTkEntry(
            form_frame,
            width=200,
            placeholder_text="Internal Marks"
        )
        self.internal_entry.grid(row=1, column=0, padx=10, pady=10)

        self.practical_entry = ctk.CTkEntry(
            form_frame,
            width=200,
            placeholder_text="Practical Marks"
        )
        self.practical_entry.grid(row=1, column=1, padx=10, pady=10)

        self.theory_entry = ctk.CTkEntry(
            form_frame,
            width=200,
            placeholder_text="Theory Marks"
        )
        self.theory_entry.grid(row=1, column=2, padx=10, pady=10)

        self.remarks_entry = ctk.CTkEntry(
            form_frame,
            width=500,
            placeholder_text="Remarks"
        )
        self.remarks_entry.grid(
            row=2,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

        # =========================
        # BUTTON FRAME
        # =========================

        button_frame = ctk.CTkFrame(self.frame)
        button_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(
            button_frame,
            text="Add Marks",
            command=self.add_marks
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Update Marks",
            command=self.update_marks
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete Marks",
            command=self.delete_marks
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Clear",
            command=self.clear_form
        ).pack(side="left", padx=5)

        self.search_entry = ctk.CTkEntry(
            button_frame,
            width=250,
            placeholder_text="Search Roll No"
        )
        self.search_entry.pack(side="right", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Search",
            command=self.search_marks
        ).pack(side="right", padx=5)

        # =========================
        # TABLE
        # =========================

        table_frame = ctk.CTkFrame(self.frame)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        columns = (
            "ID",
            "Roll No",
            "Subject",
            "Internal",
            "Practical",
            "Theory",
            "Total",
            "Grade"
        )

        self.marks_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.marks_table.heading(
                col,
                text=col
            )

            self.marks_table.column(
                col,
                width=120
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.marks_table.yview
        )

        self.marks_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.marks_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.marks_table.bind(
            "<<TreeviewSelect>>",
            self.select_marks
        )

        self.load_marks()
# =========================
# CALCULATE GRADE
# =========================

    def calculate_grade(self, total):

        if total >= 90:
            return "A+"

        elif total >= 80:
            return "A"

        elif total >= 70:
            return "B+"

        elif total >= 60:
            return "B"

        elif total >= 50:
            return "C"

        elif total >= 40:
            return "D"

        else:
            return "F"

    # =========================
    # LOAD MARKS
    # =========================

    def load_marks(self):

        for row in self.marks_table.get_children():
            self.marks_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                marks_id,
                roll_no,
                subject_name,
                internal_marks,
                practical_marks,
                theory_marks,
                total_marks,
                grade
                FROM marks
                ORDER BY marks_id DESC
            """)

            rows = cursor.fetchall()

            for row in rows:

                self.marks_table.insert(
                    "",
                    "end",
                    values=row
                )

            conn.close()

        except Exception as e:

            print(e)

    # =========================
    # ADD MARKS
    # =========================

    def add_marks(self):

        try:

            internal = float(self.internal_entry.get())
            practical = float(self.practical_entry.get())
            theory = float(self.theory_entry.get())

            total = internal + practical + theory

            grade = self.calculate_grade(total)

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO marks
                (
                    roll_no,
                    subject_name,
                    internal_marks,
                    practical_marks,
                    theory_marks,
                    total_marks,
                    grade,
                    remarks
                )
                VALUES
                (%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                self.roll_entry.get(),
                self.subject_entry.get(),
                internal,
                practical,
                theory,
                total,
                grade,
                self.remarks_entry.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                f"Marks Added Successfully\nGrade: {grade}"
            )

            self.clear_form()
            self.load_marks()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # SEARCH MARKS
    # =========================

    def search_marks(self):

        keyword = self.search_entry.get()

        for row in self.marks_table.get_children():
            self.marks_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                marks_id,
                roll_no,
                subject_name,
                internal_marks,
                practical_marks,
                theory_marks,
                total_marks,
                grade
                FROM marks
                WHERE roll_no LIKE %s
            """,
            (
                f"%{keyword}%",
            ))

            rows = cursor.fetchall()

            for row in rows:

                self.marks_table.insert(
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
    # UPDATE MARKS
    # =========================

    def update_marks(self):

        selected = self.marks_table.focus()

        if not selected:
            return

        record = self.marks_table.item(selected)["values"]

        if not record:
            return

        marks_id = record[0]

        try:

            internal = float(self.internal_entry.get())
            practical = float(self.practical_entry.get())
            theory = float(self.theory_entry.get())

            total = internal + practical + theory

            grade = self.calculate_grade(total)

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE marks
                SET
                roll_no=%s,
                subject_name=%s,
                internal_marks=%s,
                practical_marks=%s,
                theory_marks=%s,
                total_marks=%s,
                grade=%s,
                remarks=%s
                WHERE marks_id=%s
            """,
            (
                self.roll_entry.get(),
                self.subject_entry.get(),
                internal,
                practical,
                theory,
                total,
                grade,
                self.remarks_entry.get(),
                marks_id
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Marks Updated Successfully"
            )

            self.load_marks()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # DELETE MARKS
    # =========================

    def delete_marks(self):

        selected = self.marks_table.focus()

        if not selected:
            return

        record = self.marks_table.item(selected)["values"]

        if not record:
            return

        marks_id = record[0]

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete This Record?"
        )

        if not confirm:
            return

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM marks WHERE marks_id=%s",
                (marks_id,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Record Deleted Successfully"
            )

            self.clear_form()
            self.load_marks()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # SELECT RECORD
    # =========================

    def select_marks(self, event):

        selected = self.marks_table.focus()

        if not selected:
            return

        record = self.marks_table.item(selected)["values"]

        if not record:
            return

        self.clear_form()

        self.roll_entry.insert(0, record[1])
        self.subject_entry.insert(0, record[2])

        self.internal_entry.insert(0, record[3])
        self.practical_entry.insert(0, record[4])
        self.theory_entry.insert(0, record[5])

    # =========================
    # CLEAR FORM
    # =========================

    def clear_form(self):

        self.roll_entry.delete(0, "end")
        self.subject_entry.delete(0, "end")

        self.internal_entry.delete(0, "end")
        self.practical_entry.delete(0, "end")
        self.theory_entry.delete(0, "end")

        self.remarks_entry.delete(0, "end")