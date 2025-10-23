import sys, os
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt6.QtCore import Qt

def get_root_directory():
    if getattr(sys, 'frozen', False):
        # Если программа запакована в exe (PyInstaller и т.д.)
        return os.path.dirname(sys.executable)
    else:
        # Если запускается как скрипт Python
        return os.path.dirname(os.path.abspath(__file__))

# Устанавливаем корневую папку
ROOT_DIR = get_root_directory()
os.chdir(ROOT_DIR) 

class Programm (QMainWindow):

    def __init__(self):
        super().__init__()
        self.setFixedSize(1000, 700)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setup_ui()
        
    def setup_ui(self):
        central_widget = QMainWindow()
        self.setCentralWidget(central_widget)
        central_widget.setStyleSheet("background-image: url('Assets/back.png');")

        close = QPushButton("Х", self)
        close.setFixedSize(30, 30)
        close.move(960, 10)
        close.setStyleSheet("""
                QPushButton {
                border-radius: 15;
                background-color: #0f1818
                }
                QPushButton:pressed {
                background-color: #1b2323;
                }
            """)
        close.clicked.connect(self.close)

        sv = QPushButton("—", self)
        sv.setFixedSize(30, 30)
        sv.move(925, 10)
        sv.setStyleSheet("""
                QPushButton {
                border-radius: 15;
                background-color: #0f1818
                }
                QPushButton:pressed {
                background-color: #1b2323;
                }
            """)
        sv.clicked.connect(self.showMinimized)

        title = QLabel("FinAnswer - менеджер персональных финансов", self)
        title.setFixedWidth(350)
        title.move(572, 8)
        title.setStyleSheet("font-family: Segoe UI; font-size: 16px; color: white;")

        self.home_button = QPushButton(self)
        self.home_button.setFixedSize(190, 60)
        self.home_button.move(0, 35)
        self.home_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/home_b_act.png');
                }
            """)
        self.home_button.clicked.connect(self.home)
        
        self.income_button = QPushButton(self)
        self.income_button.setFixedSize(190, 60)
        self.income_button.move(0, 100)
        self.income_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/income_b_pass.png');
                }
            """)
        self.income_button.clicked.connect(self.income)
        
        self.expens_button = QPushButton(self)
        self.expens_button.setFixedSize(190, 60)
        self.expens_button.move(0, 165)
        self.expens_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;    
                background-image: url('Assets/expens_b_pass.png');
                }
            """)
        self.expens_button.clicked.connect(self.expens)

        self.settings_button = QPushButton(self)
        self.settings_button.setFixedSize(50, 50)
        self.settings_button.move(15, 630)
        self.settings_button.setStyleSheet("""
                QPushButton {
                border-radius: 25;    
                background-image: url('Assets/settings.png');
                background-color: #0f1818
                }
                QPushButton:pressed {
                background-color: #1b2323;
                }
            """)
        
        self.give_money_button = QPushButton(self)
        self.give_money_button.setFixedSize(140, 50)
        self.give_money_button.move(70, 630)
        self.give_money_button.setStyleSheet("""
                QPushButton {
                border-radius: 25;    
                background-image: url('Assets/money.png');
                background-color: #0f1818;
                }
                QPushButton:pressed {
                background-color: #1b2323;
                }
            """)

    def home(self):
        self.home_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/home_b_act.png');
                }
            """)
        
        self.income_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/income_b_pass.png');
                }
            """)
        
        self.expens_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/expens_b_pass.png');
                }
            """)
    def income(self):
        self.home_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/home_b_pass.png');
                }
            """)
        
        self.income_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/income_b_act.png');
                }
            """)
        
        self.expens_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/expens_b_pass.png');
                }
            """)
    def expens(self):
        self.home_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/home_b_pass.png');
                }
            """)
        
        self.income_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/income_b_pass.png');
                }
            """)
        
        self.expens_button.setStyleSheet("""
                QPushButton {
                border-radius: 1;
                background-image: url('Assets/expens_b_act.png');
                }
            """)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_start_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_start_position)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Programm()
    window.show()
    sys.exit(app.exec())