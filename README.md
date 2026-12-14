# 🔍 Fraud Detection Pipeline

Sistema de detección de transacciones fraudulentas basado en Machine Learning, desarrollado con Python y FastAPI. El proyecto permite analizar información de transacciones financieras y clasificarlas como legítimas o fraudulentas mediante un modelo de aprendizaje automático.

La aplicación integra un modelo previamente entrenado, un pipeline de preprocesamiento y almacenamiento de artefactos en Amazon S3, ofreciendo una API REST para realizar predicciones en tiempo real.

## 🚀 Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje principal |
| FastAPI | Desarrollo de API REST |
| Scikit-learn | Modelo de Machine Learning y preprocesamiento |
| Pandas | Manipulación de datos |
| NumPy | Operaciones numéricas |
| Joblib | Serialización y carga de modelos |
| Boto3 | Integración con AWS S3 |
| Docker | Contenerización de la aplicación |
| Uvicorn | Servidor ASGI |
| HTML, CSS y JavaScript | Interfaz web |

## 🧠 Funcionamiento del proyecto

El sistema utiliza un modelo de Machine Learning previamente entrenado para identificar patrones asociados con transacciones fraudulentas.

El flujo general de funcionamiento es:

1. **Recepción de datos:** el usuario proporciona información de una transacción financiera.
2. **Preprocesamiento:** se preparan las variables de entrada utilizando el preprocesador entrenado.
3. **Transformación:** se generan las características necesarias para el modelo, incluyendo la transformación logarítmica del monto de la transacción.
4. **Predicción:** el modelo analiza los datos y determina si la transacción es fraudulenta o legítima.
5. **Resultado:** se devuelve la clasificación y la probabilidad estimada de fraude.

## ☁️ Integración con AWS

El proyecto utiliza Amazon S3 para almacenar los artefactos necesarios para realizar las predicciones.

Los archivos descargados desde el bucket son:

- `modelo/modelo_arbol.joblib`: modelo de Machine Learning entrenado.
- `modelo/preprocesador.joblib`: pipeline de preprocesamiento de datos.

La aplicación utiliza Boto3 para recuperar estos archivos durante su inicialización.

## 📂 Estructura del proyecto

```text
Pipeline/
│
├── static/
│   └── index.html
│
├── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## ⚙️ Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/Rogermuf/Pipeline.git
cd Pipeline
```

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

Activar el entorno virtual:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar AWS

Es necesario contar con credenciales de AWS que tengan permisos de lectura sobre el bucket S3 donde se almacenan los modelos.

Se recomienda configurar las credenciales mediante AWS CLI o variables de entorno, evitando almacenar claves directamente en el código fuente.

También se debe verificar la configuración del bucket y la región de AWS en `main.py`.

### 5. Ejecutar la aplicación

```bash
uvicorn main:app --reload
```

La aplicación estará disponible en:

- **Aplicación web:** http://localhost:8000
- **Documentación interactiva de la API:** http://localhost:8000/docs

## 🔌 API REST

### Endpoint de predicción

`POST /predecir`

Permite enviar los datos de una transacción para obtener una clasificación mediante el modelo entrenado.

**Ejemplo de solicitud:**

```json
{
    "TransactionAmt": 150.75,
    "hora_aprox": 14,
    "tiene_identidad": 1,
    "ProductCD": "W",
    "card4": "visa",
    "card6": "debit",
    "P_emaildomain": "gmail.com",
    "M4": "M2",
    "DeviceType": "desktop",
    "id_30": "Windows 10",
    "id_31": "chrome"
}
```

**Ejemplo de respuesta:**

```json
{
    "prediccion": 0,
    "etiqueta": "LEGÍTIMA",
    "probabilidad_fraude": 0.0235
}
```

Los resultados incluyen:

- `prediccion`: clasificación numérica del modelo (0 o 1).
- `etiqueta`: resultado de la clasificación (LEGÍTIMA o FRAUDE).
- `probabilidad_fraude`: probabilidad estimada de que la transacción sea fraudulenta.

## 🐳 Ejecución con Docker

El proyecto incluye un Dockerfile para construir una imagen de la aplicación.

**Construir la imagen:**

```bash
docker build -t fraud-detection .
```

**Ejecutar el contenedor:**

```bash
docker run -p 8000:80 fraud-detection
```

La aplicación estará disponible en http://localhost:8000.

Es importante proporcionar al contenedor las credenciales y permisos necesarios para acceder a Amazon S3.

## 🎯 Objetivos del proyecto

- Aplicar técnicas de Machine Learning para la detección de fraude financiero.
- Implementar un pipeline de preprocesamiento para transformar los datos antes de la predicción.
- Desarrollar una API REST utilizando FastAPI.
- Integrar servicios de almacenamiento en la nube mediante AWS S3.
- Implementar una solución contenerizada utilizando Docker.
- Facilitar la evaluación de transacciones mediante predicciones automatizadas.

## 🔮 Mejoras futuras

- Implementar monitoreo del rendimiento del modelo.
- Incorporar mecanismos de autenticación y autorización para la API.
- Automatizar el proceso de entrenamiento y actualización del modelo.
- Implementar registros de predicciones para análisis posteriores.
- Desplegar la aplicación en una infraestructura escalable de AWS.

## 👨‍💻 Autor

**Rogermuf**

GitHub: [@Rogermuf](https://github.com/Rogermuf)

---

*Proyecto desarrollado con fines académicos y de aprendizaje, enfocado en Machine Learning, análisis de datos, desarrollo backend e integración de servicios en la nube.*
