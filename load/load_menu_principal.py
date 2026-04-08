from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora
from load.load_ventana_calculadora import VentanaCalculadora

class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/menu_principal.ui",self)
        self.showMaximized()
        self.show()
        #Llamar a la venta de calucladora
        self.actionCalculadora.triggered.connect(self.IngresarCalculadora)
        self.actionSalir.triggered.connect(self.salir)
        
    def IngresarCalculadora(self):
        #Crear el objeto de la clase calculadora
        vc = VentanaCalculadora()
        vc.exec()
        
    def salir(self):
        self.close()