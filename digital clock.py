import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QVBoxLayout
from PyQt5.QtCore import QTimer,QTime,Qt,QDate

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label=QLabel(self)
        self.date_label=QLabel(self)
        self.timer=QTimer(self)
        self.initUI()


    def initUI(self):
            self.setWindowTitle("DIGITAL CLOCK")
            self.setGeometry(700,400,100,100)

            vbox=QVBoxLayout()
            vbox.addWidget(self.time_label)
            vbox.addWidget(self.date_label)
            self.setLayout(vbox)

            self.time_label.setAlignment(Qt.AlignCenter)
            self.time_label.setStyleSheet("font-size:150px;"
                                          "font-family:times new roman;"
                                          "color:green;")
            
            self.date_label.setAlignment(Qt.AlignCenter)
            self.date_label.setStyleSheet("font-size:40px;"
                                          "font-family:times new roman;"
                                          "color:green;")

            self.setStyleSheet("background-color:black")

            self.timer.timeout.connect(self.update_time)
            self.timer.start(1000)

            self.update_time()


    def update_time(self):
         current_time=QTime.currentTime().toString("hh:mm:ss AP")
         current_date=QDate.currentDate().toString("dddd,MMMM d,yyyy")
         self.time_label.setText(current_time)
         self.date_label.setText(current_date)





app=QApplication(sys.argv)
clock=DigitalClock()
clock.show()
sys.exit(app.exec_())


    