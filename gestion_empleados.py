# ==========================================
# 1. CLASE EMPLEADO
# Responsabilidad: almacenar datos del empleado
# ==========================================

class Empleado:
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo


# ==========================================
# 2. CLASE CALCULADORA SALARIAL
# Responsabilidad: calcular salarios y bonificaciones
# ==========================================

class CalculadoraSalario:
    def calcular(self, empleado):
        bonificacion = 0

        if empleado.cargo == "Gerente":
            bonificacion = 1000
        elif empleado.cargo == "Desarrollador":
            bonificacion = 500

        return empleado.salario + bonificacion


# ==========================================
# 3. CLASE REPOSITORIO EMPLEADOS
# Responsabilidad: almacenar empleados en archivos
# ==========================================

class RepositorioEmpleados:
    def guardar(self, empleado):
        with open("empleados.txt", "a", encoding="utf-8") as archivo:
            archivo.write(
                f"{empleado.nombre},{empleado.salario},{empleado.cargo}\n"
            )


# ==========================================
# 4. CLASE GENERADOR DE REPORTES
# Responsabilidad: generar reportes de empleados
# ==========================================

class GeneradorReportes:
    def __init__(self, calculadora):
        self.calculadora = calculadora

    def generar(self, empleado):
        print("\n===== REPORTE DE EMPLEADO =====")
        print("Nombre:", empleado.nombre)
        print("Salario:", empleado.salario)
        print("Cargo:", empleado.cargo)
        print("Salario final:", self.calculadora.calcular(empleado))


# ==========================================
# 5. CLASE NOTIFICADOR
# Responsabilidad: gestionar el envío de notificaciones
# ==========================================

class Notificador:
    def enviar(self, empleado, tipo):
        if tipo == "correo":
            print(f"Enviando correo a {empleado.nombre}")

        elif tipo == "sms":
            print(f"Enviando SMS a {empleado.nombre}")

        elif tipo == "whatsapp":
            print(f"Enviando WhatsApp a {empleado.nombre}")

        else:
            print("Tipo de notificación no válido")


# ==========================================
# 6. CLASE SISTEMA DE EMPLEADOS
# Responsabilidad: coordinar las operaciones del sistema
# ==========================================

class SistemaEmpleados:
    def __init__(self):
        self.empleados = []

        self.calculadora = CalculadoraSalario()
        self.repositorio = RepositorioEmpleados()
        self.reportes = GeneradorReportes(self.calculadora)
        self.notificador = Notificador()

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        self.repositorio.guardar(empleado)

    def mostrar_empleados(self):
        for empleado in self.empleados:
            self.reportes.generar(empleado)

    def notificar_empleado(self, empleado, tipo="correo"):
        self.notificador.enviar(empleado, tipo)


# ==========================================
# 7. PROGRAMA PRINCIPAL
# Responsabilidad: ejecutar el sistema
# ==========================================

if __name__ == "__main__":

    sistema = SistemaEmpleados()

    # Crear empleados
    empleado1 = Empleado("Juan Perez", 3000, "Gerente")
    empleado2 = Empleado("Maria Lopez", 2500, "Desarrollador")

    # Registrar empleados
    sistema.agregar_empleado(empleado1)
    sistema.agregar_empleado(empleado2)

    # Mostrar reportes
    sistema.mostrar_empleados()

    # Enviar notificaciones
    sistema.notificar_empleado(empleado1, "correo")
    sistema.notificar_empleado(empleado2, "whatsapp")