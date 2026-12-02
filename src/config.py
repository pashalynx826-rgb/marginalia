import os
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SRC_DIR.parent
QML_DIR = SRC_DIR / "qml"
NOTES_DIR = PROJECT_DIR / "notes"
NOTES_DIR.mkdir(exist_ok=True)
NOTE_EXT = ".md"

INVALID_CHARS = '\\/:*?"<>|'