from load.load_ventana_calculadora import VentanaCalculadora
from PyQt5 import QtWidgets
from load.load_menu_principal import MenuPrincipal
#Para poder cargar la interfaz y se pueda cerrar
import sys

def main():
    app = QtWidgets.QApplication(sys.argv)
    mp = MenuPrincipal()
    sys.exit(app.exec())
    
if __name__ == "__main__":
    main()