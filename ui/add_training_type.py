import tkinter as tk
from tkinter import messagebox
import sqlite3
from database.db import get_connection


class AddTrainingType:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("Ajouter type de formation")
        self.window.geometry("400x250")

        self.build_ui()

    def build_ui(self):
        tk.Label(self.window, text="Nom de la formation").pack()
        self.title_entry = tk.Entry(self.window)
        self.title_entry.pack()

        tk.Label(self.window, text="Durée (jours)").pack()
        self.duration_entry = tk.Entry(self.window)
        self.duration_entry.pack()

        tk.Button(
            self.window,
            text="Ajouter",
            bg="#2e8b57",
            fg="white",
            command=self.save_type
        ).pack(pady=10)

    def save_type(self):
        title = self.title_entry.get().strip()
        duration = self.duration_entry.get().strip()

        if not title or not duration:
            messagebox.showerror("Erreur", "Champs obligatoires")
            return

        try:
            duration = int(duration)
        except:
            messagebox.showerror("Erreur", "Durée invalide")
            return

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                INSERT INTO training_types (title, duration)
                VALUES (?, ?)
            """, (title, duration))
        except sqlite3.IntegrityError:
            messagebox.showerror("Erreur", "Formation déjà existante")
            conn.close()
            return

        conn.commit()
        conn.close()

        messagebox.showinfo("Succès", "Type de formation ajouté")
        self.window.destroy()