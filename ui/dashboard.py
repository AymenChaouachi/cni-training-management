import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from services.dashboard_service import get_participants_count_per_training
from utils.texts_fr import *

from services.dashboard_service import get_satisfaction_averages
from services.training_service import get_all_trainings


class Dashboard:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title(BTN_DASHBOARD)
        self.window.geometry("700x500")

        self.build_ui()

    def build_ui(self):
        tk.Label(
            self.window,
            text="Tableau de bord",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        data = get_participants_count_per_training()

        if not data:
            tk.Label(self.window, text="Aucune donnée disponible").pack()
            return

        trainings = [d[0] for d in data]
        counts = [d[1] for d in data]

        # Create chart
        fig, ax = plt.subplots()
        ax.bar(trainings, counts)
        ax.set_title("Nombre de participants par formation")
        ax.set_ylabel("Participants")

        # Display in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        plt.close(fig)  # remove from pyplot's global registry (avoids leak)

        # ===== Satisfaction Chart =====
        trainings = get_all_trainings()

        if not trainings:
            return

        training_id = trainings[0][0]  # take first training
        averages = get_satisfaction_averages(training_id)

        labels = ["Environnement", "Formateur", "Objectifs", "Services"]
        values = [v if v else 0 for v in averages]

        fig2, ax2 = plt.subplots()
        ax2.bar(labels, values)
        ax2.set_title("Satisfaction moyenne")
        ax2.set_ylim(0, 5)

        canvas2 = FigureCanvasTkAgg(fig2, master=self.window)
        canvas2.draw()
        canvas2.get_tk_widget().pack(fill="both", expand=True)
        plt.close(fig2)