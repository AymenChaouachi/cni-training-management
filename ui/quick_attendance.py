import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database.db import get_connection


class QuickAttendance:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("Présence (CIN)")
        self.window.geometry("350x200")

        tk.Label(self.window, text="Entrer votre CIN", font=("Arial", 12)).pack(pady=10)

        self.cin_entry = tk.Entry(self.window, width=25)
        self.cin_entry.pack(pady=5)

        tk.Button(
            self.window,
            text="Valider",
            bg="#1e90ff",
            fg="white",
            command=self.mark_presence
        ).pack(pady=10)

    def mark_presence(self):
        cin = self.cin_entry.get().strip()

        if not cin:
            messagebox.showerror("Erreur", "Veuillez entrer votre CIN")
            return

        today = datetime.now().strftime("%Y-%m-%d")

        conn = get_connection()
        cursor = conn.cursor()

        # 1️⃣ Find participant
        cursor.execute("SELECT id FROM participants WHERE cin = ?", (cin,))
        participant = cursor.fetchone()

        if not participant:
            messagebox.showerror("Erreur", "Participant non inscrit")
            conn.close()
            return

        participant_id = participant[0]

        # 2️⃣ Find active training
        cursor.execute("""
            SELECT t.id, tt.title
            FROM trainings t
            JOIN training_types tt ON t.training_type_id = tt.id
            WHERE t.start_date <= ? AND t.end_date >= ?
        """, (today, today))

        training = cursor.fetchone()

        if not training:
            messagebox.showerror("Erreur", "Aucune formation aujourd'hui")
            conn.close()
            return

        training_id, training_title = training

        # 3️⃣ Check duplicate
        cursor.execute("""
            SELECT id FROM attendance
            WHERE participant_id = ? AND training_id = ? AND date = ?
        """, (participant_id, training_id, today))

        if cursor.fetchone():
            conn.close()
            self.show_confirmation("Présence déjà enregistrée aujourd’hui", training_title)
            return

        # 4️⃣ Insert attendance
        cursor.execute("""
            INSERT INTO attendance (participant_id, training_id, date, present)
            VALUES (?, ?, ?, 1)
        """, (participant_id, training_id, today))

        conn.commit()
        conn.close()

        self.show_confirmation("Présence enregistrée avec succès", training_title)


    def show_confirmation(self, message, training_title):
        # Clear window
        for widget in self.window.winfo_children():
            widget.destroy()

        # Message
        tk.Label(
            self.window,
            text=message,
            font=("Arial", 14, "bold"),
            fg="green"
        ).pack(pady=20)

        tk.Label(
            self.window,
            text=f"Formation: {training_title}",
            font=("Arial", 11)
        ).pack(pady=5)

        # Button return
        tk.Button(
            self.window,
            text="Retour au menu principal",
            bg="#2e8b57",
            fg="white",
            width=25,
            command=self.window.destroy
        ).pack(pady=20)