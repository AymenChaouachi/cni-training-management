from ui.main_window import MainWindow
from database.init_db import init_database

init_database()

from database.seed_trainings import seed_trainings

seed_trainings()

if __name__ == "__main__":
    app = MainWindow()
    app.run()
