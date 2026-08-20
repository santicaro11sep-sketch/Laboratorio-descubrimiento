"""Validadores de las reglas de negocio del sistema de reservas.

Cada funcion tiene una unica responsabilidad, normaliza su entrada cuando
corresponde y lanza una excepcion especifica del dominio cuando la regla
de negocio asociada no se cumple.
"""
from datetime import date, datetime, time

from app.exceptions import (
    InvalidCustomerNameError,
    InvalidDurationError,
    InvalidReservationDateError,
    InvalidReservationTimeError,
    InvalidServiceError,
)

# --- Constantes de negocio -------------------------------------------------
ALLOWED_SERVICES = {"asesoria", "soporte", "demostracion"}
ALLOWED_DURATIONS = {30, 60}
MIN_NAME_LENGTH = 3
OPENING_TIME = time(8, 0)   # RN-06
CLOSING_TIME = time(17, 0)  # RN-07


def validate_customer_name(name: str) -> str:
    """RN-01: el nombre debe tener minimo 3 caracteres tras eliminar espacios externos.

    Devuelve el nombre ya normalizado (sin espacios al inicio ni al final).
    """
    if name is None:
        raise InvalidCustomerNameError("El nombre del cliente es obligatorio.")

    normalized_name = name.strip()
    if len(normalized_name) < MIN_NAME_LENGTH:
        raise InvalidCustomerNameError(
            f"El nombre del cliente debe tener minimo {MIN_NAME_LENGTH} caracteres."
        )
    return normalized_name


def validate_service(service: str) -> str:
    """RN-02: el servicio debe pertenecer al conjunto de servicios permitidos.

    Devuelve el servicio normalizado (minusculas, sin espacios externos).
    """
    if service is None:
        raise InvalidServiceError("El servicio es obligatorio.")

    normalized_service = service.strip().lower()
    if normalized_service not in ALLOWED_SERVICES:
        raise InvalidServiceError(
            f"El servicio '{service}' no esta permitido. "
            f"Servicios validos: {sorted(ALLOWED_SERVICES)}"
        )
    return normalized_service


def validate_duration(duration_minutes: int) -> int:
    """RN-03: la duracion permitida es unicamente 30 o 60 minutos."""
    if duration_minutes not in ALLOWED_DURATIONS:
        raise InvalidDurationError(
            f"La duracion {duration_minutes} no es valida. "
            f"Valores permitidos: {sorted(ALLOWED_DURATIONS)}"
        )
    return duration_minutes


def _parse_date(value) -> date:
    """Convierte str (YYYY-MM-DD) o date en un objeto date. Uso interno."""
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise InvalidReservationDateError(
                f"Formato de fecha invalido: '{value}'. Use YYYY-MM-DD."
            ) from exc
    raise InvalidReservationDateError(f"Tipo de fecha no soportado: {type(value)!r}")


def validate_reservation_date(reservation_date, current_date: date) -> date:
    """RN-04: no se permite una fecha anterior a la fecha actual recibida por el servicio.
    RN-05: solo se permiten reservas de lunes a viernes.
    """
    parsed_date = _parse_date(reservation_date)

    if parsed_date < current_date:
        raise InvalidReservationDateError(
            "No se puede crear una reserva para una fecha anterior a la fecha actual."
        )

    if parsed_date.weekday() > 4:  # 0=lunes ... 4=viernes, 5=sabado, 6=domingo
        raise InvalidReservationDateError("Solo se permiten reservas de lunes a viernes.")

    return parsed_date


def _parse_time(value) -> time:
    """Convierte str (HH:MM) o time en un objeto time. Uso interno."""
    if isinstance(value, time):
        return value
    if isinstance(value, str):
        try:
            return datetime.strptime(value, "%H:%M").time()
        except ValueError as exc:
            raise InvalidReservationTimeError(
                f"Formato de hora invalido: '{value}'. Use HH:MM."
            ) from exc
    raise InvalidReservationTimeError(f"Tipo de hora no soportado: {type(value)!r}")


def validate_reservation_time(reservation_time, duration_minutes: int) -> time:
    """RN-06: el horario de atencion inicia a las 08:00.
    RN-07: la reserva debe finalizar como maximo a las 17:00.
    """
    parsed_time = _parse_time(reservation_time)

    if parsed_time < OPENING_TIME:
        raise InvalidReservationTimeError("El horario de atencion inicia a las 08:00.")

    start_minutes = parsed_time.hour * 60 + parsed_time.minute
    end_minutes = start_minutes + duration_minutes
    closing_minutes = CLOSING_TIME.hour * 60 + CLOSING_TIME.minute

    if end_minutes > closing_minutes:
        raise InvalidReservationTimeError("La reserva debe finalizar como maximo a las 17:00.")

    return parsed_time
