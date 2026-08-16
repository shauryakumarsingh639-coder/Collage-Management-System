# modules/attendance_management.py

from tkinter import ttk
import customtkinter as ctk
from tkinter import messagebox
from datetime import date
from database import connect_db


class AttendanceManagement:

    def __init__(self, parent):

        self.parent = parent

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

        # =========================
        # TITLE
        # =========================

        title = ctk.CTkLabel(
            self.frame,
            text="Attendance Management System",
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

        self.date_entry = ctk.CTkEntry(
            form_frame,
            width=250
        )
        self.date_entry.grid(row=0, column=1, padx=10, pady=10)

        self.date_entry.insert(0, str(date.today()))

        self.status_menu = ctk.CTkOptionMenu(
            form_frame,
            values=[
                "Present",
                "Absent",
                "Leave"
            ]
        )
        self.status_menu.grid(row=0, column=2, padx=10, pady=10)

        self.remarks_entry = ctk.CTkEntry(
            form_frame,
            width=400,
            placeholder_text="Remarks"
        )
        self.remarks_entry.grid(
            row=1,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

        # =========================
        # BUTTONS
        # =========================

        button_frame = ctk.CTkFrame(self.frame)
        button_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(
            button_frame,
            text="Mark Attendance",
            command=self.mark_attendance
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete Record",
            command=self.delete_attendance
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Refresh",
            command=self.load_attendance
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
            command=self.search_attendance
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
            "Date",
            "Status",
            "Remarks"
        )

        self.attendance_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.attendance_table.heading(
                col,
                text=col
            )

            self.attendance_table.column(
                col,
                width=150
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.attendance_table.yview
        )

        self.attendance_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.attendance_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.load_attendance()

    # =========================
    # LOAD ATTENDANCE
    # =========================

    def load_attendance(self):

        for row in self.attendance_table.get_children():
            self.attendance_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                attendance_id,
                roll_no,
                attendance_date,
                status,
                remarks
                FROM attendance
                ORDER BY attendance_id DESC
            """)

            rows = cursor.fetchall()

            for row in rows:

                self.attendance_table.insert(
                    "",
                    "end",
                    values=row
                )

            conn.close()

        except Exception as e:
            print(e)

    # =========================
    # MARK ATTENDANCE
    # =========================

    def mark_attendance(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO attendance
                (
                    roll_no,
                    attendance_date,
                    status,
                    remarks
                )
                VALUES (%s,%s,%s,%s)
            """,
            (
                self.roll_entry.get(),
                self.date_entry.get(),
                self.status_menu.get(),
                self.remarks_entry.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Attendance Marked Successfully"
            )

            self.load_attendance()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # SEARCH
    # =========================

    def search_attendance(self):

        keyword = self.search_entry.get()

        for row in self.attendance_table.get_children():
            self.attendance_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                attendance_id,
                roll_no,
                attendance_date,
                status,
                remarks
                FROM attendance
                WHERE roll_no LIKE %s
            """,
            (
                f"%{keyword}%",
            ))

            rows = cursor.fetchall()

            for row in rows:

                self.attendance_table.insert(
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
    # DELETE
    # =========================

    def delete_attendance(self):

        selected = self.attendance_table.focus()

        if not selected:
            return

        record = self.attendance_table.item(selected)["values"]

        if not record:
            return

        attendance_id = record[0]

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete Attendance Record?"
        )

        if not confirm:
            return

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM attendance WHERE attendance_id=%s",
                (attendance_id,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Attendance Deleted"
            )

            self.load_attendance()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )