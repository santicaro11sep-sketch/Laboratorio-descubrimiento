# Matriz de casos de prueba — Reservation Testing Lab

| ID | Regla | Tipo | Datos de entrada | Resultado esperado | Prueba automatizada |
|----|-------|------|-------------------|---------------------|----------------------|
| CP-01 | RN-01 | Positiva | `"  Ana Torres  "` | Nombre normalizado `"Ana Torres"` | `test_valid_customer_name_is_returned_stripped` |
| CP-02 | RN-01 | Frontera | `" Ana "` (3 caracteres tras strip) | Se acepta, devuelve `"Ana"` | `test_customer_name_at_minimum_length_boundary_is_valid` |
| CP-03 | RN-01 | Negativa | `"Al"`, `""`, `"  "` | `InvalidCustomerNameError` | `test_customer_name_shorter_than_minimum_raises_error` |
| CP-04 | RN-02 | Positiva | `"asesoria"`, `"soporte"`, `"demostracion"` | Se acepta cada servicio | `test_valid_service_is_accepted` |
| CP-05 | RN-02 | Positiva/Normalización | `"ASESORIA"`, `"  soporte  "` | Servicio normalizado en minúsculas | `test_service_is_normalized_case_and_spaces` |
| CP-06 | RN-02 | Negativa | `"consultoria"`, `"reunion"` | `InvalidServiceError` | `test_unknown_service_raises_error` |
| CP-07 | RN-03 | Positiva | `30`, `60` | Se acepta la duración | `test_valid_duration_is_accepted` |
| CP-08 | RN-03 | Negativa | `15`, `45`, `90`, `0`, `-30` | `InvalidDurationError` | `test_invalid_duration_raises_error` |
| CP-09 | RN-04 | Positiva | Fecha = fecha actual (lunes) | Se acepta (frontera de igualdad) | `test_same_day_as_current_date_is_accepted` |
| CP-10 | RN-04 | Negativa | Fecha anterior a la actual | `InvalidReservationDateError` | `test_past_date_raises_error` |
| CP-11 | RN-05 | Negativa | Sábado, domingo | `InvalidReservationDateError` | `test_saturday_raises_error`, `test_sunday_raises_error` |
| CP-12 | RN-05 | Positiva | Martes 7 de enero de 2025 | Fecha válida (día hábil) | `test_valid_future_weekday_date_is_accepted` |
| CP-13 | RN-06 | Frontera | `"08:00"` | Se acepta (frontera inferior) | `test_opening_time_boundary_is_valid` |
| CP-14 | RN-06 | Negativa | `"07:59"` | `InvalidReservationTimeError` | `test_reservation_before_opening_time_raises_error` |
| CP-15 | RN-07 | Frontera | `"16:30"` + 30 min (termina 17:00) | Se acepta (frontera superior) | `test_last_valid_block_of_the_day_is_accepted` |
| CP-16 | RN-07 | Negativa | `"16:45"` + 30 min (termina 17:15) | `InvalidReservationTimeError` | `test_reservation_ending_after_closing_time_raises_error` |
| CP-17 | RN-07 | Negativa | `"16:30"` + 60 min (termina 17:30) | `InvalidReservationTimeError` | `test_reservation_of_60_minutes_ending_after_closing_time_raises_error` |
| CP-18 | RN-08 | Negativa | Dos reservas con la misma fecha y hora | `DuplicateReservationError` | `test_duplicate_reservation_raises_error` |
| CP-19 | RN-08 | Positiva | Misma hora, distinta fecha | No se considera duplicada, se crea | `test_same_time_different_date_is_not_considered_duplicate` |
| CP-20 | RN-09 | Positiva | Datos válidos completos | `reservation.status == "confirmed"` | `test_valid_reservation_is_created_with_confirmed_status` |
| CP-21 | RN-10 | Positiva | Generador inyectado `lambda: "FIXED-CODE-001"` | `confirmation_code == "FIXED-CODE-001"` | `test_confirmation_code_comes_from_injected_dependency` |
| CP-22 | Integración validadores | Positiva | Nombre y servicio con espacios/mayúsculas | Quedan normalizados en la reserva creada | `test_customer_name_and_service_are_normalized_in_created_reservation` |
| CP-23 | Persistencia | Positiva | Reserva válida | Reserva almacenada en el repositorio | `test_valid_reservation_is_stored_in_repository` |
| CP-24 | No persistencia ante error | Negativa | Nombre inválido (`"Al"`) | No queda ninguna reserva guardada | `test_invalid_data_does_not_persist_any_reservation` |
| CP-25 | Parametrización combinada | Negativa | 6 combinaciones de campos inválidos (nombre, servicio, duración, fecha pasada, sábado, hora) | Cada una lanza su excepción específica | `test_create_with_invalid_field_raises_expected_exception` |
| CP-26 | Independencia | — | Repositorio nuevo | `list_all() == []` | `test_new_repository_instance_starts_empty` |
| CP-27 | Independencia | — | Fixture de repositorio en cualquier prueba | Siempre inicia vacío, sin importar el orden | `test_repository_fixture_is_isolated_between_tests` |
| CP-28 | RN-04 | Frontera/Negativa | Formato de fecha inválido (`"07/01/2025"`) | `InvalidReservationDateError` | `test_invalid_date_format_raises_error` |
| CP-29 | RN-06/RN-07 | Negativa | Formato de hora inválido (`"9am"`) | `InvalidReservationTimeError` | `test_invalid_time_format_raises_error` |

**Total de casos ejecutables:** 29 (52 aserciones al expandir la parametrización), superando el mínimo de 15 solicitado.

## Resumen frente a los requisitos mínimos de la suite

| Requisito | Mínimo pedido | Cubierto |
|---|---|---|
| Pruebas positivas | 5 | ✅ (CP-01, 02, 04, 05, 07, 09, 12, 13, 15, 19, 20, 21, 22, 23) |
| Pruebas negativas | 5 | ✅ (CP-03, 06, 08, 10, 11, 14, 16, 17, 18, 24, 25, 28, 29) |
| Casos de frontera | 4 | ✅ (CP-02, 09, 13, 15) |
| Casos parametrizados | 4 | ✅ (`test_customer_name_shorter_than_minimum_raises_error`, `test_valid_service_is_accepted`, `test_service_is_normalized_case_and_spaces`, `test_unknown_service_raises_error`, `test_valid_duration_is_accepted`, `test_invalid_duration_raises_error`, `test_create_with_invalid_field_raises_expected_exception`) |
| Fixtures reutilizables | 4 | ✅ (`fixed_current_date`, `valid_reservation_data`, `reservation_repository`, `deterministic_code_generator`, `reservation_service`) |
| Reserva duplicada | 1 | ✅ CP-18 |
| No persistencia ante error | 1 | ✅ CP-24 |
| Independencia del repositorio | 1 | ✅ CP-26, CP-27 |
