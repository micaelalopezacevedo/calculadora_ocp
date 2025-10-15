# calculadora_final.py
from abc import ABC, abstractmethod

# -------------------------------
# Clase abstracta base
# -------------------------------
class Operacion(ABC):
    @abstractmethod
    def ejecutar(self, a: float, b: float) -> float:
        pass


# -------------------------------
# Operaciones concretas
# -------------------------------
class Suma(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a + b


class Resta(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a - b


class Multiplicacion(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a * b


class Division(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("No se puede dividir entre cero.")
        return a / b


# -------------------------------
# Clase Calculadora
# -------------------------------
class Calculadora:
    def __init__(self):
        self.operaciones = {
            "sumar": Suma(),
            "restar": Resta(),
            "multiplicar": Multiplicacion(),
            "dividir": Division(),
        }

    def ejecutar(self, operacion: str, a: float, b: float) -> float:
        if operacion not in self.operaciones:
            raise ValueError(f"Operación inválida: {operacion}")
        return self.operaciones[operacion].ejecutar(a, b)

    def añadir_operacion(self, nombre, operacion):
        """Permite añadir nuevas operaciones sin modificar el código base."""
        self.operaciones[nombre] = operacion


# -------------------------------
# Nueva operación añadida luego
# -------------------------------
class Potencia(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a ** b


# -------------------------------
# Ejemplo de uso
# -------------------------------
if __name__ == "__main__":
    calc = Calculadora()

    # Añadimos una nueva operación sin tocar el código original
    calc.añadir_operacion("potencia", Potencia())

    print(calc.ejecutar("sumar", 10, 5))         # 15
    print(calc.ejecutar("restar", 10, 5))        # 5
    print(calc.ejecutar("multiplicar", 10, 5))   # 50
    print(calc.ejecutar("dividir", 10, 5))       # 2.0
    print(calc.ejecutar("potencia", 2, 3))       # 8