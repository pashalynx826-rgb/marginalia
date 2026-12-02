import QtQuick
import QtQuick.Controls

Menu {
    id: editfile

    property alias renameItem: renamefile
    property alias deleteItem: deletefile
    property alias createFileHere: createFileHere
    property alias createFolderHere: createFolderHere
    property bool isFolder: false

    MenuItem {
        id: createFileHere
        text: "Create file here"
        visible: editfile.isFolder
        height: visible ? implicitHeight : 0
        }

    MenuItem {
        id: createFolderHere
        text: "Create folder here"
        visible: editfile.isFolder
        height: visible ? implicitHeight : 0
        }

    MenuItem {
        id: renamefile
        text: "Rename"
        }

    MenuItem {
        id: deletefile
        text: "Delete"
        }

}
