# Actividad 6.2 - Sistema de Reservaciones

Sistema de reservaciones de hotel implementado en Python con pruebas unitarias.

## Estructura del Proyecto

```
├── hotel.py              # Clase Hotel con operaciones CRUD
├── customer.py           # Clase Customer con operaciones CRUD
├── reservation.py        # Clase Reservation
├── test_hotel.py         # Tests unitarios para Hotel
├── test_customer.py      # Tests unitarios para Customer
├── test_reservation.py   # Tests unitarios para Reservation
├── data/                 # Archivos JSON de persistencia
└── README.md
```

## Requisitos

- Python 3.12+
- coverage
- flake8
- pylint

## Instalacion

```bash
python3 -m venv venv
source venv/bin/activate
pip install coverage flake8 pylint
```

## Ejecutar Tests

```bash
python3 -m unittest discover -v
```

## Verificar Cobertura

```bash
coverage run -m unittest discover
coverage report -m
```

## Verificar Linters

```bash
flake8 *.py
pylint *.py
```

## Resultados

- **Tests:** 41 tests pasando
- **Cobertura:** 95%
- **Flake8:** 0 errores
- **Pylint:** 9.94/10
