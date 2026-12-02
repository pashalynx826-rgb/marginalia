import QtQuick
import QtQuick.Controls
import QtQuick.Window

Window {
    width: 900
    height: 600
    visible: true
    title: "Marginalia"

    property string mode: "createFile"
    property string parentPath: ""
    property string renameTarget: ""

    Screen01 {
        id: screen
        anchors.fill: parent

        addButton.onClicked: {
            mode = "createFile"
            parentPath = "" 
            renamePopup.openWith("New file", "")
        }

        addFolderButton.onClicked: {
            mode = "createFolder"
            parentPath = "" 
            renamePopup.openWith("New folder", "")
        }

        searchField.onTextChanged: backend.setSearch(searchField.text)

        filesRepeater.model: fileModel
        filesRepeater.delegate: Component {
            FileItem {
                width: parent.width
                fileName: model.name
                isFolder: model.isFolder === true
                level: model.level || 0
                expanded: model.expanded === true
                mouseArea.onClicked: (mouse) => { 
                    if (mouse.button === Qt.RightButton) {
                        editMenu.targetPath = model.path 
                        editMenu.targetName = model.name
                        editMenu.isFolder = model.isFolder
                        editMenu.popup()
                    } else if (model.isFolder) {
                        backend.toggleFolder(model.path)
                    }else{
                        backend.openFile(model.path)
                    }
                }

            }
        }

        editor.textEdit.onTextChanged: backend.textEdited(editor.textEdit.text)
    }
    EditFile {
        id: editMenu
        property string targetPath: ""
        property string targetName: ""

        createFileHere.onTriggered: {
            mode = "createFile"
            parentPath = targetPath
            renamePopup.openWith("New file", "")
        }
        createFolderHere.onTriggered: {
            mode = "createFolder"
            parentPath = targetPath
            renamePopup.openWith("New folder", "")
        }

        renameItem.onTriggered: {
            mode = "rename"
            renameTarget = targetPath
            renamePopup.openWith("Rename", targetName)
        }
        deleteItem.onTriggered: backend.deleteFile(targetPath)
    }
    Popup {
        id: renamePopup
        modal: true
        padding: 0
        width: 240
        height: 145
        anchors.centerIn: Overlay.overlay 
        background: Item {} 

        function openWith(title, name) {
            renameWin.titleText.text = title
            renameWin.enterFileName.text = name 
            renameWin.errorText.text = "" 
            open() 
        }

        onOpened: {
            renameWin.enterFileName.forceActiveFocus()
            renameWin.enterFileName.selectAll()
        }

        contentItem: RenameFileWindow {
            id: renameWin

            cancelButton.onClicked: renamePopup.close()

            applyButton.onClicked: {
                var error = "" 
                if (mode === "createFile")
                    error = backend.createFile(enterFileName.text, parentPath)
                else if (mode === "createFolder")
                    error = backend.createFolder(enterFileName.text, parentPath)
                else
                    error = backend.renameFile(renameTarget, enterFileName.text)

                if (error === "")
                    renamePopup.close()
                else
                    errorText.text = error
            }
        }
        Popup {
            id: errorPopup
            property alias text: errorLabel.text
            anchors.centerIn: Overlay.overlay
            modal: true
            padding: 16
            contentItem: Text { id: errorLabel; color: "#d32f2f"; wrapMode: Text.WordWrap }
            onClosed: errorLabel.text = ""
        }
    }

    Connections {
        target: backend
        function onFileOpened(text) {
            screen.editor.hasFile = true
            screen.editor.textEdit.text = text
        }
        function onFileClosed() {
            screen.editor.hasFile = false
            screen.editor.textEdit.text = ""
        }
        function onErrorOccurred(message) {
            errorPopup.text = message
            errorPopup.open()
        }
    }
}