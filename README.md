# SnapChef - Aplicación de Generación de Recetas

## Introducción

SnapChef es una aplicación basada en inteligencia artificial para la generación de recetas de cocina. El usuario sube una fotografía de los ingredientes disponibles y la aplicación sugiere platos que pueden prepararse con ellos.

## Tabla de Contenidos

- [Introducción](#introducción)
- [Tecnologías](#tecnologías)
- [Prerrequisitos](#prerrequisitos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Ingredientes Detectados](#ingredientes-detectados)
- [Contribuir](#contribuir)
- [Código de Conducta](#código-de-conducta)
- [Licencia](#licencia)
- [Contacto](#contacto)
- [Créditos](#créditos)

---

## Funcionalidades Principales

- **Detección de ingredientes**: Identificación automática de ingredientes a partir de imágenes.
- **Generación de recetas personalizadas**: Sugerencias de recetas basadas en los ingredientes detectados.

---

## Ingredientes Detectados

La aplicación puede identificar los siguientes ingredientes:

| N.° | Ingrediente        | N.° | Ingrediente         | N.° | Ingrediente          |
|-----|--------------------|-----|---------------------|-----|----------------------|
| 0   | Fideo Tallarín     | 22  | Yuca                | 44  | Leche                |
| 1   | Tomate             | 23  | Guisantes           | 45  | Mango                |
| 2   | Pimiento           | 24  | Alitas de pollo     | 46  | Papaya               |
| 3   | Cebolla            | 25  | Pollo entero        | 47  | Melón                |
| 4   | Lechuga            | 26  | Carne               | 48  | Piña                 |
| 5   | Papa               | 27  | Chuleta de cerdo    | 49  | Plátano maduro       |
| 6   | Ajo                | 28  | Lata de atún        | 50  | Banana               |
| 7   | Apio               | 29  | Lata de sardina     | 51  | Plátano verde        |
| 8   | Col morada         | 30  | Filete de pescado   | 52  | Coco                 |
| 9   | Zanahoria          | 31  | Huevo               | 53  | Pasas                |
| 10  | Jengibre           | 32  | Camarón             | 54  | Chocolate en barra   |
| 11  | Col                | 33  | Cangrejo            | 55  | Nuez                 |
| 12  | Fréjol             | 34  | Chile               | 56  | Aguacate             |
| 13  | Lentejas           | 35  | Queso               | 57  | Canela               |
| 14  | Choclo             | 36  | Salchichas          | 58  | Arroz                |
| 15  | Brócoli            | 37  | Chorizo             | 59  | Limón                |
| 16  | Berenjena          | 38  | Manzana             | 60  | Naranja              |
| 17  | Rábano             | 39  | Pera                | 61  | Harina               |
| 18  | Coliflor           | 40  | Fresa               | 62  | Mora                 |
| 19  | Fréjol largo       | 41  | Uvas                |     |                      |
| 20  | Pepino             | 42  | Sandía              |     |                      |
| 21  | Yuca               | 43  | Pechuga de pollo    |     |                      |

---

## Tecnologías

**Backend**

- Django
- PostgreSQL
- YOLO
- OpenCV
- PyTorch
- Amazon AWS
- OpenAI API

**Frontend**

- HTML
- CSS
- Bootstrap
- JavaScript

---

## Prerrequisitos

### Python

Asegúrese de tener Python instalado. Puede descargarlo desde [https://www.python.org/](https://www.python.org/).

### PostgreSQL

Descargue e instale PostgreSQL desde [https://www.postgresql.org/](https://www.postgresql.org/). Una vez instalado:

1. Cree una base de datos para el proyecto.
2. Cree un usuario con los permisos necesarios sobre la base de datos.
3. Agregue las siguientes variables al archivo `.env`:

```env
DB_NAME=nombre_de_la_base_de_datos
DB_USER=nombre_de_usuario
DB_PASSWORD=contraseña_del_usuario
DB_HOST=dirección_del_host
```

### OpenAI API

Regístrese en [https://platform.openai.com/](https://platform.openai.com/) y agregue su clave al archivo `.env`:

```env
OPENAI_API_KEY=su_clave_de_api
```

### Hunter API

Regístrese en [https://hunter.io/](https://hunter.io/) y agregue su clave al archivo `.env`:

```env
HUNTER_API_KEY=su_clave_de_api
```

### Correo Electrónico

Configure una cuenta de correo electrónico con contraseña de aplicación (recomendado para Gmail con autenticación en dos pasos) y agregue las siguientes variables al archivo `.env`:

```env
EMAIL_HOST_USER=su_correo@ejemplo.com
EMAIL_HOST_PASSWORD=su_contraseña_de_aplicación
```

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://gitlab.com/eva6853339/snapchef.git
```

### 2. Acceder al directorio del proyecto

```bash
cd SnapChef
```

### 3. Crear y activar el entorno virtual

```bash
py -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar la clave secreta

Agregue la siguiente variable al archivo `.env`:

```env
SECRET_KEY=su_clave_secreta
```

Para generar una clave segura:

```bash
python -c 'import secrets; print(secrets.token_urlsafe(50))'
```

### 6. Aplicar migraciones

```bash
py manage.py makemigrations
py manage.py migrate
```

### 7. Crear un superusuario

```bash
py manage.py createsuperuser
```

### 8. Ejecutar el servidor

```bash
py manage.py runserver
```

### 9. Acceder a la aplicación

- Aplicación: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Panel de administración: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Uso

1. Acceda a la aplicación en `http://localhost:8000`.
2. Suba una imagen con los ingredientes disponibles.
3. La aplicación detectará los ingredientes y generará recetas sugeridas.
4. Seleccione la receta de su preferencia.

---

## Estructura del Proyecto

```
SnapChef/
├── apps/               # Aplicaciones Django del proyecto
├── models_detection/   # Modelo de detección de ingredientes
├── SnapChef/           # Configuración principal del proyecto Django
├── static/             # Archivos estáticos (CSS, JS, imágenes)
├── templates/          # Plantillas HTML
└── manage.py           # Script de gestión de Django
```

---

## Contribuir

Las contribuciones son bienvenidas. Puede participar de las siguientes maneras:

- **Reporte de errores**: Cree una *issue* si encuentra algún problema.
- **Sugerencias**: Comparta ideas o mejoras mediante una *issue*.
- **Pull Requests**: Envíe sus mejoras o nuevas funcionalidades a través de un *pull request*.

Para más detalles, consulte el archivo [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Código de Conducta

Este proyecto sigue un [Código de Conducta](CODE_OF_CONDUCT.md) para garantizar un entorno inclusivo y respetuoso para todos los colaboradores.

---

## Licencia

Este proyecto está bajo la [Licencia MIT](LICENSE).

---

## Contacto

Para consultas o comentarios, puede escribir a [lrodriguezh@unemi.edu.ec](mailto:lrodriguezh@unemi.edu.ec).

---

## Créditos

Agradecimiento a todos los colaboradores y a los proyectos de código abierto que hicieron posible este desarrollo.
