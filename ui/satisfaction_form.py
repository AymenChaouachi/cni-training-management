import tkinter as tk
from tkinter import messagebox
from services.training_service import get_all_trainings
from services.satisfaction_service import save_satisfaction
from utils.texts_fr import *


class SatisfactionForm:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title(BTN_SATISFACTION)
        self.window.geometry("500x550")

        self.trainings = get_all_trainings()
        self.selected_training = tk.StringVar()

        self.build_ui()

    def build_ui(self):
        tk.Label(
            self.window,
            text="Formulaire de satisfaction",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        # Training selection
        titles = sorted(set(t[1] for t in self.trainings))
        self.selected_training.set(titles[0])

        tk.Label(self.window, text=LBL_TRAINING).pack()
        tk.OptionMenu(self.window, self.selected_training, *titles).pack(pady=5)

        # Questions
        self.environment = tk.IntVar()
        self.trainer = tk.IntVar()
        self.objectives = tk.IntVar()
        self.services = tk.IntVar()

        self.create_question("Environnement de formation", self.environment)
        self.create_question("Qualité du formateur", self.trainer)
        self.create_question("Objectifs atteints", self.objectives)
        self.create_question("Services globaux", self.services)

        # Suggestions
        tk.Label(self.window, text="Suggestions (optionnel)").pack(pady=5)
        self.suggestion_entry = tk.Text(self.window, height=4, width=40)
        self.suggestion_entry.pack()

        # Submit button
        tk.Button(
            self.window,
            text="Envoyer",
            bg="#2e8b57",
            fg="white",
            command=self.submit
        ).pack(pady=10)

    def create_question(self, text, variable):
        frame = tk.LabelFrame(self.window, text=text)
        frame.pack(fill="x", padx=10, pady=5)

        options = [
            ("Très bien", 5),
            ("Bien", 4),
            ("Moyen", 3),
            ("Non satisfaisant", 0)
        ]

        for label, value in options:
            tk.Radiobutton(
                frame,
                text=label,
                variable=variable,
                value=value
            ).pack(anchor="w")

    def submit(self):
        if not self.selected_training.get():
            messagebox.showerror("Erreur", "Veuillez sélectionner une formation.")
            return

        training_id = next(t[0] for t in self.trainings if t[1] == self.selected_training.get())

        save_satisfaction(
            training_id,
            self.environment.get(),
            self.trainer.get(),
            self.objectives.get(),
            self.services.get(),
            self.suggestion_entry.get("1.0", tk.END).strip()
        )

        messagebox.showinfo("Succès", "Merci pour votre retour !")
        self.window.destroy()