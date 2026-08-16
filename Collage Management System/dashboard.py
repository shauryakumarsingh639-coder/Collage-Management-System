from modules.reports_management import ReportsManagement
from database import connect_db
from modules.fees_management import FeesManagement
from modules.marks_management import MarksManagement
from modules.attendance_management import AttendanceManagement
from modules.faculty_management import FacultyManagement
from modules.student_management import StudentManagement
import customtkinter as ctk
from datetime import datetime
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")
from datetime import datetime

class Dashboard:
    

    def get_total_students(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM students"
            )

            total = cursor.fetchone()[0]

            conn.close()

            return total

        except:
            return 0
         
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

    def get_total_due_fees(self):

        try:

            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT SUM(due_fee) FROM fees"
            )

            total = cursor.fetchone()[0]

            conn.close()

            return total if total else 0

        except:
            return 0
    
    def get_attendance_percentage(self):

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

            conn.close()

            if total == 0:
                return 0

            return round(
                (present / total) * 100,
                2
            )

        except:
            return 0 

    def open_reports(self):

        self.clear_main_frame()

        ReportsManagement(self.main_frame)   

    def open_fees(self):

        self.clear_main_frame()

        FeesManagement(self.main_frame)

    def open_marks(self):

        self.clear_main_frame()

        MarksManagement(self.main_frame)

    def open_home(self):

        self.clear_main_frame()

        # =========================
        # TOP BAR
        # =========================

        top_bar = ctk.CTkFrame(
            self.main_frame,
            height=70,
            corner_radius=15
        )

        top_bar.pack(
            fill="x",
            padx=15,
            pady=10
        )

        top_bar.pack_propagate(False)

        ctk.CTkLabel(
            top_bar,
            text="🏫 College ERP Dashboard",
            font=("Segoe UI", 26, "bold")
        ).pack(side="left", padx=20)

        ctk.CTkLabel(
            top_bar,
            text=datetime.now().strftime("%d-%m-%Y"),
            font=("Segoe UI", 15)
        ).pack(side="right", padx=20)

        # =========================
        # WELCOME BANNER
        # =========================

        banner = ctk.CTkFrame(
            self.main_frame,
            height=140,
            corner_radius=20
        )

        banner.pack(
            fill="x",
            padx=20,
            pady=15
        )

        banner.pack_propagate(False)

        ctk.CTkLabel(
            banner,
            text="👋 Welcome Back, Shaurya",
            font=("Segoe UI", 32, "bold")
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            banner,
            text="College ERP Management System",
            font=("Segoe UI", 16)
        ).pack()

        # =========================
        # FETCH DATA
        # =========================

        students = self.get_total_students()
        faculty = self.get_total_faculty()
        attendance = self.get_attendance_percentage()
        fees_due = self.get_total_due_fees()

        # =========================
        # STATISTICS CARDS
        # =========================

        cards_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        cards_frame.pack(
            pady=20
        )

        self.create_card(
            cards_frame,
            "👨‍🎓 Students",
            students
        )

        self.create_card(
            cards_frame,
            "👨‍🏫 Faculty",
            faculty
        )

        self.create_card(
            cards_frame,
            "📊 Attendance",
            f"{attendance}%"
        )

        self.create_card(
            cards_frame,
            "💰 Fees Due",
            f"₹{fees_due}"
        )

        # =========================
        # ANALYTICS PANEL
        # =========================

        analytics_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=20
        )

        analytics_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        ctk.CTkLabel(
            analytics_frame,
            text="📈 Quick Analytics",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=20)

        stats_text = f"""
    Total Students     : {students}

    Total Faculty      : {faculty}

    Attendance Rate    : {attendance}%

    Pending Fees       : ₹{fees_due}

    System Status      : Active
    """

        ctk.CTkLabel(
            analytics_frame,
            text=stats_text,
            justify="left",
            font=("Segoe UI", 18)
        ).pack(pady=10)

    def open_attendance(self):

        self.clear_main_frame()

        AttendanceManagement(self.main_frame)

    def open_faculty(self):

        self.clear_main_frame()

        FacultyManagement(self.main_frame)

    def clear_main_frame(self):

        for widget in self.main_frame.winfo_children():
         widget.destroy()


    def open_students(self):

        self.clear_main_frame()

        StudentManagement(self.main_frame)
    def __init__(self, role):

        self.role = role

        self.window = ctk.CTk()
        self.window.title("College ERP Management System v1.0")
        self.window.geometry("1200x700")

        # =========================
        # Sidebar
        # =========================
        self.sidebar = ctk.CTkFrame(
            self.window,
            width=220,
            corner_radius=12,
            height=45
            
        )
        self.sidebar.pack(
            side="left",
            fill="y"
        )

        title = ctk.CTkLabel(
            self.sidebar,
            text="🎓 College ERP",
            font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=20)

        buttons = [
            "Home",
            "Students",
            "Faculty",
            "Attendance",
            "Marks",
            "Fees",
            "Reports"
        ]
        
        

        for btn in buttons:

            if btn == "Home":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_home
                ).pack(pady=8)
            
            elif btn == "Students":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_students
                ).pack(pady=8)

            elif btn == "Faculty":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_faculty
                ).pack(pady=8)
            
            elif btn == "Attendance":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_attendance
                ).pack(pady=8)
            
            elif btn == "Marks":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_marks
                ).pack(pady=8)    
            elif btn == "Fees":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_fees
                ).pack(pady=8)

            elif btn == "Reports":

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180,
                    command=self.open_reports
                ).pack(pady=8)
                

            else:

                ctk.CTkButton(
                    self.sidebar,
                    text=btn,
                    width=180
                ).pack(pady=8)

        # Logout Button
        ctk.CTkButton(
            self.sidebar,
            text="Logout",
            width=180,
            fg_color="red",
            command=self.logout
        ).pack(pady=20)

        # =========================
        # Main Area
        # =========================
        self.main_frame = ctk.CTkFrame(self.window)
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )


        self.open_home()
        self.window.mainloop()

    def create_card(self, parent, title, value):

        card = ctk.CTkFrame(
            parent,
            width=260,
            height=160,
            corner_radius=20
        )

        card.pack(
            side="left",
            padx=15,
            pady=10
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 18, "bold")
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Segoe UI", 38, "bold")
        ).pack()

    def logout(self):

        self.window.destroy()

        from login import LoginWindow

        root = ctk.CTk()

        LoginWindow(root)

        root.mainloop()