from reportlab.pdfgen import canvas
from tkinter import filedialog
import customtkinter as ctk
from tkinter import messagebox
from database import connect_db


class ReportsManagement:
    def export_pdf(self):

        try:

            file_path = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF Files", "*.pdf")]
            )

            if not file_path:
                return

            pdf = canvas.Canvas(file_path)

            text = self.output_box.get(
                "1.0",
                "end"
            )

            y = 800

            for line in text.split("\n"):

                pdf.drawString(
                    50,
                    y,
                    line
                )

                y -= 20

                if y < 50:

                    pdf.showPage()
                    y = 800

            pdf.save()

            messagebox.showinfo(
                "Success",
                "PDF Exported Successfully"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def __init__(self, parent):

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            self.frame,
            text="Reports Center",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=20)

        button_frame = ctk.CTkFrame(self.frame)
        button_frame.pack(pady=20)

        ctk.CTkButton(
            button_frame,
            text="Student Report",
            width=220,
            command=self.student_report
        ).pack(pady=10)

        ctk.CTkButton(
            button_frame,
            text="Faculty Report",
            width=220,
            command=self.faculty_report
        ).pack(pady=10)

        ctk.CTkButton(
            button_frame,
            text="Attendance Report",
            width=220,
            command=self.attendance_report
        ).pack(pady=10)

        ctk.CTkButton(
            button_frame,
            text="Marks Report",
            width=220,
            command=self.marks_report
        ).pack(pady=10)

        ctk.CTkButton(
            button_frame,
            text="Fees Report",
            width=220,
            command=self.fees_report
        ).pack(pady=10)

        self.output_box = ctk.CTkTextbox(
            self.frame,
            width=900,
            height=300
        )
        self.output_box.pack(
            padx=20,
            pady=20,
            fill="both",
            expand=True
        )

        ctk.CTkButton(
            button_frame,
            text="College Summary",
            width=220,
            command=self.summary_report
        ).pack(pady=10)

        ctk.CTkButton(
            button_frame,
            text="Export PDF",
            width=220,
            command=self.export_pdf
        ).pack(pady=10)

    # =========================
    # STUDENT REPORT
    # =========================

    def student_report(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM students"
            )

            total_students = cursor.fetchone()[0]

            cursor.execute("""
                SELECT
                roll_no,
                full_name,
                course
                FROM students
                LIMIT 20
            """)

            students = cursor.fetchall()

            conn.close()

            self.output_box.delete("1.0", "end")

            report = "\n===== STUDENT REPORT =====\n\n"
            report += f"Total Students : {total_students}\n\n"

            for student in students:

                report += (
                    f"Roll: {student[0]} | "
                    f"Name: {student[1]} | "
                    f"Course: {student[2]}\n"
                )

            self.output_box.insert(
                "end",
                report
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def faculty_report(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM faculty"
            )

            total_faculty = cursor.fetchone()[0]

            cursor.execute("""
                SELECT
                employee_id,
                full_name,
                department
                FROM faculty
                LIMIT 20
            """)

            faculty = cursor.fetchall()

            conn.close()

            self.output_box.delete("1.0", "end")

            report = "\n===== FACULTY REPORT =====\n\n"
            report += f"Total Faculty : {total_faculty}\n\n"

            for row in faculty:

                report += (
                    f"Employee ID: {row[0]} | "
                    f"Name: {row[1]} | "
                    f"Department: {row[2]}\n"
                )

            self.output_box.insert(
                "end",
                report
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # ATTENDANCE REPORT
    # =========================

    def attendance_report(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM attendance"
            )

            total = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*)
                FROM attendance
                WHERE status='Present'
            """)

            present = cursor.fetchone()[0]

            percentage = 0

            if total > 0:

                percentage = round(
                    (present / total) * 100,
                    2
                )

            conn.close()

            self.output_box.delete("1.0", "end")

            report = "\n===== ATTENDANCE REPORT =====\n\n"
            report += f"Total Records : {total}\n"
            report += f"Present       : {present}\n"
            report += f"Attendance %  : {percentage}%\n"

            self.output_box.insert(
                "end",
                report
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =========================
    # MARKS REPORT
    # =========================

    def marks_report(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM marks"
            )

            total_records = cursor.fetchone()[0]

            cursor.execute("""
                SELECT
                roll_no,
                subject_name,
                total_marks,
                grade
                FROM marks
                LIMIT 20
            """)

            rows = cursor.fetchall()

            conn.close()

            self.output_box.delete("1.0", "end")

            report = "\n===== MARKS REPORT =====\n\n"
            report += f"Total Records : {total_records}\n\n"

            for row in rows:

                report += (
                    f"Roll: {row[0]} | "
                    f"Subject: {row[1]} | "
                    f"Marks: {row[2]} | "
                    f"Grade: {row[3]}\n"
                )

            self.output_box.insert(
                "end",
                report
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    # =========================
    # FEES REPORT
    # =========================

    def fees_report(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                COUNT(*),
                IFNULL(SUM(total_fee),0),
                IFNULL(SUM(paid_fee),0),
                IFNULL(SUM(due_fee),0)
                FROM fees
            """)

            result = cursor.fetchone()

            total_records = result[0]
            total_fee = result[1]
            paid_fee = result[2]
            due_fee = result[3]

            conn.close()

            self.output_box.delete("1.0", "end")

            report = "\n===== FEES REPORT =====\n\n"
            report += f"Total Records : {total_records}\n"
            report += f"Total Fee     : ₹{total_fee}\n"
            report += f"Collected Fee : ₹{paid_fee}\n"
            report += f"Pending Fee   : ₹{due_fee}\n"

            self.output_box.insert(
                "end",
                report
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    # =========================
    # OVERALL SUMMARY REPORT
    # =========================

    def summary_report(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("SELECT COUNT(*) FROM students")
            students = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM faculty")
            faculty = cursor.fetchone()[0]

            cursor.execute("""
                SELECT IFNULL(SUM(due_fee),0)
                FROM fees
            """)
            due_fee = cursor.fetchone()[0]

            conn.close()

            self.output_box.delete("1.0", "end")

            report = "\n===== COLLEGE SUMMARY =====\n\n"
            report += f"Total Students : {students}\n"
            report += f"Total Faculty  : {faculty}\n"
            report += f"Pending Fees   : ₹{due_fee}\n"

            self.output_box.insert(
                "end",
                report
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )