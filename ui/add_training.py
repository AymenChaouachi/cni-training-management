import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
from database.db import get_connection


class AddTraining:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("Ajouter une formation")
        self.window.geometry("400x350")

        self.build_ui()

    def get_training_types(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id, title FROM training_types")
        data = cursor.fetchall()

        conn.close()
        return data

    def build_ui(self):
        tk.Label(self.window, text="Type de formation").pack()

        self.training_types = self.get_training_types()

        if not self.training_types:
            messagebox.showerror("Erreur", "Aucun type de formation trouvé")
            self.window.destroy()
            return

        self.selected_type = tk.StringVar()
        titles = [t[1] for t in self.training_types]
        self.selected_type.set(titles[0])

        tk.OptionMenu(self.window, self.selected_type, *titles).pack()

        tk.Label(self.window, text="Durée (jours)").pack()
        self.duration_entry = tk.Entry(self.window)
        self.duration_entry.pack()

        tk.Label(self.window, text="Lieu").pack()
        self.location_entry = tk.Entry(self.window)
        self.location_entry.pack()

        tk.Label(self.window, text="Formateurs").pack()
        self.trainer_entry = tk.Entry(self.window)
        self.trainer_entry.pack()

        tk.Button(
            self.window,
            text="Ajouter",
            bg="#2e8b57",
            fg="white",
            command=self.save_training
        ).pack(pady=10)

    def save_training(self):
        selected_title = self.selected_type.get()
        location = self.location_entry.get().strip()
        trainer = self.trainer_entry.get().strip()
        duration_text = self.duration_entry.get().strip()

        if not location or not trainer:
            messagebox.showerror("Erreur", "Veuillez remplir le lieu et les formateurs.")
            return

        # Get training_type_id
        training_type_id = None
        for t in self.training_types:
            if t[1] == selected_title:
                training_type_id = t[0]
                break

        conn = get_connection()
        cursor = conn.cursor()

        # Duration: use the value entered for this session; fall back to the
        # training type's default duration when the field is left empty.
        if duration_text:
            try:
                duration = int(duration_text)
                if duration <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Erreur", "Durée invalide")
                conn.close()
                return
        else:
            cursor.execute("SELECT duration FROM training_types WHERE id = ?", (training_type_id,))
            duration = cursor.fetchone()[0]

        # Auto dates
        start_date = datetime.now()
        end_date = start_date + timedelta(days=duration - 1)

        cursor.execute("""
            INSERT INTO trainings (training_type_id, start_date, end_date, location, trainers)
            VALUES (?, ?, ?, ?, ?)
        """, (
            training_type_id,
            start_date.strftime("%Y-%m-%d"),
            end_date.strftime("%Y-%m-%d"),
            location,
            trainer
        ))

        conn.commit()
        conn.close()

        messagebox.showinfo("Succès", "Session créée")
        self.window.destroy()