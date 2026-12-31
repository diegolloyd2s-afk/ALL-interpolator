import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QDoubleSpinBox, QPushButton
from Cálculos import A4_sat_T
from Tablas import T_A4
app=QApplication(sys.argv)
wdw=QWidget()
wdw.setWindowTitle("Interpolador")
layout=QVBoxLayout(wdw)
tag=QLabel("Temperatura (°C) (0.01 - 373.95)")
layout.addWidget(tag)
box=QDoubleSpinBox()
box.setRange(0.01,373.95)
layout.addWidget(box)
button=QPushButton("Calcular")
result=QLabel("Resultado:")
layout.addWidget(button)
layout.addWidget(result)
def calc():
    T=box.value()
    n=A4_sat_T(T)
    funciones=''
    for func, val in n.items():
        funciones+=f"{func}: {val}\n"
    result.setText(f"funciones:\n {funciones}")
button.clicked.connect(calc)
wdw.show()
app.exec()