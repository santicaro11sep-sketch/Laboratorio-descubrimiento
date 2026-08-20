"""Fixtures reutilizables para toda la suite de pruebas.

Las fixtures que devuelven objetos mutables (diccionario de datos,
repositorio, servicio) se generan de nuevo en cada prueba gracias al
alcance por defecto ("function") de pytest, para no comprometer la
independencia entre pruebas.
"""
from datetime import date

import pytest

from app.repositories import InMemoryReservationRepository
from app.reservation_service import ReservationService


@pytest.fixture
def fixed_current_date() -> date:
    """Fecha de referencia fija y conocida (lunes 6 de enero de 2025).

    Se usa en lugar de date.today() para que las pruebas no dependan del
    dia real en que se ejecuten.
    """
    return date(2025, 1, 6)


@pytest.fixture
def valid_reservation_data() -> dict:
    """Diccionario nuevo con datos validos de reserva (martes 7 de enero, 09:00)."""
    return {
        "customer_name": "Ana Torres",
        "service": "asesoria",
        "duration_minutes": 30,
        "date": "2025-01-07",
        "time": "09:00",
    }


@pytest.fixture
def reservation_repository() -> InMemoryReservationRepository:
    """Instancia nueva del repositorio en memoria, vacia en cada prueba."""
    return InMemoryReservationRepository()


@pytest.fixture
def deterministic_code_generator():
    """Generador de codigos de confirmacion determinista y controlable.

    Devuelve codigos previsibles (CONF-0001, CONF-0002, ...) en lugar de
    valores aleatorios, para poder afirmar sobre el codigo exacto asignado.
    """
    codes = iter(f"CONF-{i:04d}" for i in range(1, 1000))

    def _generate_code() -> str:
        return next(codes)

    return _generate_code


@pytest.fixture
def reservation_service(
    reservation_repository: InMemoryReservationRepository,
    deterministic_code_generator,
) -> ReservationService:
    """Servicio de reservas construido con dependencias controlables desde las pruebas."""
    return ReservationService(
        repository=reservation_repository,
        confirmation_code_generator=deterministic_code_generator,
    )
