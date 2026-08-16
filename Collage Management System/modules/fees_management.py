import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox
from database import connect_db


class FeesManagement:

    def __init__(self, parent):

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            self.frame,
            text="Fees Management",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=15)

        form = ctk.CTkFrame(self.frame)
        form.pack(fill="x", padx=20, pady=10)

        self.roll_entry = ctk.CTkEntry(
            form,
            placeholder_text="Roll No",
            width=200
        )
        self.roll_entry.grid(row=0, column=0, padx=10, pady=10)

        self.name_entry = ctk.CTkEntry(
            form,
            placeholder_text="Student Name",
            width=250
        )
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        self.course_entry = ctk.CTkEntry(
            form,
            placeholder_text="Course",
            width=200
        )
        self.course_entry.grid(row=0, column=2, padx=10, pady=10)

        self.sem_entry = ctk.CTkEntry(
            form,
            placeholder_text="Semester",
            width=200
        )
        self.sem_entry.grid(row=1, column=0, padx=10, pady=10)

        self.total_fee_entry = ctk.CTkEntry(
            form,
            placeholder_text="Total Fee",
            width=200
        )
        self.total_fee_entry.grid(row=1, column=1, padx=10, pady=10)

        self.paid_fee_entry = ctk.CTkEntry(
            form,
            placeholder_text="Paid Fee",
            width=200
        )
        self.paid_fee_entry.grid(row=1, column=2, padx=10, pady=10)

        button_frame = ctk.CTkFrame(self.frame)
        button_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(
            button_frame,
            text="Add Fee Record",
            command=self.add_fee
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Update Fee",
            command=self.update_fee
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete Fee",
            command=self.delete_fee
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Clear",
            command=self.clear_form
        ).pack(side="left", padx=5)

        self.search_entry = ctk.CTkEntry(
            button_frame,
            placeholder_text="Search Roll No",
            width=250
        )
        self.search_entry.pack(side="right", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Search",
            command=self.search_fee
        ).pack(side="right", padx=5)

        columns = (
            "ID",
            "Roll",
            "Name",
            "Course",
            "Semester",
            "Total",
            "Paid",
            "Due",
            "Status"
        )

        self.fee_table = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.fee_table.heading(col, text=col)
            self.fee_table.column(col, width=120)

        self.fee_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.fee_table.bind(
            "<<TreeviewSelect>>",
            self.select_fee
        )

        self.load_fees()
    
    def load_fees(self):

        for row in self.fee_table.get_children():
            self.fee_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                fee_id,
                roll_no,
                student_name,
                course,
                semester,
                total_fee,
                paid_fee,
                due_fee,
                status
                FROM fees
            """)

            rows = cursor.fetchall()

            for row in rows:
                self.fee_table.insert(
                    "",
                    "end",
                    values=row
                )

            conn.close()

        except Exception as e:
            print(e)


    def add_fee(self):

        try:

            total_fee = float(self.total_fee_entry.get())
            paid_fee = float(self.paid_fee_entry.get())

            due_fee = total_fee - paid_fee

            status = (
                "Paid"
                if due_fee <= 0
                else "Pending"
            )

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO fees
                (
                    roll_no,
                    student_name,
                    course,
                    semester,
                    total_fee,
                    paid_fee,
                    due_fee,
                    payment_date,
                    status
                )
                VALUES
                (%s,%s,%s,%s,%s,%s,%s,CURDATE(),%s)
            """,
            (
                self.roll_entry.get(),
                self.name_entry.get(),
                self.course_entry.get(),
                self.sem_entry.get(),
                total_fee,
                paid_fee,
                due_fee,
                status
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Fee Record Added"
            )

            self.clear_form()
            self.load_fees()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def update_fee(self):

        selected = self.fee_table.focus()

        if not selected:
            return

        fee_id = self.fee_table.item(selected)["values"][0]

        try:

            total_fee = float(self.total_fee_entry.get())
            paid_fee = float(self.paid_fee_entry.get())

            due_fee = total_fee - paid_fee

            status = (
                "Paid"
                if due_fee <= 0
                else "Pending"
            )

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE fees
                SET
                roll_no=%s,
                student_name=%s,
                course=%s,
                semester=%s,
                total_fee=%s,
                paid_fee=%s,
                due_fee=%s,
                status=%s
                WHERE fee_id=%s
            """,
            (
                self.roll_entry.get(),
                self.name_entry.get(),
                self.course_entry.get(),
                self.sem_entry.get(),
                total_fee,
                paid_fee,
                due_fee,
                status,
                fee_id
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Fee Updated"
            )

            self.load_fees()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def delete_fee(self):

        selected = self.fee_table.focus()

        if not selected:
            return

        fee_id = self.fee_table.item(selected)["values"][0]

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete this fee record?"
        )

        if not confirm:
            return

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM fees WHERE fee_id=%s",
                (fee_id,)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Fee Record Deleted"
            )

            self.clear_form()
            self.load_fees()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def search_fee(self):

        keyword = self.search_entry.get()

        for row in self.fee_table.get_children():
            self.fee_table.delete(row)

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                fee_id,
                roll_no,
                student_name,
                course,
                semester,
                total_fee,
                paid_fee,
                due_fee,
                status
                FROM fees
                WHERE roll_no LIKE %s
                OR student_name LIKE %s
            """,
            (
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            rows = cursor.fetchall()

            for row in rows:
                self.fee_table.insert(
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


    def select_fee(self, event):

        selected = self.fee_table.focus()

        if not selected:
            return

        data = self.fee_table.item(selected)["values"]

        if not data:
            return

        self.clear_form()

        self.roll_entry.insert(0, data[1])
        self.name_entry.insert(0, data[2])
        self.course_entry.insert(0, data[3])
        self.sem_entry.insert(0, data[4])
        self.total_fee_entry.insert(0, data[5])
        self.paid_fee_entry.insert(0, data[6])


    def clear_form(self):

        self.roll_entry.delete(0, "end")
        self.name_entry.delete(0, "end")
        self.course_entry.delete(0, "end")
        self.sem_entry.delete(0, "end")
        self.total_fee_entry.delete(0, "end")
        self.paid_fee_entry.delete(0, "end")