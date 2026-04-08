from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora

class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_calculadora.ui",self)
        self.show()
        
        self.boton_sumar.clicked.connect(self.botonSumarClick)
        
    def botonSumarClick(self):
        #Enviar los valores de ña caja de texto a 
        #Las propiedades
        
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        #crear el objeto de la clase Calculadora
        #y enviar loss valores como parametro
        cal = Calculadora(num1,num2)
        #Llamara al método que va a realizar la suma
        cal.calcularSuma()
        #Enviar el resultado de la propiedad
        #a la etiqueta de la interfaz.
        self.label_resultado.setText(str(cal.resultado))