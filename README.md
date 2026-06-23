# Fast-ApplAI - Documentación del Proyecto

## Descripción General

Fast-ApplAI es una aplicación web desarrollada con Streamlit que utiliza Inteligencia Artificial Generativa (Google Gemini) para asistir a los usuarios en la creación de currículums vitae (CV) profesionales. La herramienta recopila información proporcionada por el candidato, genera recomendaciones para mejorar su perfil y utiliza IA para estructurar y redactar un CV con formato profesional.

---

## Objetivo

Facilitar la creación de currículums optimizados mediante el uso de IA, ayudando a los usuarios a presentar su experiencia, formación y habilidades de manera clara, profesional y atractiva para procesos de selección laboral.

---

## Tecnologías Utilizadas

* Python
* Streamlit
* Google Gemini API
* python-dotenv
* JSON
* Expresiones regulares (Regex)

---

## Funcionalidades Principales

### 1. Recolección de Datos

La aplicación permite ingresar:

* Nombre completo
* Correo electrónico
* Teléfono
* Perfil de LinkedIn
* Puesto al que aplica
* Formación académica
* Experiencia laboral
* Habilidades técnicas
* Idiomas

### 2. Recomendaciones Inteligentes

Antes de generar el CV, la aplicación analiza la información ingresada y muestra sugerencias para mejorar la calidad del perfil, identificando:

* Campos incompletos
* Falta de experiencia detallada
* Ausencia de logros medibles
* Escasez de habilidades técnicas
* Información académica insuficiente
* Falta de idiomas o datos de contacto

### 3. Normalización de Datos

La información ingresada es procesada para estandarizar ciertos términos técnicos y mejorar la calidad del prompt enviado al modelo de IA.

Ejemplos:

* dev → Developer
* py → Python
* js → JavaScript

### 4. Generación de CV con IA

La aplicación construye dinámicamente un prompt especializado para Google Gemini, solicitando la generación de un CV profesional en formato JSON.

El modelo:

* Redacta un perfil profesional.
* Organiza la formación académica.
* Resume la experiencia laboral.
* Destaca habilidades relevantes.
* Mantiene únicamente la información proporcionada por el usuario.

### 5. Procesamiento de la Respuesta

La respuesta generada por Gemini es validada y convertida desde JSON a un formato de currículum legible para el usuario.

### 6. Visualización del Resultado

El CV generado se muestra directamente en la interfaz de Streamlit, permitiendo copiar el contenido para su posterior utilización.

---

## Flujo de Funcionamiento

1. El usuario completa los campos del formulario.
2. El sistema genera recomendaciones de mejora.
3. El usuario selecciona "Generar CV".
4. Se validan los datos mínimos requeridos.
5. Se construye el prompt para Gemini.
6. Gemini genera una respuesta estructurada en JSON.
7. El sistema procesa la respuesta.
8. Se construye el currículum final.
9. El resultado se muestra en pantalla.

---

## Arquitectura de Componentes

### normalizar_texto()

Responsable de estandarizar términos y abreviaciones frecuentes antes de enviar la información al modelo.

### extraer_json()

Permite extraer y validar respuestas JSON provenientes de la IA, incluso cuando contienen formatos alternativos.

### construir_cv()

Transforma la estructura JSON generada por Gemini en un documento de CV legible.

### generar_recomendaciones()

Analiza la información ingresada y genera sugerencias para fortalecer el perfil profesional.

### Interfaz Streamlit

Gestiona la interacción con el usuario mediante formularios, recomendaciones dinámicas y visualización del resultado final.

---

## Integración con Google Gemini

La aplicación utiliza el modelo:

* gemini-2.5-flash

Configuración utilizada:

* Temperature: 0.3
* Max Output Tokens: 2048

Estas configuraciones permiten obtener respuestas consistentes y estructuradas, reduciendo la variabilidad del modelo.

---

## Casos de Uso

* Estudiantes que buscan crear su primer CV.
* Profesionales que desean mejorar la presentación de su experiencia.
* Personas que buscan optimizar sus postulaciones laborales.
* Usuarios sin experiencia previa en redacción de currículums.

---

## Posibles Mejoras Futuras

* Exportación a PDF.
* Descarga automática del CV.
* Múltiples plantillas de diseño.
* Análisis ATS (Applicant Tracking System).
* Generación de cartas de presentación.
* Integración con LinkedIn.
* Soporte multilenguaje.

---

## Conclusión

Fast-ApplAI demuestra cómo la Inteligencia Artificial Generativa puede aplicarse para automatizar y mejorar la creación de currículums profesionales. Mediante la combinación de Streamlit y Google Gemini, la aplicación ofrece una experiencia simple, accesible y orientada a mejorar la empleabilidad de los usuarios.
