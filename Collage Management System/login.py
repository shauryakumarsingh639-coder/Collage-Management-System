import customtkinter as ctk
from tkinter import messagebox
from database import connect_db
from dashboard import Dashboard


class LoginWindow:

    def __init__(self, root):
        self.root = root

        self.root.title("College Management System")
        self.root.geometry("500x500")
        self.root.resizable(False, False)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.title_label = ctk.CTkLabel(
            root,
            text="College Management System",
            font=("Arial", 24, "bold")
        )
        self.title_label.pack(pady=30)

        self.username_entry = ctk.CTkEntry(
            root,
            width=250,
            placeholder_text="Username"
        )
        self.username_entry.pack(pady=15)

        self.password_entry = ctk.CTkEntry(
            root,
            width=250,
            placeholder_text="Password",
            show="*"
        )
        self.password_entry.pack(pady=15)

        # Show Password Checkbox
        self.show_password = ctk.CTkCheckBox(
            root,
            text="Show Password",
            command=self.toggle_password
        )
        self.show_password.pack(pady=5)

        self.login_btn = ctk.CTkButton(
            root,
            text="Login",
            width=200,
            command=self.login
        )
        self.login_btn.pack(pady=20)

        self.exit_btn = ctk.CTkButton(
            root,
            text="Exit",
            width=200,
            fg_color="red",
            command=root.destroy
        )
        self.exit_btn.pack()

    def toggle_password(self):

        if self.password_entry.cget("show") == "*":
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")

    def login(self):

        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        try:

            conn = connect_db()
            cursor = conn.cursor()

            query = """
            SELECT full_name, role
            FROM users
            WHERE username=%s AND password=%s
            """

            cursor.execute(query, (username, password))

            result = cursor.fetchone()

            if result:

                fullname, role = result

                # Log Successful Login
                cursor.execute(
                    """
                    INSERT INTO login_logs(username,status)
                    VALUES(%s,%s)
                    """,
                    (username, "SUCCESS")
                )

                conn.commit()

                messagebox.showinfo(
                    "Success",
                    f"Welcome {fullname}\nRole: {role}"
                )

                conn.close()

                self.root.destroy()

                Dashboard(role)

            else:

                # Log Failed Login
                cursor.execute(
                    """
                    INSERT INTO login_logs(username,status)
                    VALUES(%s,%s)
                    """,
                    (username, "FAILED")
                )

                conn.commit()

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Username or Password"
                )

                conn.close()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )