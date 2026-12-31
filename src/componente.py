from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

RUTA_EMPLEADOS_POR_DEFECTO = Path("empleados.txt")


@dataclass(frozen=True)
class Empleado:
    """Datos inmutables de un empleado."""

    nombre: str
    salario: float
    cargo: str

    def __post_init__(self) -> None:
        if not self.nombre.strip():
            raise ValueError("El nombre del empleado no puede estar vacío.")
        if self.salario < 0:
            raise ValueError("El salario base no puede ser negativo.")
        if not self.cargo.strip():
            raise ValueError("El cargo del empleado no puede estar vacío.")


# ==========================================
# PATRÓN STRATEGY: BONIFICACIÓN / SALARIO
# ==========================================

class EstrategiaBonificacion(ABC):
    """Contrato para calcular la bonificación según el cargo."""

    @abstractmethod
    def calcular_bonificacion(self, empleado: Empleado) -> float:
        """Retorna el monto de bonificación."""


class BonoGerente(EstrategiaBonificacion):
    MONTO = 1000.0

    def calcular_bonificacion(self, empleado: Empleado) -> float:
        return self.MONTO


class BonoDesarrollador(EstrategiaBonificacion):
    MONTO = 500.0

    def calcular_bonificacion(self, empleado: Empleado) -> float:
        return self.MONTO


class BonoBase(EstrategiaBonificacion):
    def calcular_bonificacion(self, empleado: Empleado) -> float:
        return 0.0


class CalculadoraSalario:
    """Calcula el salario total delegando la bonificación a estrategias."""

    def __init__(self, estrategias: dict[str, EstrategiaBonificacion] | None = None) -> None:
        self._estrategias: dict[str, EstrategiaBonificacion] = estrategias or {
            "gerente": BonoGerente(),
            "desarrollador": BonoDesarrollador(),
        }
        self._estrategia_por_defecto = BonoBase()

    def calcular(self, empleado: Empleado) -> float:
        clave = empleado.cargo.strip().lower()
        estrategia = self._estrategias.get(clave, self._estrategia_por_defecto)
        return empleado.salario + estrategia.calcular_bonificacion(empleado)


# ==========================================
# PATRÓN REPOSITORY: PERSISTENCIA
# ==========================================

class RepositorioEmpleados(ABC):
    """Contrato para persistir empleados sin acoplar el dominio al medio."""

    @abstractmethod
    def guardar(self, empleado: Empleado) -> None:
        """Guarda un registro de empleado."""


class RepositorioArchivoTexto(RepositorioEmpleados):
    """Implementación en archivo de texto plano (CSV simple)."""

    def __init__(self, ruta_archivo: Path = RUTA_EMPLEADOS_POR_DEFECTO) -> None:
        self._ruta_archivo = ruta_archivo

    def guardar(self, empleado: Empleado) -> None:
        linea = f"{empleado.nombre},{empleado.salario},{empleado.cargo}\n"
        with self._ruta_archivo.open("a", encoding="utf-8") as archivo:
            archivo.write(linea)


# ==========================================
# PATRÓN STRATEGY: NOTIFICACIONES
# ==========================================

class EstrategiaNotificacion(ABC):
    """Contrato para enviar notificaciones por un canal específico."""

    @abstractmethod
    def enviar(self, empleado: Empleado, mensaje: str) -> str:
        """Envía el mensaje y retorna el comprobante textual."""


class NotificadorCorreo(EstrategiaNotificacion):
    def enviar(self, empleado: Empleado, mensaje: str) -> str:
        return f"[CORREO] {empleado.nombre}: {mensaje}"


class NotificadorSMS(EstrategiaNotificacion):
    def enviar(self, empleado: Empleado, mensaje: str) -> str:
        return f"[SMS] {empleado.nombre}: {mensaje}"


class NotificadorWhatsApp(EstrategiaNotificacion):
    def enviar(self, empleado: Empleado, mensaje: str) -> str:
        return f"[WHATSAPP] {empleado.nombre}: {mensaje}"


class Notificador:
    """Despacha notificaciones usando la estrategia configurada."""

    def __init__(self, estrategia: EstrategiaNotificacion) -> None:
        self._estrategia = estrategia

    def cambiar_estrategia(self, estrategia: EstrategiaNotificacion) -> None:
        self._estrategia = estrategia

    def enviar(self, empleado: Empleado, mensaje: str) -> str:
        if not mensaje.strip():
            raise ValueError("El mensaje de notificación no puede estar vacío.")
        resultado = self._estrategia.enviar(empleado, mensaje)
        print(resultado)
        return resultado


# ==========================================
# REPORTES Y COORDINACIÓN (DIP)
# ==========================================

class GeneradorReportes:
    """Construye el reporte textual de un empleado."""

    def __init__(self, calculadora: CalculadoraSalario) -> None:
        self._calculadora = calculadora

    def generar(self, empleado: Empleado) -> str:
        salario_final = self._calculadora.calcular(empleado)
        return (
            "\n===== REPORTE DE EMPLEADO =====\n"
            f"Nombre: {empleado.nombre}\n"
            f"Salario base: {empleado.salario}\n"
            f"Cargo: {empleado.cargo}\n"
            f"Salario final: {salario_final}"
        )


class SistemaEmpleados:
    """Coordina casos de uso recibiendo dependencias por inyección."""

    def __init__(
        self,
        repositorio: RepositorioEmpleados,
        calculadora: CalculadoraSalario,
        reportes: GeneradorReportes,
        notificador: Notificador,
    ) -> None:
        self._repositorio = repositorio
        self._calculadora = calculadora
        self._reportes = reportes
        self._notificador = notificador
        self._empleados: list[Empleado] = []

    def registrar_empleado(self, empleado: Empleado) -> None:
        self._empleados.append(empleado)
        self._repositorio.guardar(empleado)

    def mostrar_reportes(self) -> None:
        for empleado in self._empleados:
            print(self._reportes.generar(empleado))

    def notificar_empleado(self, empleado: Empleado, mensaje: str) -> str:
        return self._notificador.enviar(empleado, mensaje)


if __name__ == "__main__":
    repositorio = RepositorioArchivoTexto(RUTA_EMPLEADOS_POR_DEFECTO)
    calculadora = CalculadoraSalario()
    reportes = GeneradorReportes(calculadora)
    notificador = Notificador(NotificadorCorreo())

    sistema = SistemaEmpleados(
        repositorio=repositorio,
        calculadora=calculadora,
        reportes=reportes,
        notificador=notificador,
    )

    empleado_1 = Empleado("Ana Quispe", 3000.0, "Gerente")
    empleado_2 = Empleado("Carlos Mamani", 2500.0, "Desarrollador")

    sistema.registrar_empleado(empleado_1)
    sistema.registrar_empleado(empleado_2)
    sistema.mostrar_reportes()

    sistema.notificar_empleado(empleado_1, "Bienvenido al sistema.")
    notificador.cambiar_estrategia(NotificadorWhatsApp())
    sistema.notificar_empleado(empleado_2, "Revisa tu boleta de pago.")
