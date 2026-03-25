from tkinter import simpledialog, messagebox
from utils.constants import ADMIN_PASSWORD
from utils.texts_fr import ERR_TITLE


def check_admin_access(parent):
    """
    Ask for admin password and return True if correct.
    """
    password = simpledialog.askstring(
        "Accès administrateur",
        "Veuillez entrer le mot de passe :",
        show="*",
        parent=parent
    )

    if password is None:
        return False  # user cancelled

    if password == ADMIN_PASSWORD:
        return True

    messagebox.showerror(ERR_TITLE, "Mot de passe incorrect.")
    return False