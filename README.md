# Proyecto Final - Framework de Automatización de Testing

![Tests](https://github.com/leylavictoria/proyecto-final-automation-testing-leylavictoria-rodriguez/actions/workflows/tests.yml/badge.svg)

Framework de automatización de pruebas en Python que combina pruebas de **UI** (Selenium WebDriver sobre SauceDemo) y pruebas de **API** (Requests sobre JSONPlaceholder), con Page Object Model, datos externos, reportes HTML con capturas y logging.

## 🎯 Propósito del Proyecto

Automatizar y documentar de forma mantenible los siguientes flujos:

* **UI (https://www.saucedemo.com)**: login válido e inválido, catálogo de productos, carrito de compras y checkout completo.
* **API (https://jsonplaceholder.typicode.com)**: consultas GET, creación con POST, borrado con DELETE y un flujo encadenado de peticiones.

## 🛠️ Tecnologías Utilizadas

* **Python**: lenguaje principal
* **Pytest**: framework de testing (parametrización, fixtures, hooks)
* **Selenium WebDriver**: automatización de la interfaz web
* **Requests**: pruebas de API
* **pytest-html**: reportes HTML
* **Git/GitHub**: control de versiones

## 📁 Estructura del Proyecto

```
proyecto-final-automation-testing-leylavictoria-rodriguez/
├── conftest.py          # Fixtures (navegador, login), captura en fallos y logging por test
├── pytest.ini           # Configuración de pytest y del reporte HTML
├── requirements.txt     # Dependencias
├── pages/               # Page Object Model: una clase por página
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_api.py
├── data/                # Datos de prueba externos
│   ├── login_negativo.csv
│   └── checkout.json
├── utils/
│   ├── helpers.py       # Constantes (URLs, usuarios, timeouts)
│   ├── reader.py        # Lectores de CSV y JSON
│   └── logger.py        # Configuración de logging
├── reports/             # Reporte HTML y capturas (se generan al ejecutar)
└── logs/                # Logs de ejecución (se generan al ejecutar)
```

## ⚙️ Instalación de Dependencias

1. Requisitos: Python 3.9 o superior y Google Chrome instalado.
2. Cloná el repositorio y entrá a la carpeta:

```bash
git clone https://github.com/leylavictoria/proyecto-final-automation-testing-leylavictoria-rodriguez.git
cd proyecto-final-automation-testing-leylavictoria-rodriguez
```

3. (Recomendado) Creá un entorno virtual:

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

4. Instalá las dependencias:

```bash
pip install -r requirements.txt
```

Selenium descarga el ChromeDriver automáticamente (Selenium Manager).

## ▶️ Ejecución de las Pruebas

Todas las pruebas:

```bash
python -m pytest
```

Solo un grupo:

```bash
python -m pytest tests/test_api.py        # API
python -m pytest tests/test_login.py      # Login
python -m pytest tests/test_checkout.py   # Checkout
```

Un caso parametrizado puntual:

```bash
python -m pytest -k "sin_apellido"
```

## 📊 Cómo Interpretar los Reportes

**Reporte HTML** (`reports/reporte.html`): se genera automáticamente en cada ejecución. Muestra cada test con su estado (Passed/Failed), su duración y, en los tests de UI que fallan, la **captura de pantalla** del momento del error. Se abre con cualquier navegador y es autocontenido.

**Capturas** (`reports/screenshots/`): además de ir dentro del reporte, se guardan como archivo con el nombre del test y la fecha/hora (`nombre_test_AAAAMMDD_HHMMSS.png`).

**Logs** (`logs/ejecucion_AAAAMMDD.log`): registran el inicio y fin de cada test, los pasos clave de cada página (login, agregar al carrito, checkout, etc.), las peticiones y respuestas de la API y los fallos con su mensaje. Sirven para reconstruir qué hizo el test antes de fallar.

## ✅ Funcionalidades Implementadas

**Pruebas de UI (Selenium)**
* Login exitoso y 4 escenarios negativos parametrizados desde `data/login_negativo.csv` (credenciales inválidas, usuario bloqueado, usuario vacío, contraseña vacía)
* Verificación del catálogo de productos
* Agregar un producto al carrito y verificarlo
* Checkout completo y 3 escenarios con datos incompletos, parametrizados desde `data/checkout.json`

**Pruebas de API (Requests)**
* GET de un recurso existente (validación de código de estado y estructura del JSON)
* GET de un recurso inexistente (escenario de error, 404)
* POST para crear un recurso (201)
* DELETE de un recurso (200)
* Flujo encadenado: se obtiene un usuario y su ID se usa en la siguiente petición

**Características del framework**
* **Page Object Model**: la lógica de interacción vive en `pages/` y los tests solo describen el escenario
* **Parametrización con datos externos** (CSV y JSON)
* **Capturas automáticas** al fallar, adjuntas al reporte HTML
* **Logging** de los pasos clave
* **Tests independientes**: cada test abre y cierra su propio navegador mediante un fixture

## 🔄 Integración Continua (GitHub Actions)

Cada `push` al repositorio ejecuta automáticamente toda la suite en GitHub Actions (Chrome en modo headless). Al terminar, el reporte HTML, las capturas y los logs quedan guardados como **artefactos**: se descargan desde la pestaña *Actions* → la ejecución → sección *Artifacts* (`reportes-y-logs`).

## 📝 Notas

* JSONPlaceholder simula las operaciones de escritura: el POST devuelve 201 pero no guarda datos, y el DELETE devuelve 200 sin borrar.
* El fixture del navegador desactiva el gestor de contraseñas de Chrome, cuyo aviso de seguridad interfería con los clics en SauceDemo.

## 👤 Autor

Leyla Victoria Rodriguez

Trabajo Final Integrador del curso de Automatización QA.