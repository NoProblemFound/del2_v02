# Veckouppgift v35

Denna veckouppgift innehåller separata deluppgifter (`0`, `1` , `2` osc).
Varje delmoment innehåller sin egen källkod, tester och Pytest-konfiguration.

## Mappstruktur

```text
del2_v02/
│
├── 0/
│   ├── src/
│   │   ├── car.py
│   │   └── driver.py
│   │
│   ├── tests/
│   │   ├── unit/
│   │   │   ├── test_car.py
│   │   │   └── test_driver.py
│   │   │
│   │   └── integration/
│   │       └── test_driver_integration.py
│   │
│   ├── conftest.py
│   ├── pytest.ini
│   └── requirement.py
│
├── 1/
│   ├── Bokutlåning.md
│
└── 2/
    ├── src/
    ├── tests/
    ├── conftest.py
    └── pytest.ini
    └── requirement.py
```
## Köra tester

### Moment 0

```bash
cd 0
pytest
```

### Moment 2

```bash
cd 2
pytest
```

## Köra endast unit tester

```bash
pytest -m unit
```

## Köra endast integrationstester

```bash
pytest -m integration
```

## Syfte

Varje katalog (`0`, `1`, `2`, osv) fungerar som ett eget litet projekt med:

- egen källkod
- egna tester
- egen Pytest.ini

Det gör att uppgifterna är separerade och inte påverkar varandras tester.
``