# Proyecto Final – Framework de Automatización de Pruebas

## Propósito

Framework de pruebas automatizadas en Python que combina:

- **Pruebas de UI** sobre [SauceDemo](https://www.saucedemo.com/) con Selenium WebDriver y el patrón **Page Object Model**.
- **Pruebas de API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con la biblioteca Requests.
- **Reportes HTML**, **logging** y **capturas de pantalla automáticas** cuando una prueba falla.
- **Integración continua** con GitHub Actions.

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing, fixtures y parametrización |
| Selenium WebDriver | Automatización del navegador (Chrome) |
| Requests | Pruebas de API |
| pytest-html | Reporte HTML |
| GitHub Actions | Ejecución automática en cada push |

## Estructura del proyecto

```
├── .github/workflows/tests.yml   # Pipeline de CI (GitHub Actions)
├── data/
│   ├── login_data.json           # Datos de login (válidos e inválidos)
│   └── checkout_data.csv         # Datos de clientes para el checkout
├── pages/                        # Page Object Model
│   ├── base_page.py              # Acciones comunes (click, escribir, esperas)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                       # Pruebas de interfaz
│   │   ├── test_login.py
│   │   ├── test_inventory_cart.py
│   │   └── test_checkout.py
│   └── api/
│       └── test_jsonplaceholder.py
├── utils/
│   ├── api_client.py             # Cliente HTTP con logging
│   ├── data_loader.py            # Lectura de JSON / CSV
│   └── logger.py
├── conftest.py                   # Fixtures (driver, login) y screenshots en fallos
├── pytest.ini                    # Configuración de pytest, reporte y logging
└── requirements.txt
```

## Casos de prueba

**UI (SauceDemo)**

| Test | Descripción |
|---|---|
| `test_login[usuario_valido]` | Login correcto lleva a la página de productos |
| `test_login[usuario_bloqueado]` | ❌ Negativo: usuario bloqueado muestra error |
| `test_login[password_incorrecta]` | ❌ Negativo: credenciales inválidas muestran error |
| `test_login[campos_vacios]` | ❌ Negativo: campos vacíos muestran error |
| `test_logout` | Cerrar sesión vuelve al login |
| `test_sort_by_price_low_to_high` | Ordenar por precio ascendente |
| `test_add_product_to_cart` | Agregar producto y verlo en el carrito |
| `test_remove_product_from_cart` | Quitar un producto del carrito |
| `test_checkout_complete[...]` | Compra completa (un caso por fila del CSV) |
| `test_checkout_without_postal_code_shows_error` | ❌ Negativo: checkout sin código postal |

**API (JSONPlaceholder)**

| Test | Método | Descripción |
|---|---|---|
| `test_get_post` | GET | Valida status 200 y estructura del JSON |
| `test_get_all_posts` | GET | Lista de 100 posts con los campos esperados |
| `test_get_post_not_found` | GET | ❌ Error: recurso inexistente devuelve 404 |
| `test_create_post` | POST | Crea un post y valida status 201 y contenido |
| `test_delete_post` | DELETE | Elimina un post y valida status 200 |
| `test_chained_post_then_author` | GET → GET | Encadenamiento: usa el `userId` de un post para consultar su autor |

**Datos de prueba externos:** los tests de login leen `data/login_data.json` y los de checkout leen `data/checkout_data.csv` mediante `@pytest.mark.parametrize`. Para agregar un caso nuevo alcanza con sumar una entrada al archivo.

## Instalación

Requisitos: Python 3.10 o superior y Google Chrome instalado. El driver de Chrome lo descarga Selenium automáticamente.

```bash
git clone https://github.com/<tu-usuario>/<nombre-del-repo>.git
cd <nombre-del-repo>
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / Mac:
source venv/bin/activate
pip install -r requirements.txt
```

## Ejecución de las pruebas

```bash
pytest                 # todas las pruebas
pytest -m ui           # solo UI
pytest -m api          # solo API
pytest tests/ui/test_login.py   # un archivo
```

Por defecto Chrome se abre en pantalla. Para correr sin ventana:

```bash
# Windows (PowerShell)
$env:HEADLESS="1"; pytest
# Linux / Mac
HEADLESS=1 pytest
```

## Interpretación de los reportes

Después de cada ejecución se generan:

- **`reports/report.html`**: abrirlo en el navegador. Muestra el resumen (pasados / fallados), la duración de cada test y, si uno falla, el detalle del error y **la captura de pantalla adjunta**.
- **`reports/test.log`**: log con los pasos clave (páginas abiertas, clicks, datos ingresados, peticiones HTTP y sus códigos de respuesta). Útil para depurar.
- **`screenshots/`**: capturas de los tests fallidos, con nombre `<nombre_del_test>_<AAAAMMDD_HHMMSS>.png`.

Cada test abre su propio navegador, por lo que las pruebas son independientes: la falla de una no afecta a las demás.

## Integración continua

En cada `push` o pull request, GitHub Actions instala las dependencias y ejecuta todas las pruebas en modo headless. El reporte HTML, el log y las capturas quedan disponibles como artefacto **`reporte-de-pruebas`** en la pestaña **Actions** → ejecución → *Artifacts*.
