from pathlib import Path
from config import  INVALID_CHARS, NOTE_EXT

def check_name(name: str, path: Path, ignore: Path | None = None) -> str:
    """Validates a file or folder name and checks for duplicates.

    Args:
        name (str): Element name.
        path (Path): Target file/folder path.
        ignore (Path | None): Path to ignore during duplicate checks.

    Returns:
        str: Error message if invalid, empty string otherwise.
    """
    
    if not name:
        return "Введіть назву"
    if any(c in INVALID_CHARS for c in name):
        return 'Не можна використовувати символи \\ / : * ? " < > |'
    if name in (".", "..") or name.endswith((".", " ")):
        return "Некоректна назва"
    parent = path.parent
    for twin in (parent / name, parent / f"{name}{NOTE_EXT}"):
        if twin.exists() and twin != ignore:
            return "Елемент з такою назвою вже існує"
    return ""


def is_inside(path: str, folder: str) -> bool:
    """Checks if a path is located inside a given folder.

    Args:
        path (str): Child path.
        folder (str): Parent folder path.

    Returns:
        bool: True if path is inside folder, False otherwise.
    """

    p, f = Path(path), Path(folder)
    return p == f or f in p.parents