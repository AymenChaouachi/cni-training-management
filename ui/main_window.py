from utils.texts_fr import *
import tkinter as tk
from ui.participant_form import ParticipantForm
from utils.security import check_admin_access
from ui.attendance_management import AttendanceManagement

from ui.attendance_management import AttendanceManagement


class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(APP_TITLE)
        self.root.geometry("420x420")

        tk.Label(
            self.root,
            text=MAIN_TITLE,
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        tk.Button(self.root, text=BTN_REGISTER,
                  command=lambda: ParticipantForm(self.root))\
            .pack(fill="x", padx=40, pady=5)

        tk.Button(
            self.root,
            text=BTN_ATTENDANCE,
            command=lambda: self.open_attendance()
        ).pack(fill="x", padx=40, pady=5)

        tk.Button(self.root, text=BTN_SATISFACTION)\
            .pack(fill="x", padx=40, pady=5)

        tk.Button(self.root, text=BTN_DASHBOARD)\
            .pack(fill="x", padx=40, pady=5)

        tk.Button(self.root, text=BTN_EXIT,
                  command=self.root.quit)\
            .pack(fill="x", padx=40, pady=20)

    def run(self):
        self.root.mainloop()

    def open_attendance(self):
        if check_admin_access(self.root):
            AttendanceManagement(self.root)
