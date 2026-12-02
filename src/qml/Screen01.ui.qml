import QtQuick
import QtQuick.Controls
import QtQuick.Shapes

Rectangle {
    width: 1920
    height: 1080
    color: "#E6E9EF"

    Button{
        id: addButton
        x: 10
        y: 5
        height: 30
        width: 30
        display: AbstractButton.IconOnly
        icon.source: "icons/edit-05-svgrepo-com.svg"
        icon.width: 15
        icon.height: 15
        ToolTip.visible: hovered
        ToolTip.text: qsTr("New note")
        background: Rectangle {
            color: parent.hovered ? "#e0e0e0" : "#f0f0f0"
            radius: 6
        }
    }

    Button {
        id: addFolderButton
        x: 50
        y: 5
        height: 30
        width: 30
        display: AbstractButton.IconOnly
        icon.source: "icons/folder-plus-svgrepo-com.svg"
        icon.width: 15
        icon.height: 15
        ToolTip.visible: hovered
        ToolTip.text: qsTr("New directory")
        background: Rectangle {
            color: parent.hovered ? "#e0e0e0" : "#f0f0f0"
            radius: 6
        }
    }

    Rectangle{
        anchors.bottom: splitView.top
        anchors.left: parent.left
        anchors.right: parent.right
        height: 1
        color: "#134C4F69"
    }

    SplitView {
        id: splitView
        anchors.fill: parent
        anchors.topMargin: 40
        orientation: Qt.Horizontal

        Rectangle {
            id: filePanel
            implicitWidth: 300
            SplitView.minimumWidth: 150
            SplitView.maximumWidth: 600
            color: "#E6E9EF"

            Column {
                anchors.fill: parent
                spacing: 10
                anchors.margins: 10

                TextField {
                    id: searchField
                    width: parent.width
                    height: 40
                    placeholderText: qsTr("  File search...")
                    font.pixelSize: 14
                    color: "#7C7F93"

                    background: Rectangle {
                        radius: 8
                        color: "#E6E9EF"
                        border.color: searchField.activeFocus ? "#2196F3" : "#cccccc"
                        border.width: searchField.activeFocus ? 2 : 1
                    }

                    Button {
                        anchors.right: parent.right
                        anchors.rightMargin: 8
                        anchors.verticalCenter: parent.verticalCenter
                        width: 24
                        height: 24
                        visible: searchField.text.length > 0

                        background: Rectangle {
                            radius: 12
                            color: "transparent"
                        }

                        onClicked: searchField.text = ""

                        Text {
                            id: text1
                            anchors.centerIn: parent
                            text: qsTr("X")
                            font.pixelSize: 12
                            color: "#7C7F93"
                        }
                    }
                }


                Item {
                    id: listArea
                    width: parent.width
                    height: parent.height - searchField.height - parent.spacing

                    ScrollView {
                        id: scrollView
                        anchors.fill: parent
                        clip: true

                        Column {
                            id: fileListContainer
                            width: scrollView.availableWidth
                            spacing: 0

                            Repeater {
                                id: filesRepeater
                            }
                        }
                    }

                    Text {
                        anchors.centerIn: parent
                        text: searchField.text === "" ? "Here will be file list" : "Nothing found"
                        color: "#7C7F93"
                        visible: filesRepeater.count === 0
                    }
                }
            }
        }

         EditorPanel {
            id: editorPanel
            color: "#EFF1F5"
        }
        handle: Rectangle{
            implicitWidth: 2
            color: "#134C4F69"
        } 
            
    }
    property alias addButton: addButton
    property alias searchField: searchField
    property alias filesRepeater: filesRepeater
    property alias editor: editorPanel
    property alias addFolderButton: addFolderButton
}
