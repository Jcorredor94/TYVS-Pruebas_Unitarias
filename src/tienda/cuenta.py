"""
Módulo de cuenta (billetera del cliente).

Encapsula el saldo de un cliente y las operaciones de depósito, retiro y
transferencia, aplicando reglas de negocio y lanzando excepciones de dominio
ante operaciones inválidas. Es un buen ejemplo para probar manejo de estado,
casos límite y excepciones.
"""

from __future__ import annotations


class ErrorDeCuenta(Exception):
    """Excepción base para errores del dominio de cuentas."""


class SaldoInsuficienteError(ErrorDeCuenta):
    """Se intenta retirar/transferir más dinero del disponible."""


class MontoInvalidoError(ErrorDeCuenta):
    """El monto de una operación es nulo, negativo o no numérico."""


class Cuenta:
    """Cuenta/billetera con un saldo en una moneda determinada."""

    def __init__(self, titular: str, saldo_inicial: float = 0.0) -> None:
        if not isinstance(titular, str) or not titular.strip():
            raise ValueError("El titular es obligatorio.")
        self._validar_monto(saldo_inicial, permitir_cero=True)
        self.titular = titular.strip()
        self._saldo = round(float(saldo_inicial), 2)
        self._movimientos: list[str] = []

    @property
    def saldo(self) -> float:
        return self._saldo

    @property
    def movimientos(self) -> list[str]:
        # Se devuelve una copia para preservar el encapsulamiento.
        return list(self._movimientos)

    @staticmethod
    def _validar_monto(monto, permitir_cero: bool = False) -> None:
        if isinstance(monto, bool) or not isinstance(monto, (int, float)):
            raise MontoInvalidoError("El monto debe ser numérico.")
        if monto < 0 or (monto == 0 and not permitir_cero):
            raise MontoInvalidoError("El monto debe ser mayor que cero.")

    def depositar(self, monto: float) -> float:
        """Agrega `monto` al saldo y devuelve el nuevo saldo."""
        self._validar_monto(monto)
        self._saldo = round(self._saldo + monto, 2)
        self._movimientos.append(f"DEPOSITO +{monto:.2f}")
        return self._saldo

    def retirar(self, monto: float) -> float:
        """Descuenta `monto` del saldo y devuelve el nuevo saldo."""
        self._validar_monto(monto)
        if monto > self._saldo:
            raise SaldoInsuficienteError(
                f"Saldo insuficiente: disponible {self._saldo:.2f}, solicitado {monto:.2f}."
            )
        self._saldo = round(self._saldo - monto, 2)
        self._movimientos.append(f"RETIRO -{monto:.2f}")
        return self._saldo

    def transferir(self, destino: "Cuenta", monto: float) -> None:
        """Transfiere `monto` desde esta cuenta hacia `destino`."""
        if not isinstance(destino, Cuenta):
            raise TypeError("El destino debe ser una Cuenta.")
        if destino is self:
            raise ErrorDeCuenta("No se puede transferir a la misma cuenta.")
        # El retiro valida monto y saldo; si falla, no se altera el destino.
        self.retirar(monto)
        destino.depositar(monto)
        self._movimientos.append(f"TRANSFERENCIA -> {destino.titular} -{monto:.2f}")
