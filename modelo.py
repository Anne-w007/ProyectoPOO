from abc import ABC, abstractmethod

# -------------------------------
# INTERFAZ
# -------------------------------
class Evaluable(ABC):

    @abstractmethod
    def calcular_imc(self):
        pass

    @abstractmethod
    def estado_nutricional(self):
        pass


# -------------------------------
# CLASE ABSTRACTA
# -------------------------------
class Persona(ABC):

    def __init__(self, nombre, edad, sexo):
        self._nombre = nombre
        self._edad = edad
        self._sexo = sexo


# -------------------------------
# CONTROL SALUD
# -------------------------------
class ControlSalud(Evaluable):

    def __init__(self, fecha, peso, talla, observacion):
        self._fecha = fecha
        self._peso = peso
        self._talla = talla
        self._observacion = observacion

    def calcular_imc(self):
        return self._peso / (self._talla ** 2)

    def estado_nutricional(self):
        imc = self.calcular_imc()
        if imc < 18.5:
            return "Bajo peso"
        elif imc < 25:
            return "Normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"


# -------------------------------
# ESTUDIANTE
# -------------------------------
class Estudiante(Persona):

    def __init__(self, codigo, nombre, edad, sexo, curso):
        super().__init__(nombre, edad, sexo)
        self._codigo = codigo
        self._curso = curso
        self._controles = []

    def agregar_control(self, control):
        self._controles.append(control)

    def ultimo_resultado(self):
        if not self._controles:
            return "-", "-"
        c = self._controles[-1]
        return round(c.calcular_imc(), 2), c.estado_nutricional()


# -------------------------------
# SISTEMA
# -------------------------------
class SistemaSalud:

    def __init__(self):
        self._estudiantes = {}

    def registrar_estudiante(self, est):
        self._estudiantes[est._codigo] = est

    def registrar_control(self, codigo, control):
        if codigo in self._estudiantes:
            self._estudiantes[codigo].agregar_control(control)

    def obtener_estudiantes(self):
        return self._estudiantes.values()