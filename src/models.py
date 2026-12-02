from config import NOTES_DIR, NOTE_EXT
from pathlib import Path
from validation import is_inside
from PyQt6.QtCore import (QAbstractListModel, QByteArray, QModelIndex, Qt)
import logging

logger = logging.getLogger(__name__)

class FilesModel(QAbstractListModel):
    """Flat list of notes and folders that a QML Repeater can display.

    Each item is a dict with the keys name, path, isFolder, level, expanded.
    """

    NameRole = Qt.ItemDataRole.UserRole + 1
    PathRole = Qt.ItemDataRole.UserRole + 2
    isFolderRole = Qt.ItemDataRole.UserRole + 3
    LevelRole = Qt.ItemDataRole.UserRole + 4
    ExpandedRole = Qt.ItemDataRole.UserRole + 5

    def __init__(self):
        """Create the model and load the notes folder."""

        super().__init__()
        self._all = []
        self._items = []
        self._query = ""
        self._expanded = set()
        self.reload()

    def toggle(self, path):
        """Expand the folder if it is collapsed, collapse it otherwise."""

        if path in self._expanded:
            self._expanded.discard(path)
        else:
            self._expanded.add(path)
        self.reload()


    def expand(self, path):
        """Expand the folder (does nothing if it is already expanded)."""

        self._expanded.add(path)
        self.reload()

    def rename_expanded(self, old, new):
        """Rewrite expanded paths after a folder was renamed.

        Every expanded path equal to or inside ``old`` gets the ``new`` prefix,
        so the renamed folder and its sub-folders stay expanded.
        """

        updated = set()
        for p in self._expanded:
            if is_inside(p, old):
                updated.add(new + p[len(old):])
            else:
                updated.add(p)
        self._expanded = updated

    def roleNames(self):
        """Map role numbers to the names used in QML (model.name, model.path ...)."""
        return {self.NameRole: QByteArray(b"name"),
                self.PathRole: QByteArray(b"path"),
                self.isFolderRole: QByteArray(b"isFolder"),
                self.LevelRole: QByteArray(b"level"),
                self.ExpandedRole: QByteArray(b"expanded")}

    def rowCount(self, parent=QModelIndex()):
        """Return the number of visible items."""

        return len(self._items)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        """Return the value of one field (role) of the item at ``index``."""

        if not index.isValid():
            return None
        item = self._items[index.row()]
        if role == self.NameRole:
            return item["name"]
        if role == self.PathRole:
            return item["path"]
        if role == self.isFolderRole:
            return item["isFolder"]
        if role == self.LevelRole:
            return item["level"]
        if role == self.ExpandedRole:
            return item["expanded"]
        return None

    def _walk(self, folder: Path, level: int, result: list) -> None:
        """Recursively append the content of ``folder`` to ``result``.

        Without a search query only expanded folders are visited, so children
        appear directly below their parent with ``level + 1``. With a query the
        whole tree is scanned and matches are added as a flat list (level 0).
        Folders come before notes, each group sorted by name.
        """

        entries = []
        try:
            for p in folder.iterdir():
                if p.is_dir() or p.suffix == NOTE_EXT:
                    entries.append(p)
        except OSError as e:
            logger.warning("Cannot read %s: %s", folder, e)
            return

        entries.sort(key=lambda x: (not x.is_dir(), x.name.lower()))

        for p in entries:
            is_folder = p.is_dir()
            name = p.name if is_folder else p.stem
            if self._query:
                if self._query in name.lower():
                    result.append({"name" : name, "path" : str(p),
                                "isFolder": is_folder, "level": 0, "expanded": False})
                if is_folder:
                    self._walk(p, 0, result)
                continue
            is_open = is_folder and str(p) in self._expanded
            result.append({"name": name, "path": str(p),
                           "isFolder": is_folder, "level": level, "expanded": is_open})
            if is_open:
                self._walk(p, level+1, result)

    def reload(self):
        """Rebuild the item list from disk and notify QML."""

        result = []
        self._walk(NOTES_DIR, 0, result)
        self._all = result
        self._apply_filter()

    def set_query(self, query: str):
        """Set the search text (case-insensitive) and rebuild the list."""

        self._query = query.strip().lower()
        self.reload()

    def _apply_filter(self):
        """Publish the freshly built list; QML is told to re-read everything."""
        
        self.beginResetModel()
        self._items = self._all
        self.endResetModel()

    def forget_expanded(self, folder):
        self._expanded = {p for p in self._expanded if not is_inside(p, folder)}