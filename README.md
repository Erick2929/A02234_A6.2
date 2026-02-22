# Actividad 6.2 - Sistema de Reservaciones

Sistema de reservaciones de hotel implementado en Python con pruebas unitarias.

## Estructura del Proyecto

```
├── main.py               # CLI interactivo del sistema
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

## Ejecutar el Programa

Para usar el sistema de reservaciones de forma interactiva:

```bash
python3 main.py
```

El CLI ofrece las siguientes opciones:
- **Gestionar Hoteles:** Crear, eliminar, ver, modificar y listar hoteles
- **Gestionar Clientes:** Crear, eliminar, ver, modificar y listar clientes
- **Gestionar Reservaciones:** Crear, cancelar y listar reservaciones

Los datos se guardan automaticamente en archivos JSON dentro de la carpeta `data/`.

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

### Nota sobre Pylint

La calificacion de Pylint no es 10/10 debido a:
- `C0103 (invalid-name)`: El atributo `DATA_FILE` usa UPPER_CASE porque es una constante de clase, pero Pylint lo detecta como atributo de instancia en los tests
- `R0914 (too-many-locals)`: La funcion del menu de reservaciones tiene mas variables locales de las recomendadas (18/15) debido a la naturaleza interactiva del CLI

Estos warnings son intencionales y no afectan la funcionalidad del programa.
