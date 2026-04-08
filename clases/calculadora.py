class Calculadora(object):
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2
        self.resultado = 0
        
    def calcularSuma(self):
        self.resultado = self.num1 + self.num2
        return self.resultado
    