import tkinter as tk
from tkinter import messagebox
from services.training_service import get_all_trainings
from services.participant_service import add_participant, cin_exists
from database.db import get_connection
from utils.validators import is_valid_cin, is_valid_email
from utils.texts_fr import *
from datetime import datetime


class ParticipantForm:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title(BTN_REGISTER)
        self.window.geometry("650x750")
        self.window.resizable(False, False)

        self.trainings = get_all_trainings()
        self.selected_training = tk.StringVar()

        self.entries = {}
        self.current_training_id = None

        self.build_ui()

    def build_ui(self):
        # ===== TITLE =====
        tk.Label(
            self.window,
            text=BTN_REGISTER,
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        # ===== MAIN CONTENT =====
        content = tk.Frame(self.window)
        content.pack(fill="both", expand=True, padx=20, pady=(10, 0))

        # ==========================
        # PERSONAL INFORMATION
        # ==========================
        personal_frame = tk.LabelFrame(
            content,
            text="Informations personnelles",
            padx=10,
            pady=10
        )
        personal_frame.pack(fill="x", pady=5)

        self.add_field(personal_frame, LBL_FN_FR, "fn_fr", 0)
        self.add_field(personal_frame, LBL_LN_FR, "ln_fr", 1)
        self.add_field(personal_frame, LBL_FN_AR, "fn_ar", 2)
        self.add_field(personal_frame, LBL_LN_AR, "ln_ar", 3)
        self.add_field(personal_frame, LBL_CIN, "cin", 4)
        self.add_field(personal_frame, LBL_EMAIL, "email", 5)
        self.add_field(personal_frame, LBL_PHONE, "phone", 6)

        # ==========================
        # PROFESSIONAL INFORMATION
        # ==========================
        pro_frame = tk.LabelFrame(
            content,
            text="Informations professionnelles",
            padx=10,
            pady=10
        )
        pro_frame.pack(fill="x", pady=5)

        self.add_field(pro_frame, LBL_ENTERPRISE, "enterprise", 0)
        self.add_field(pro_frame, LBL_SERVICE, "service", 1)

        # ==========================
        # TRAINING INFORMATION
        # ==========================
        training_frame = tk.LabelFrame(
            content,
            text="Informations de la formation",
            padx=10,
            pady=10
        )
        training_frame.pack(fill="x", pady=5)

        tk.Label(training_frame, text=LBL_TRAINING)\
            .grid(row=0, column=0, sticky="w", pady=5)

        if not self.trainings:
            messagebox.showerror(ERR_TITLE, "Aucune formation disponible.")
            self.window.destroy()
            return

        labels = [self._label(t) for t in self.trainings]
        self.selected_training.set(labels[0])

        tk.OptionMenu(
            training_frame,
            self.selected_training,
            *labels,
            command=self.update_training_info
        ).grid(row=0, column=1, sticky="w")

        self.training_info = tk.Label(
            training_frame,
            text="",
            fg="blue",
            justify="left"
        )
        self.training_info.grid(row=1, column=1, sticky="w", pady=5)

        self.update_training_info(labels[0])

        # ==========================
        # BUTTON
        # ==========================
        bottom_frame = tk.Frame(self.window, bd=1, relief="solid")
        bottom_frame.pack(side="bottom", fill="x", padx=10, pady=10)

        tk.Button(
            bottom_frame,
            text=BTN_SAVE,
            bg="#2e8b57",
            fg="white",
            font=("Arial", 11, "bold"),
            width=30,
            command=self.save_participant
        ).pack(pady=5)

    def add_field(self, parent, label_text, key, row):
        tk.Label(parent, text=label_text)\
            .grid(row=row, column=0, sticky="w", pady=4)

        entry = tk.Entry(parent, width=35)
        entry.grid(row=row, column=1, pady=4)
        self.entries[key] = entry

    def _label(self, t):
        # t = (id, title, start_date, end_date, location, trainers)
        return f"{t[1]} — {t[2]}"

    def update_training_info(self, selected_label):
        for training in self.trainings:
            training_id, title, start_date, end_date, location, trainers = training
            if self._label(training) == selected_label:
                self.current_training_id = training_id
                today = datetime.now().strftime("%Y-%m-%d")
                info = (
                    f"Aujourd'hui : {today}\n"
                    f"Lieu : {location}\n"
                    f"Formateur(s) : {trainers}"
                )
                self.training_info.config(text=info)
                break

    def save_participant(self):
        data = (
            self.entries["fn_fr"].get().strip(),
            self.entries["ln_fr"].get().strip(),
            self.entries["fn_ar"].get().strip(),
            self.entries["ln_ar"].get().strip(),
            self.entries["cin"].get().strip(),
            self.entries["email"].get().strip(),
            self.entries["phone"].get().strip(),
            self.entries["enterprise"].get().strip(),
            self.entries["service"].get().strip()
        )

        # Required: all fields except service (index 8). Enterprise (7) is mandatory.
        if "" in data[:8]:
            messagebox.showerror(ERR_TITLE, MSG_REQUIRED_FIELDS)
            return

        if not is_valid_cin(data[4]):
            messagebox.showerror(ERR_TITLE, MSG_INVALID_CIN)
            return

        if not is_valid_email(data[5]):
            messagebox.showerror(ERR_TITLE, MSG_INVALID_EMAIL)
            return

        if cin_exists(data[4]):
            messagebox.showerror(ERR_TITLE, MSG_DUPLICATE_CIN)
            return

        participant_id = add_participant(data)

        # ✅ Use Python date (not SQLite)
        today = datetime.now().strftime("%Y-%m-%d")

        conn = get_connection()
        cursor = conn.cursor()

        # ✅ Prevent duplicate same-day attendance
        cursor.execute("""
            SELECT * FROM attendance
            WHERE participant_id = ? AND training_id = ? AND date = ?
        """, (participant_id, self.current_training_id, today))

        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO attendance (participant_id, training_id, date, present)
                VALUES (?, ?, ?, 1)
            """, (participant_id, self.current_training_id, today))

        conn.commit()
        conn.close()

        messagebox.showinfo(SUCCESS_TITLE, MSG_SUCCESS)
        self.window.destroy()