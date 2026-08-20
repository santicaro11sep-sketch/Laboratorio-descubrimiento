"""Pruebas unitarias para app/validators.py.

Cada bloque cubre un validador con casos positivos, negativos y de
frontera, siguiendo la estructura Arrange-Act-Assert.
"""
from datetime import date, time

import pytest

from app.exceptions import (
    InvalidCustomerNameError,
    InvalidDurationError,
    InvalidReservationDateError,
    InvalidReservationTimeError,
    InvalidServiceError,
)
from app.validators import (
    validate_customer_name,
    validate_duration,
    validate_reservation_date,
    validate_reservation_time,
    validate_service,
)

# ---------------------------------------------------------------------------
# RN-01: validate_customer_name
# ---------------------------------------------------------------------------


def test_valid_customer_name_is_returned_stripped():
    # Arrange
    raw_name = "  Ana Torres  "
    # Act
    result = validate_customer_name(raw_name)
    # Assert
    assert result == "Ana Torres"


def test_customer_name_with_external_spaces_only_is_normalized():
    # Arrange
    raw_name = "  Ana  "
    # Act
    result = validate_customer_name(raw_name)
    # Assert
    assert result == "Ana"


@pytest.mark.parametrize("invalid_name", ["", "  ", "Al", " Al "])
def test_customer_name_shorter_than_minimum_raises_error(invalid_name):
    # Arrange / Act / Assert
    with pytest.raises(InvalidCustomerNameError):
        validate_customer_name(invalid_name)


def test_customer_name_at_minimum_length_boundary_is_valid():
    # Arrange: exactamente 3 caracteres tras strip (caso de frontera)
    raw_name = " Ana "
    # Act
    result = validate_customer_name(raw_name)
    # Assert
    assert result == "Ana"


# ---------------------------------------------------------------------------
# RN-02: validate_service
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("service", ["asesoria", "soporte", "demostracion"])
def test_valid_service_is_accepted(service):
    # Act
    result = validate_service(service)
    # Assert
    assert result == service


@pytest.mark.parametrize(
    "raw_service, expected",
    [
        ("ASESORIA", "asesoria"),
        ("  soporte  ", "soporte"),
        ("Demostracion", "demostracion"),
    ],
)
def test_service_is_normalized_case_and_spaces(raw_service, expected):
    # Act
    result = validate_service(raw_service)
    # Assert
    assert result == expected


@pytest.mark.parametrize("invalid_service", ["consultoria", "reunion", "", "asesorias"])
def test_unknown_service_raises_error(invalid_service):
    with pytest.raises(InvalidServiceError):
        validate_service(invalid_service)


# ---------------------------------------------------------------------------
# RN-03: validate_duration
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("duration", [30, 60])
def test_valid_duration_is_accepted(duration):
    # Act
    result = validate_duration(duration)
    # Assert
    assert result == duration


@pytest.mark.parametrize("invalid_duration", [15, 45, 90, 0, -30])
def test_invalid_duration_raises_error(invalid_duration):
    with pytest.raises(InvalidDurationError):
        validate_duration(invalid_duration)


# ---------------------------------------------------------------------------
# RN-04 y RN-05: validate_reservation_date
# ---------------------------------------------------------------------------


def test_valid_future_weekday_date_is_accepted(fixed_current_date):
    # Arrange: martes 7 de enero de 2025
    reservation_date = "2025-01-07"
    # Act
    result = validate_reservation_date(reservation_date, fixed_current_date)
    # Assert
    assert result == date(2025, 1, 7)


def test_same_day_as_current_date_is_accepted(fixed_current_date):
    # Arrange: la fecha actual (lunes) tambien es valida (caso de frontera)
    # Act
    result = validate_reservation_date(fixed_current_date, fixed_current_date)
    # Assert
    assert result == fixed_current_date


def test_past_date_raises_error(fixed_current_date):
    # Arrange: un dia antes de la fecha actual
    past_date = "2025-01-05"
    # Act / Assert
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(past_date, fixed_current_date)


def test_saturday_raises_error(fixed_current_date):
    # Arrange: sabado 11 de enero de 2025
    saturday = "2025-01-11"
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(saturday, fixed_current_date)


def test_sunday_raises_error(fixed_current_date):
    # Arrange: domingo 12 de enero de 2025
    sunday = "2025-01-12"
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date(sunday, fixed_current_date)


def test_invalid_date_format_raises_error(fixed_current_date):
    with pytest.raises(InvalidReservationDateError):
        validate_reservation_date("07/01/2025", fixed_current_date)


# ---------------------------------------------------------------------------
# RN-06 y RN-07: validate_reservation_time
# ---------------------------------------------------------------------------


def test_opening_time_boundary_is_valid():
    # Arrange: exactamente las 08:00 (frontera inferior)
    # Act
    result = validate_reservation_time("08:00", 30)
    # Assert
    assert result == time(8, 0)


def test_last_valid_block_of_the_day_is_accepted():
    # Arrange: 16:30 + 30 min termina exactamente a las 17:00 (frontera superior)
    # Act
    result = validate_reservation_time("16:30", 30)
    # Assert
    assert result == time(16, 30)


def test_reservation_before_opening_time_raises_error():
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time("07:59", 30)


def test_reservation_ending_after_closing_time_raises_error():
    # Arrange: 16:45 + 30 min terminaria a las 17:15
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time("16:45", 30)


def test_reservation_of_60_minutes_ending_after_closing_time_raises_error():
    # Arrange: 16:30 + 60 min terminaria a las 17:30
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time("16:30", 60)


def test_invalid_time_format_raises_error():
    with pytest.raises(InvalidReservationTimeError):
        validate_reservation_time("9am", 30)
