import tkinter as tk
from tkinter import messagebox
from services.training_service import get_all_trainings
from services.attendance_service import get_participants_by_training, save_attendance
from utils.texts_fr import *
from datetime import date
from services.pdf_service import generate_attendance_pdf
from services.certificate_service import generate_certificate

class AttendanceManagement:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title(BTN_ATTENDANCE)
        self.window.geometry("600x500")

        self.trainings = get_all_trainings()
        self.selected_training = tk.StringVar()

        self.check_vars = {}

        self.build_ui()

    def build_ui(self):
        tk.Label(self.window, text=BTN_ATTENDANCE, font=("Arial", 14, "bold")).pack(pady=10)

        # Training selection (label distinguishes sessions of the same type)
        if not self.trainings:
            messagebox.showerror(ERR_TITLE, "Aucune formation disponible.")
            self.window.destroy()
            return

        labels = [self._label(t) for t in self.trainings]
        self.selected_training.set(labels[0])

        tk.Label(self.window, text=LBL_TRAINING).pack()
        tk.OptionMenu(
            self.window,
            self.selected_training,
            *labels,
            command=self.load_participants
        ).pack()

        # Date (default today)
        self.selected_date = tk.StringVar(value=date.today().isoformat())
        tk.Label(self.window, text="Date").pack(pady=5)
        tk.Entry(self.window, textvariable=self.selected_date).pack()

        # Participants list
        self.list_frame = tk.Frame(self.window)
        self.list_frame.pack(fill="both", expand=True, pady=10)

        # Save button
        tk.Button(
            self.window,
            text="Enregistrer les présences",
            bg="#2e8b57",
            fg="white",
            command=self.save
        ).pack(pady=10)

        tk.Button(
            self.window,
            text="Générer PDF",
            bg="#1e90ff",
            fg="white",
            command=self.generate_pdf
        ).pack(pady=5)


        tk.Button(
            self.window,
            text="Générer certificats",
            bg="#ff8c00",
            fg="white",
            command=self.generate_certificates
        ).pack(pady=5)

        self.load_participants(labels[0])

    def _label(self, t):
        # t = (id, title, start_date, end_date, location, trainers)
        return f"{t[1]} — {t[2]}"

    def load_participants(self, selected_label):
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        training = next(t for t in self.trainings if self._label(t) == selected_label)
        training_id = training[0]
        participants = get_participants_by_training(training_id)

        self.check_vars.clear()
        self.current_training_id = training_id
        self.current_training_title = training[1]

        for pid, fn, ln, fn_ar, ln_ar in participants:
            var = tk.IntVar()
            cb = tk.Checkbutton(
                self.list_frame,
                text=f"{fn} {ln}",
                variable=var
            )
            cb.pack(anchor="w")
            self.check_vars[pid] = var

    def generate_pdf(self):
        participants = get_participants_by_training(self.current_training_id)

        if not participants:
            messagebox.showerror("Erreur", "Aucun participant trouvé.")
            return

        file_path = generate_attendance_pdf(
            self.current_training_title,
            self.selected_date.get(),
            participants
        )

        messagebox.showinfo("Succès", f"PDF généré :\n{file_path}")
    
    
    def generate_certificates(self):
        participants = get_participants_by_training(self.current_training_id)

        for p in participants:
            generate_certificate(
                p,
                self.current_training_title,
                self.selected_date.get()
            )

        messagebox.showinfo("Succès", "Certificats générés.")


    def save(self):
        for pid, var in self.check_vars.items():
            save_attendance(
                pid,
                self.current_training_id,
                self.selected_date.get(),
                var.get()
            )

        messagebox.showinfo(SUCCESS_TITLE, "Présences enregistrées avec succès.")
