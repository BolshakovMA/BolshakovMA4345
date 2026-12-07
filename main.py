import sys
from datetime import datetime
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow, QDialog, QVBoxLayout, QTableWidget, QTableWidgetItem
from design import Ui_MainWindow
from database import Database
from arduino import Arduino, get_ports

app = QApplication(sys.argv)
window = QMainWindow()
ui = Ui_MainWindow()
ui.setupUi(window)
db, arduino = Database(), Arduino()
timer = QTimer()
connected, voltage, state = False, 0, {"load": False}

def log(message):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db.db.execute("INSERT INTO events (description, date_time) VALUES (?, ?)", (message, date))
    db.db.commit(); ui.statusbar.showMessage(message)

def open_events():
    dialog, table = QDialog(window), QTableWidget()
    rows = db.db.execute("SELECT description, date_time FROM events ORDER BY id DESC").fetchall()
    dialog.setWindowTitle("Журнал событий"); dialog.resize(650, 400); dialog.setStyleSheet("background:#101b35")
    table.setColumnCount(2); table.setHorizontalHeaderLabels(["Событие", "Дата и время"]); table.setColumnWidth(0, 260); table.setRowCount(len(rows))
    for row, data in enumerate(rows):
        for col, value in enumerate(data): table.setItem(row, col, QTableWidgetItem(str(value)))
    table.horizontalHeader().setStretchLastSection(True)
    table.setStyleSheet("QTableWidget{background:#101b35;color:white;gridline-color:#344563} QHeaderView{background:#101b35} QHeaderView::section{background:#1b2b4b;color:white;padding:6px} QTableCornerButton::section{background:#1b2b4b}")
    QVBoxLayout(dialog).addWidget(table)
    dialog.exec()

def clear_log():
    db.db.execute("DELETE FROM events"); db.db.commit()

def save_limits():
    low, high = ui.minVoltageInput.value(), ui.maxVoltageInput.value()
    if low < high:
        db.save_settings(low, high); log("Пределы напряжения сохранены")

def update_data():
    global voltage
    arduino.send_limits(*db.get_settings())
    value = arduino.read_voltage()
    if not arduino.is_open():
        log("Связь с Arduino потеряна"); connect_device()
        return
    if value is None:
        return
    voltage, status = db.add_measurement(value)
    ui.voltageValue.setText(str(voltage))
    ui.powerStatusLabel.setText(status)
    manual = not ui.autoModeCheckBox.isChecked()
    ui.loadOnButton.setEnabled(manual and status == "Норма")
    ui.loadOffButton.setEnabled(manual)
    if not manual:
        state["load"], old = status == "Норма", state["load"]
        if old != state["load"]: log("Нагрузка подключена автоматически" if state["load"] else "Нагрузка отключена автоматически")
        ui.statusbar.showMessage("Автоматический режим: нагрузка " + ("подключена" if state["load"] else "отключена"))

def connect_device():
    global connected
    if not connected and not arduino.open(ui.portComboBox.currentText()):
        log("Ошибка подключения к порту")
        return
    connected = not connected
    if connected:
        timer.start(1000)
        ui.connectButton.setText("Отключить")
        log("Подключение установлено")
    else:
        timer.stop(); arduino.close()
        ui.connectButton.setText("Подключить")
        ui.loadOnButton.setEnabled(False); ui.loadOffButton.setEnabled(False)
        log("Подключение отключено")

def load_on():
    low, high = db.get_settings()
    if connected and low <= voltage <= high:
        state["load"] = True; log("Нагрузка включена")

def load_off():
    state["load"] = False; log("Нагрузка отключена")

def change_mode():
    automatic = ui.autoModeCheckBox.isChecked()
    ui.loadOnButton.setEnabled(connected and not automatic); ui.loadOffButton.setEnabled(connected and not automatic)
    log("Включен автоматический режим" if automatic else "Включен ручной режим")

low, high = db.get_settings()
ui.minVoltageInput.setValue(low); ui.maxVoltageInput.setValue(high)
ui.portComboBox.addItems(get_ports())
ui.connectButton.clicked.connect(connect_device); ui.saveLimitsButton.clicked.connect(save_limits)
ui.loadOnButton.clicked.connect(load_on); ui.loadOffButton.clicked.connect(load_off)
ui.autoModeCheckBox.toggled.connect(change_mode); timer.timeout.connect(update_data)
ui.eventLogButton.clicked.connect(open_events); ui.clearLogButton.clicked.connect(clear_log)
window.show()
sys.exit(app.exec())
