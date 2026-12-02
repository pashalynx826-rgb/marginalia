import QtQuick
import QtQuick.Controls

Rectangle {
    id: renameFileWindow
    width: 240
    height: 145
    radius: 6
    color: "#ffffff"
    border.color: "#dddddd"
    border.width: 1

    property alias enterFileName: enterFileName
    property alias cancelButton: cancelFileRename
    property alias applyButton: completeFileRename
    property alias errorText: errorText
    property alias titleText: titleText

    Text {
        id: titleText
        x: 8
        y: 12
        width: 224
        font.pixelSize: 14
        font.bold: true
        elide: Text.ElideRight
    }

    TextField {
        id: enterFileName
        x: 8
        y: 40
        width: 224
        height: 30
        font.pixelSize: 12

        background: Rectangle {
            radius: 8
            color: "#ffffff"
            border.color: enterFileName.activeFocus ? "#2196F3" : "#cccccc" 
            border.width: enterFileName.activeFocus ? 2 : 1
        }
    }

    Text {
        id: errorText
        x: 8
        y: 75
        width: 224
        color: "#d32f2f"
        font.pixelSize: 11
        wrapMode: Text.WordWrap
    }

    Button {
        id: cancelFileRename
        x: 8
        y: 103
        text: qsTr("Cancel")
    }

    Button {
        id: completeFileRename
        x: 132
        y: 103
        text: qsTr("Apply")
    }



}
