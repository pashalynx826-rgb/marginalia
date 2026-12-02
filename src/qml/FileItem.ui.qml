import QtQuick
import QtQuick.Controls

Rectangle {
    id: control
    implicitWidth: 250
    implicitHeight: 50
    property string fileName: "New file.md"
    property bool isFolder: false
    property int level: 0
    property bool expanded: false
    property int indent: 10 + level * 16

    radius: 6
    color: mouseArea.containsMouse ? "#134C4F69" : "transparent"
    border.width: 0

    MouseArea {
        id: mouseArea
        anchors.fill: parent
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.RightButton
    }

    Row {
        id: iconRow
        x: control.indent
        anchors.verticalCenter: parent.verticalCenter
        spacing: 6

        Text {
            width: 12
            font.pixelSize: 14
            text: control.isFolder ? (control.expanded ? "▾" : "▸") : ""
            color: "#7C7F93"
        }
    }
    Repeater {
        model: control.level
        Rectangle {
            x: 7 + index * 16 + 5
            width: 3
            height: control.height
            color: "#cccccc"
        }
    }

    Text {
        id: fileNameText
        text: control.fileName
        font.pixelSize: 14
        color: "#7C7F93"

        anchors.left: iconRow.right
        anchors.leftMargin: 8
        anchors.verticalCenter: parent.verticalCenter

        width: control.width - iconRow.x - iconRow.width - 8 - 10
        elide: Text.ElideRight
        }
    property alias mouseArea: mouseArea
}
