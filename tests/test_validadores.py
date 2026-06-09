"""
Pruebas unitarias del módulo `validadores`.

Convención de nombres: test_<unidad>_<condicion>_<resultado_esperado> y un
docstring con la estructura Given-When-Then (Dado-Cuando-Entonces).
Cada prueba sigue el patrón AAA: Arrange (preparar), Act (actuar), Assert (verificar).
"""

import pytest

from tienda.validadores import (
    es_email_valido,
    fuerza_contrasena,
    normalizar_texto,
)


class TestEsEmailValido:
    @pytest.mark.parametrize(
        "email",
        [
            "usuario@dominio.com",
            "nombre.apellido@empresa.co",
            "user_123@sub.dominio.org",
            "  con.espacios@dominio.com  ",  # se recortan los extremos
        ],
    )
    def test_email_con_formato_correcto_retorna_true(self, email):
        """Dado un correo bien formado, cuando se valida, entonces es válido."""
        # Arrange: el email viene parametrizado.
        # Act:
        resultado = es_email_valido(email)
        # Assert:
        assert resultado is True

    @pytest.mark.parametrize(
        "email",
        [
            "",
            "sin-arroba.com",
            "@dominio.com",
            "usuario@",
            "usuario@dominio",
            "usuario @dominio.com",
            None,
            12345,
        ],
    )
    def test_email_con_formato_incorrecto_retorna_false(self, email):
        """Dado un correo mal formado o inexistente, cuando se valida,
        entonces el resultado es falso."""
        # Act
        resultado = es_email_valido(email)
        # Assert
        assert resultado is False


class TestFuerzaContrasena:
    def test_contrasena_completa_es_fuerte(self):
        """Dada una contraseña con longitud, mayúscula, dígito y especial,
        cuando se evalúa, entonces se clasifica como 'fuerte'."""
        # Arrange
        contrasena = "Segura123!"
        # Act
        nivel = fuerza_contrasena(contrasena)
        # Assert
        assert nivel == "fuerte"

    def test_contrasena_con_dos_criterios_es_media(self):
        """Dada una contraseña que solo cumple longitud y dígito,
        cuando se evalúa, entonces se clasifica como 'media'."""
        # Arrange: 8+ chars y un dígito, pero sin mayúscula ni especial.
        contrasena = "abcdefg1"
        # Act
        nivel = fuerza_contrasena(contrasena)
        # Assert
        assert nivel == "media"

    def test_contrasena_simple_es_debil(self):
        """Dada una contraseña corta y solo con minúsculas, cuando se evalúa,
        entonces se clasifica como 'debil'."""
        # Arrange
        contrasena = "abc"
        # Act
        nivel = fuerza_contrasena(contrasena)
        # Assert
        assert nivel == "debil"

    def test_contrasena_no_textual_lanza_typeerror(self):
        """Dado un valor que no es texto, cuando se evalúa la fuerza,
        entonces se lanza TypeError."""
        # Act / Assert
        with pytest.raises(TypeError):
            fuerza_contrasena(123456)


class TestNormalizarTexto:
    def test_texto_con_espacios_extra_se_colapsa(self):
        """Dado un texto con espacios extremos e internos repetidos,
        cuando se normaliza, entonces queda con un único espacio entre palabras."""
        # Arrange
        texto = "   Laptop    Gamer   Pro  "
        # Act
        resultado = normalizar_texto(texto)
        # Assert
        assert resultado == "Laptop Gamer Pro"

    def test_texto_no_textual_lanza_typeerror(self):
        """Dado un valor no textual, cuando se normaliza, entonces se lanza TypeError."""
        with pytest.raises(TypeError):
            normalizar_texto(None)
