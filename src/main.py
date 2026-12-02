import os
from config import QML_DIR
from models import FilesModel
from backend import Backend
import logging

os.environ["QT_QUICK_CONTROLS_STYLE"] = "Basic"

import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QGuiApplication
from PyQt6.QtQml import QQmlApplicationEngine

def main():
    """Start the application and run the Qt event loop."""
    logging.basicConfig(level=logging.INFO)
    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()

    engine.warnings.connect(lambda errs: [print(e.toString()) for e in errs])

    model = FilesModel()
    backend = Backend(model)


    app.aboutToQuit.connect(backend.flush)

    engine.rootContext().setContextProperty("backend", backend)
    engine.rootContext().setContextProperty("fileModel", model)

    engine.addImportPath(str(QML_DIR))
    engine.load(QUrl.fromLocalFile(str(QML_DIR / "Main.qml")))

    if not engine.rootObjects():
        sys.exit(-1)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()