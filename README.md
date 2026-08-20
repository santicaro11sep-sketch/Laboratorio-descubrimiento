# Reservation Testing Lab

Suite de pruebas unitarias con **Pytest** para la lógica de negocio de un sistema
de reservas (asesoría, soporte o demostración), construida **sin FastAPI, sin
Uvicorn y sin base de datos real**.

## Objetivo del miniproyecto

Aplicar los conceptos del Módulo II del curso *Pruebas de Software*: patrón
Arrange-Act-Assert, diseño de casos positivos/negativos/frontera,
`pytest.raises`, parametrización, fixtures y pruebas independientes entre sí,
sobre una capa de dominio aislada que más adelante se conectará a una API
FastAPI (siguiente módulo del curso).

## Requisitos previos

- Python 3.12 o superior
- pip

## Creación y activación del entorno virtual

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## Instalación de dependencias

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## Ejecutar la suite de pruebas

Suite completa:

```bash
python -m pytest -v
```

Solo los validadores:

```bash
python -m pytest tests/test_validators.py -v
```

Solo las pruebas relacionadas con duración:

```bash
python -m pytest -k duration -v
```

Detenerse en el primer fallo (depuración):

```bash
python -m pytest -x -v
```

Resultado esperado: **52 pruebas aprobadas**, 0 fallos.

## Reglas de negocio verificadas

| ID | Regla |
|----|-------|
| RN-01 | El nombre del cliente debe tener mínimo 3 caracteres tras eliminar espacios externos. |
| RN-02 | Los servicios permitidos son: `asesoria`, `soporte`, `demostracion`. |
| RN-03 | La duración permitida es únicamente 30 o 60 minutos. |
| RN-04 | No se puede reservar una fecha anterior a la fecha actual recibida por el servicio. |
| RN-05 | Solo se permiten reservas de lunes a viernes. |
| RN-06 | El horario de atención inicia a las 08:00. |
| RN-07 | La reserva debe finalizar como máximo a las 17:00. |
| RN-08 | No pueden existir dos reservas para la misma fecha y hora. |
| RN-09 | Toda reserva creada correctamente queda con estado `confirmed`. |
| RN-10 | Toda reserva válida recibe un código de confirmación generado por una dependencia inyectable y controlable desde las pruebas. |

La correspondencia detallada entre reglas y casos de prueba está en
[`docs/matriz_casos_prueba.md`](docs/matriz_casos_prueba.md).

## Estructura del repositorio

```
reservation-testing-lab/
├── app/
│   ├── __init__.py
│   ├── exceptions.py          # Excepciones del dominio (una por regla de negocio)
│   ├── validators.py          # Validadores puros: nombre, servicio, duración, fecha, hora
│   ├── repositories.py        # Repositorio en memoria (sustituye una BD real)
│   └── reservation_service.py # Orquesta validaciones + repositorio + generador de código
├── tests/
│   ├── conftest.py            # Fixtures compartidas
│   ├── test_validators.py     # Pruebas de cada validador
│   └── test_reservation_service.py  # Pruebas del servicio (create, duplicados, independencia)
├── docs/
│   └── matriz_casos_prueba.md
├── .gitignore
├── pyproject.toml             # Configuración de Pytest (testpaths, addopts, etc.)
├── requirements-dev.txt
└── README.md
```

## Decisiones de diseño

- **Excepciones específicas por regla** (`InvalidCustomerNameError`,
  `InvalidServiceError`, `InvalidDurationError`, `InvalidReservationDateError`,
  `InvalidReservationTimeError`, `DuplicateReservationError`), todas heredando
  de `ReservationDomainError`, para que las pruebas puedan afirmar sobre el
  error exacto y no solo sobre un `ValueError` genérico.
- **Inyección de dependencias** en `ReservationService`: el repositorio y el
  generador de código de confirmación se reciben por constructor, así las
  pruebas pueden sustituirlos por dobles deterministas (nada de `uuid`,
  `random` ni `datetime.now()` dentro de la lógica probada).
- **Repositorio sin estado global**: cada instancia de
  `InMemoryReservationRepository` mantiene su propia lista interna, por lo
  que cada prueba puede recibir un repositorio limpio vía fixture.
- **Fecha de referencia inyectada** (`current_date` como parámetro de
  `create`) en lugar de usar `date.today()` dentro del dominio, para que las
  pruebas sean deterministas y no dependan del día real de ejecución.
