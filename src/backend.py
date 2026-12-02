from config import NOTES_DIR, NOTE_EXT
from validation import is_inside, check_name
from models import FilesModel
import shutil
from PyQt6.QtCore import (QObject, QTimer, pyqtSignal, pyqtSlot)
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class Backend(QObject):
    """Handles user actions coming from QML and keeps files and model in sync.

    Signals:
        fileOpened(str): a note was opened or created; carries its text.
        fileClosed(): the open note was deleted, the editor must be disabled.
        errorOccurred(str): a file operation failed; carries a message.
    """

    fileOpened = pyqtSignal(str)
    fileClosed = pyqtSignal()
    errorOccurred = pyqtSignal(str)

    def __init__(self, model: FilesModel):
        """Create the backend and the debounced autosave timer."""

        super().__init__()
        self._model = model
        self._current = None
        self._pending = None

        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(500)
        self._timer.timeout.connect(self.flush)

    @pyqtSlot(str)
    def toggleFolder(self, path: str):
        """Expand the folder if it is collapsed, collapse it otherwise."""

        self._model.toggle(path)

    @pyqtSlot(str, str, result=str)
    def createFile(self, name: str, parent_path: str) -> str:
        """Creates a new Markdown note file.

        Args:
            name (str): File name without extension.
            parent_path (str): Parent directory path.

        Returns:
            str: Error message if failed, empty string on success.
        """

        name = name.strip()
        if parent_path:
            parent = Path(parent_path)
        else:
            parent = NOTES_DIR
        path = parent / f"{name}{NOTE_EXT}"
        error = check_name(name, path)
        if error:
            return error

        self.flush()
        try:
            path.write_text("", encoding="utf-8")
        except OSError as e:
            logger.error("createFile failed: %s", e)
            return f"Error while trying to create file: {e.strerror}"

        if parent != NOTES_DIR:
            self._model.expand(str(parent))
        self._model.reload()

        self._current = str(path)
        self.fileOpened.emit("")
        return ""

    @pyqtSlot(str, str, result=str)
    def createFolder(self, name: str, parent_path: str) -> str:
        """Create an empty folder.

        Args:
            name: folder name.
            parent_path: folder to create it in ("" means the root).

        Returns:
            An empty string on success, otherwise an error message.
        """

        name = name.strip()
        parent = Path(parent_path) if parent_path else NOTES_DIR

        path = parent / name
        error = check_name(name, path)
        if error:
            return error

        try:
            path.mkdir()
        except OSError as e:
            logger.error("createFolder failed: %s", e)
            return f"Error while trying to create folder: {e.strerror}"

        if parent != NOTES_DIR:
            self._model.expand(str(parent))
        self._model.reload()
        return ""

    @pyqtSlot(str, str, result=str)
    def renameFile(self, old_path: str, new_name: str) -> str:
        """Renames an existing note or folder.

        Args:
            old_path (str): Current item path.
            new_name (str): New item name.

        Returns:
            str: Error message if failed, empty string on success.
        """

        new_name = new_name.strip()
        old = Path(old_path)
        if old.is_dir():
            new = old.parent / new_name
        else:
            new = old.parent / f"{new_name}{NOTE_EXT}"
        error = check_name(new_name, new, ignore=old)
        if error:
            return error
        self.flush()
        try:
            old.rename(new)
        except OSError as e:
            logger.error("renameFile failed: %s", e)
            return f"Error while trying to rename: {e.strerror}"

        if self._current is not None and is_inside(self._current, old_path):
            self._current = str(new) + self._current[len(old_path):]

        self._model.rename_expanded(old_path, str(new))
        self._model.reload()
        return ""

    @pyqtSlot(str)
    def deleteFile(self, path: str):
        """Recursively deletes a file or directory.

        Args:
            path (str): Path to delete.
        """

        if self._current is not None and is_inside(self._current, path):
            self._timer.stop()
            self._current = None
            self._pending = None
            self.fileClosed.emit()

        target = Path(path)
        try:
            if target.is_dir():
                shutil.rmtree(target)
                self._model.forget_expanded(path)
            else:
                target.unlink(missing_ok=True)
        except OSError as e:
            logger.error("deleteFile failed: %s", e)
            self.errorOccurred.emit(f"Failed to delete file: {e.strerror}")
        
        self._model.reload()

    @pyqtSlot(str)
    def openFile(self, path: str):
        """Saves current pending changes and opens a new note file.

        Args:
            path (str): Path to the note file.
        """

        self.flush()
        try:
            text = Path(path).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            logger.error("openFile failed: %s", e)
            self.errorOccurred.emit(f"Failed to open file: {e}")
            return

        self._current = path
        self.fileOpened.emit(text)

    @pyqtSlot(str)
    def textEdited(self, text: str):
        """Updates the text buffer and restarts the auto-save timer.

        Args:
            text (str): Updated note content.
        """

        if self._current is None:
            return
        self._pending = text
        self._timer.start()

    @pyqtSlot(str)
    def setSearch(self, query: str):
        """Sets the filter query for the file model.

        Args:
            query (str): Search string.
        """

        self._model.set_query(query)

    def flush(self):
        """Flushes pending text edits to disk and stops the save timer."""
        self._timer.stop()
        if self._current and self._pending is not None:
            try:
                Path(self._current).write_text(self._pending, encoding="utf-8")
                self._pending = None
            except OSError as e:
                logger.error("save failed: %s", e)
                self.errorOccurred.emit(f"Failed to save file: {e.strerror}")
