"""
Pruebas unitarias del módulo `cuenta`.

Se prueban depósitos, retiros, transferencias, manejo de excepciones de dominio
y el registro de movimientos. Patrón AAA + nomenclatura Given-When-Then.
"""

import pytest

from tienda.cuenta import (
    Cuenta,
    ErrorDeCuenta,
    MontoInvalidoError,
    SaldoInsuficienteError,
)


class TestCreacionCuenta:
    def test_cuenta_nueva_inicia_con_saldo_indicado(self):
        """Dado un titular y un saldo inicial, cuando se crea la cuenta,
        entonces el saldo coincide con el indicado."""
        # Arrange / Act
        cuenta = Cuenta(titular="Ana", saldo_inicial=500.0)
        # Assert
        assert cuenta.saldo == 500.0
        assert cuenta.titular == "Ana"

    def test_cuenta_sin_titular_lanza_valueerror(self):
        """Dado un titular vacío, cuando se crea la cuenta, entonces se lanza ValueError."""
        with pytest.raises(ValueError):
            Cuenta(titular="   ")

    def test_cuenta_con_saldo_negativo_lanza_montoinvalido(self):
        """Dado un saldo inicial negativo, cuando se crea la cuenta,
        entonces se lanza MontoInvalidoError."""
        with pytest.raises(MontoInvalidoError):
            Cuenta(titular="Ana", saldo_inicial=-10.0)


class TestDeposito:
    def test_deposito_incrementa_el_saldo(self, cuenta_con_saldo):
        """Dada una cuenta con 1000, cuando se depositan 250,
        entonces el saldo es 1250 y se registra el movimiento."""
        # Act
        nuevo_saldo = cuenta_con_saldo.depositar(250.0)
        # Assert
        assert nuevo_saldo == 1250.0
        assert cuenta_con_saldo.saldo == 1250.0
        assert cuenta_con_saldo.movimientos[-1] == "DEPOSITO +250.00"

    @pytest.mark.parametrize("monto", [0, -5, "100", True, None])
    def test_deposito_con_monto_invalido_lanza_excepcion(self, cuenta_con_saldo, monto):
        """Dado un monto inválido (cero, negativo o no numérico),
        cuando se deposita, entonces se lanza MontoInvalidoError."""
        with pytest.raises(MontoInvalidoError):
            cuenta_con_saldo.depositar(monto)


class TestRetiro:
    def test_retiro_descuenta_del_saldo(self, cuenta_con_saldo):
        """Dada una cuenta con 1000, cuando se retiran 400,
        entonces el saldo queda en 600."""
        # Act
        nuevo_saldo = cuenta_con_saldo.retirar(400.0)
        # Assert
        assert nuevo_saldo == 600.0
        assert cuenta_con_saldo.movimientos[-1] == "RETIRO -400.00"

    def test_retiro_mayor_al_saldo_lanza_saldoinsuficiente(self, cuenta_vacia):
        """Dada una cuenta sin saldo, cuando se intenta retirar 50,
        entonces se lanza SaldoInsuficienteError y el saldo no cambia."""
        # Act / Assert
        with pytest.raises(SaldoInsuficienteError):
            cuenta_vacia.retirar(50.0)
        assert cuenta_vacia.saldo == 0.0

    def test_retiro_igual_al_saldo_deja_cuenta_en_cero(self, cuenta_con_saldo):
        """Dada una cuenta con 1000, cuando se retira exactamente 1000,
        entonces el saldo queda en 0 (caso límite)."""
        nuevo_saldo = cuenta_con_saldo.retirar(1000.0)
        assert nuevo_saldo == 0.0


class TestTransferencia:
    def test_transferencia_mueve_dinero_entre_cuentas(self, cuenta_con_saldo, cuenta_vacia):
        """Dadas dos cuentas, cuando se transfieren 300 de la primera a la segunda,
        entonces los saldos se actualizan en ambas."""
        # Act
        cuenta_con_saldo.transferir(cuenta_vacia, 300.0)
        # Assert
        assert cuenta_con_saldo.saldo == 700.0
        assert cuenta_vacia.saldo == 300.0
        assert "TRANSFERENCIA" in cuenta_con_saldo.movimientos[-1]

    def test_transferencia_sin_saldo_no_modifica_destino(self, cuenta_vacia):
        """Dada una cuenta sin saldo, cuando se intenta transferir,
        entonces se lanza SaldoInsuficienteError y el destino no se modifica."""
        # Arrange
        destino = Cuenta(titular="Carla", saldo_inicial=100.0)
        # Act / Assert
        with pytest.raises(SaldoInsuficienteError):
            cuenta_vacia.transferir(destino, 50.0)
        assert destino.saldo == 100.0  # el destino permanece intacto

    def test_transferencia_a_si_misma_lanza_error(self, cuenta_con_saldo):
        """Dada una cuenta, cuando se transfiere hacia sí misma,
        entonces se lanza ErrorDeCuenta."""
        with pytest.raises(ErrorDeCuenta):
            cuenta_con_saldo.transferir(cuenta_con_saldo, 10.0)

    def test_transferencia_a_destino_no_cuenta_lanza_typeerror(self, cuenta_con_saldo):
        """Dado un destino que no es una Cuenta, cuando se transfiere,
        entonces se lanza TypeError."""
        with pytest.raises(TypeError):
            cuenta_con_saldo.transferir("no-es-cuenta", 10.0)
