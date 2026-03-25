import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from services.dashboard_service import get_participants_count_per_training
from utils.texts_fr import *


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