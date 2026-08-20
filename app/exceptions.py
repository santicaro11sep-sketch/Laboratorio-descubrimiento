"""Excepciones del dominio para el sistema de reservas.

Se define una excepcion base (ReservationDomainError) y excepciones especificas
que heredan de ella, para poder distinguir con claridad que regla de negocio
fue incumplida en cada caso.
"""


class ReservationDomainError(Exception):
    """Excepcion base para todos los errores de negocio del dominio de reservas."""


class InvalidCustomerNameError(ReservationDomainError):
    """RN-01: el nombre del cliente no cumple la longitud minima permitida."""


class InvalidServiceError(ReservationDomainError):
    """RN-02: el servicio solicitado no pertenece al conjunto de servicios permitidos."""


class InvalidDurationError(ReservationDomainError):
    """RN-03: la duracion de la reserva no es 30 ni 60 minutos."""


class InvalidReservationDateError(ReservationDomainError):
    """RN-04 / RN-05: la fecha de la reserva es anterior a la actual o cae en fin de semana."""


class InvalidReservationTimeError(ReservationDomainError):
    """RN-06 / RN-07: la hora de la reserva esta fuera del horario de atencion permitido."""


class DuplicateReservationError(ReservationDomainError):
    """RN-08: ya existe una reserva registrada para la misma fecha y hora."""
