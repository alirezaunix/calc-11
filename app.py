from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5 import uic

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.out=""
        uic.loadUi(r"/Users/alireza/Desktop/calc/app.ui", self)
        file1=open(r"/Users/alireza/Desktop/calc/style.qcc")
        styleText=file1.read()
        self.setStyleSheet(styleText)
        file1.close()
        self.btn_0.clicked.connect(lambda : self.f1("0"))
        self.btn_1.clicked.connect(lambda : self.f1("1"))
        self.btn_2.clicked.connect(lambda : self.f1("2"))
        self.btn_3.clicked.connect(lambda : self.f1("3"))
        self.btn_4.clicked.connect(lambda : self.f1("4"))
        self.btn_5.clicked.connect(lambda : self.f1("5"))
        self.btn_6.clicked.connect(lambda : self.f1("6"))
        self.btn_7.clicked.connect(lambda : self.f1("7"))
        self.btn_8.clicked.connect(lambda : self.f1("8"))
        self.btn_9.clicked.connect(lambda : self.f1("9"))
        self.btn_add.clicked.connect(lambda : self.f1("+"))
        self.btn_min.clicked.connect(lambda : self.f1("-"))
        self.btn_mul.clicked.connect(lambda : self.f1("*"))
        self.btn_div.clicked.connect(lambda : self.f1("/"))
        self.btn_e.clicked.connect(self.f2)

        self.btn_ac.clicked.connect(self.f3)
        self.btn_back.clicked.connect(self.f4)
    
    def f1(self,x):
        self.out=self.out+x
        self.lcd.setText(self.out)
    def f2(self):
        self.out=str(eval(self.out))
        self.lcd.setText(self.out)
    def f3(self):
        self.out="0"
        self.lcd.setText(self.out)
    def f4(self):
        self.out=self.out[:-1]
        self.lcd.setText(self.out)

    
if __name__=="__main__":
	app = QtWidgets.QApplication([])
	w = MainWindow()
	w.show()
	app.exec()
