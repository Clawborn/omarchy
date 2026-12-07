import QtQuick
import Quickshell
import Quickshell.Wayland
import qs.Commons
import qs.Ui

BarWidget {
  id: root
  moduleName: "local.hourly-chime"
  implicitWidth: button.implicitWidth
  implicitHeight: button.implicitHeight

  property date time: new Date()
  property bool showing: false
  property real lastHour: 0
  property real progress: 0
  readonly property string displayTime: time.toLocaleTimeString(Qt.locale(I18n.formatLocale), "HH:mm")

  function preview(playSound) {
    if (playSound)
      Quickshell.execDetached(["pw-play", decodeURIComponent(Qt.resolvedUrl("bell.wav").toString().replace(/^file:\/\//, ""))])
    root.showing = true
    flourish.restart()
    dismiss.restart()
  }

  ShellIpc {
    target: "local.hourly-chime"
    function preview(): void { root.preview(false) }
  }

  Timer {
    id: clock
    running: true
    repeat: true
    interval: 1000
    onTriggered: {
      const now = new Date()
      if (now.getMinutes() !== root.time.getMinutes() || now.getHours() !== root.time.getHours())
        root.time = now

      const elapsed = now.getMinutes() * 60000 + now.getSeconds() * 1000 + now.getMilliseconds()
      const boundary = now.getTime() - elapsed
      if (elapsed < 2200 && boundary !== root.lastHour) {
        root.lastHour = boundary
        root.preview(overlay.screen === Quickshell.screens[0])
      }
    }
    Component.onCompleted: {
      const now = root.time
      root.lastHour = now.getTime() - now.getMinutes() * 60000 - now.getSeconds() * 1000 - now.getMilliseconds()
    }
  }

  Timer {
    id: dismiss
    interval: 2100
    onTriggered: root.showing = false
  }

  WidgetButton {
    id: button
    anchors.fill: parent
    bar: root.bar
    text: root.displayTime
    labelVisible: true
    tooltipText: "点击预览整点钟声和特效"
    onPressed: function(button) {
      if (button === Qt.LeftButton) root.preview(true)
    }
  }

  PanelWindow {
    id: overlay
    screen: root.QsWindow.window ? root.QsWindow.window.screen : null
    visible: root.showing || effect.opacity > 0
    anchors { top: true; right: true; bottom: true; left: true }
    exclusionMode: ExclusionMode.Ignore
    color: "transparent"
    mask: Region {}
    WlrLayershell.namespace: "hourly-chime"
    WlrLayershell.layer: WlrLayer.Overlay
    WlrLayershell.keyboardFocus: WlrKeyboardFocus.None

    Item {
      id: effect
      anchors.fill: parent
      opacity: root.showing ? 1 : 0

      Behavior on opacity {
        NumberAnimation {
          duration: Style.duration(root.showing ? 180 : 120)
          easing.type: Easing.OutCubic
        }
      }

      Rectangle {
        anchors.fill: parent
        color: Qt.rgba(0.02, 0.02, 0.07, 0.54)
      }

      Canvas {
        id: halo
        anchors.centerIn: parent
        width: Math.min(effect.width, effect.height * 1.55)
        height: Math.min(effect.height, width)
        opacity: 0.95
        onWidthChanged: requestPaint()
        onHeightChanged: requestPaint()

        Connections {
          target: root
          function onProgressChanged() { halo.requestPaint() }
          function onShowingChanged() { halo.requestPaint() }
        }

        onPaint: {
          const ctx = getContext("2d")
          ctx.reset()
          ctx.clearRect(0, 0, width, height)
          ctx.translate(width / 2, height / 2)

          const size = Math.min(width, height)
          const progress = Style.duration(280) === 0 ? 1 : root.progress
          const glow = ctx.createRadialGradient(0, 0, 0, 0, 0, size * 0.48)
          glow.addColorStop(0, "#ee080c23")
          glow.addColorStop(0.48, "#de141845")
          glow.addColorStop(0.75, "#55492991")
          glow.addColorStop(1, "#00492991")
          ctx.fillStyle = glow
          ctx.fillRect(-width / 2, -height / 2, width, height)

          const radius = size * 0.33
          const sweep = ctx.createLinearGradient(-radius, radius, radius, -radius)
          sweep.addColorStop(0, "#42eeff")
          sweep.addColorStop(0.38, "#3555c9")
          sweep.addColorStop(0.68, "#d78bff")
          sweep.addColorStop(1, "#caffff")
          ctx.lineCap = "round"

          for (let ring = 0; ring < 3; ++ring) {
            const angle = ring * 2.1 + (progress - 1) * 0.42
            const r = radius * (0.92 + ring * 0.125 + progress * 0.08)
            ctx.beginPath()
            ctx.arc(0, 0, r, angle, angle + 1.72 + ring * 0.16)
            ctx.strokeStyle = sweep
            ctx.globalAlpha = 0.13
            ctx.lineWidth = 11 - ring * 2
            ctx.stroke()
            ctx.globalAlpha = 0.9 - ring * 0.12
            ctx.lineWidth = ring === 0 ? 2.5 : 1.5
            ctx.stroke()
          }

          for (let tick = 0; tick < 60; ++tick) {
            const a = tick * Math.PI / 30
            const outer = radius * 0.91
            const inner = outer - (tick % 5 === 0 ? 9 : 4)
            ctx.beginPath()
            ctx.moveTo(Math.cos(a) * inner, Math.sin(a) * inner)
            ctx.lineTo(Math.cos(a) * outer, Math.sin(a) * outer)
            ctx.strokeStyle = tick % 5 === 0 ? "#9cecff" : "#baaeff"
            ctx.globalAlpha = tick % 5 === 0 ? 0.63 : 0.22
            ctx.lineWidth = 1
            ctx.stroke()
          }

          for (let spark = 0; spark < 24; ++spark) {
            const a = spark * 2.39996
            const distance = radius * (1.08 + progress * (0.12 + spark % 5 * 0.065))
            const tail = distance - (spark % 3 === 0 ? 12 : 5) * (1 - progress * 0.6)
            ctx.beginPath()
            ctx.moveTo(Math.cos(a) * tail, Math.sin(a) * tail)
            ctx.lineTo(Math.cos(a) * distance, Math.sin(a) * distance)
            ctx.strokeStyle = spark % 2 === 0 ? "#6efff2" : "#dd8aff"
            ctx.globalAlpha = 0.24 + 0.61 * (1 - progress)
            ctx.lineWidth = spark % 3 === 0 ? 2 : 1
            ctx.stroke()
          }
        }
      }

      Text {
        anchors.centerIn: parent
        text: root.displayTime
        textFormat: Text.PlainText
        color: "#effdff"
        font.pixelSize: Math.round(Math.min(144, halo.height * 0.16))
        font.family: "monospace"
        font.weight: Font.DemiBold
      }

      NumberAnimation {
        id: flourish
        target: root
        property: "progress"
        from: 0
        to: 1
        duration: Style.duration(280)
        easing.type: Easing.OutCubic
      }
    }
  }
}
