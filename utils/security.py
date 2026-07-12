import hashlib
from tkinter import simpledialog, messagebox
from utils.constants import ADMIN_PASSWORD_HASH
from utils.texts_fr import ERR_TITLE


def check_admin_access(parent):
    """
    Ask for admin password and return True if correct.
    The stored value is a SHA-256 hash, so the plaintext isn't in source.
    """
    password = simpledialog.askstring(
        "Accès administrateur",
        "Veuillez entrer le mot de passe :",
        show="*",
        parent=parent
    )

    if password is None:
        return False  # user cancelled

    entered_hash = hashlib.sha256(password.encode()).hexdigest()
    if entered_hash == ADMIN_PASSWORD_HASH:
        return True

    messagebox.showerror(ERR_TITLE, "Mot de passe incorrect.")
    return False