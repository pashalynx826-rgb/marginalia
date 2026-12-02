import QtQuick
import QtQuick.Controls

Rectangle {
    property alias textEdit: textEdit
    property bool hasFile: false
    id: contentPanel
    SplitView.fillWidth: true
    color: "#ffffff"

    Text {
                anchors.centerIn: parent
                text: qsTr("Pick or create note")
                color: "#999999"
                visible: !contentPanel.hasFile
            }

    TextEdit {
        id: textEdit
        readOnly: !contentPanel.hasFile
        anchors.fill: parent
        anchors.margins: 20
        text: ""
        font.pixelSize: 14
        selectByMouse: true
        wrapMode: TextEdit.WrapAtWordBoundaryOrAnywhere
    }
}
