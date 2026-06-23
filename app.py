import streamlit as st
import os
import re
import json
from dotenv import load_dotenv
from google import genai

# =========================
# CONFIG
# =========================

load_dotenv()

api_key = st.secrets.get("GEMINI_API_KEY")

if not api_key:
    api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=api_key
)

# =========================
# NORMALIZACIÓN
# =========================

def normalizar_texto(texto):
    if not texto:
        return ""
    reemplazos = {
        r"\bdev\b": "Developer",
        r"\bpy\b": "Python",
        r"\bjs\b": "JavaScript",
    }
    texto = texto.lower()
    for k, v in reemplazos.items():
        texto = re.sub(k, v.lower(), texto)
    return texto.capitalize()

# =========================
# EXTRACCIÓN DE JSON
# =========================

def extraer_json(texto):
    texto = texto.strip()
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        pass
    match = re.search(r"```(?:json)?\s*([\s\S]*?)```", texto)
    if match:
        try:
            return json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            pass
    match = re.search(r"(\{[\s\S]*\})", texto)
    if match:
        try:
            return json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            pass
    raise ValueError("No se pudo extraer un JSON válido de la respuesta")

# =========================
# GENERAR CV DESDE JSON
# =========================

def construir_cv(data):
    def v(campo):
        return campo if campo else ""

    cv = f"""
NOMBRE:
{v(data.get("nombre"))}

PERFIL PROFESIONAL:
{v(data.get("perfil"))}

DATOS DE CONTACTO:
- Email: {v(data.get("email"))}
- Teléfono: {v(data.get("telefono"))}
- LinkedIn: {v(data.get("linkedin"))}

FORMACIÓN ACADÉMICA:
{v(data.get("formacion"))}

EXPERIENCIA LABORAL:
{v(data.get("exp1"))}
{v(data.get("exp2"))}
{v(data.get("exp3"))}

HABILIDADES:
{v(data.get("hab1"))}
{v(data.get("hab2"))}
{v(data.get("hab3"))}

IDIOMAS:
{v(data.get("idioma1"))}
{v(data.get("idioma2"))}
"""

    return cv.strip()

# =========================
# RECOMENDACIONES
# =========================

def generar_recomendaciones(nombre, email, telefono, linkedin, puesto, estudios, experiencia, habilidades, idiomas):
    recomendaciones = []

    campos_vacios = []
    if not nombre:
        campos_vacios.append("Nombre")
    if not email:
        campos_vacios.append("Email")
    if not telefono:
        recomendaciones.append("📞 **Agregá un teléfono** — es clave para que los reclutadores puedan contactarte rápido.")
    if not linkedin:
        recomendaciones.append("🔗 **Incluí tu LinkedIn** — el 87% de los recruiters lo revisa. Si no tenés, crealo y completalo con tu experiencia.")
    if not puesto:
        recomendaciones.append("🎯 **Especificá el puesto al que aplicás** — permite que la IA afine el perfil profesional y destaque lo más relevante.")

    if not estudios:
        recomendaciones.append("📚 **Completá tu formación académica** — incluso si es un curso corto, suma. Incluí institución y año.")
    else:
        if len(estudios.split()) < 5:
            recomendaciones.append("📚 **Ampliar la formación académica** — agregá más detalles como institución, año, y si fue un título, curso o diplomatura.")

    if not experiencia:
        recomendaciones.append("💼 **Agregá experiencia laboral** — aunque sea un proyecto freelance o una pasantía. Describí tus responsabilidades y logros.")
    else:
        lineas = [l.strip() for l in experiencia.split("\n") if l.strip()]
        if len(lineas) < 3:
            recomendaciones.append("💼 **Sumá más experiencia** — detallá cada puesto con empresa, período y 2-3 logros concretos con resultados medibles.")
        tiene_logros = any("-" in l or "•" in l or "logré" in l.lower() or "reduje" in l.lower() or "aumenté" in l.lower() or "%" in l for l in lineas)
        if not tiene_logros:
            recomendaciones.append("📈 **Usá logros con métricas** — en vez de solo responsabilidades, incluí datos como \"reduje tiempos en un 30%\" o \"aumenté cobertura de tests al 90%\".")

    if not habilidades:
        recomendaciones.append("🛠️ **Completá tus habilidades técnicas** — listá tecnologías, herramientas y lenguajes que manejes. Separalos por coma.")
    else:
        skills = [s.strip() for s in habilidades.replace("\n", ",").split(",") if s.strip()]
        if len(skills) < 3:
            recomendaciones.append("🛠️ **Agregá más habilidades** — cuantas más tecnologías relevantes incluyas, mejor van a matchear los filtros automáticos de los recruiters.")

    if not idiomas:
        recomendaciones.append("🌐 **Incluí tus idiomas** — aunque sea nivel básico, sumá. Usá el formato: Idioma - Nivel (ej: Inglés B2 intermedio).")

    if not recomendaciones:
        recomendaciones.append("✅ **¡Tus datos están completos!** Revisá que cada sección tenga información específica y logros medibles para maximizar el impacto.")

    return recomendaciones

# =========================
# UI
# =========================

st.set_page_config(page_title="Fast-ApplAI", page_icon="🚀")

st.markdown("<h1 style='text-align:center;'>🚀 Fast-ApplAI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Generador de CV profesional con IA</p>", unsafe_allow_html=True)

st.divider()

nombre = st.text_input("Nombre", placeholder="Ej: Juan Pérez")
email = st.text_input("Email", placeholder="Ej: juan@gmail.com")
telefono = st.text_input("Teléfono", placeholder="Ej: +54 11 1234-5678")
linkedin = st.text_input("LinkedIn", placeholder="Ej: linkedin.com/in/juanperez")
puesto = st.text_input("Puesto al que aplica", placeholder="Ej: Python Developer")
estudios = st.text_area("Formación académica", placeholder="Ej: Ingeniería Informática - UBA (2018-2023)\nCurso de Data Science - Coderhouse (2024)")
experiencia = st.text_area("Experiencia laboral", placeholder="Ej: Desarrollador Backend - TechCorp (2022-actualidad)\n  • Desarrollo de APIs REST con Django y PostgreSQL\n  • Optimización de consultas SQL, reduciendo tiempos en un 30%\n\nAnalista de Sistemas - EmpresaX (2020-2022)\n  • Mantenimiento de plataforma web con Python y Flask\n  • Coordinación con equipo de QA")
habilidades = st.text_area("Habilidades técnicas", placeholder="Ej: Python, Django, FastAPI, PostgreSQL, Docker, Git,\nAWS, Redis, API REST, SQL, Linux")
idiomas = st.text_area("Idiomas", placeholder="Ej: Español nativo\nInglés avanzado (C1) - First Certificate\nPortugués básico")

# =========================
# RECOMENDACIONES PREVIAS (siempre visibles)
# =========================

with st.expander("💡 Recomendaciones para mejorar tu CV", expanded=True):
    recomendaciones = generar_recomendaciones(
        nombre, email, telefono, linkedin, puesto,
        estudios, experiencia, habilidades, idiomas
    )
    for rec in recomendaciones:
        st.markdown(rec)

# =========================
# BOTÓN
# =========================

if st.button("🚀 Generar CV"):

    if not nombre or not email:
        st.error("Completá al menos Nombre y Email para generar el CV")
        st.stop()

    puesto = normalizar_texto(puesto)
    experiencia = normalizar_texto(experiencia)
    habilidades = normalizar_texto(habilidades)

    prompt = f"""
Sos un senior HR specialist con 15 años de experiencia en selección de talento tech. Tu tarea es redactar un CV profesional y atractivo para el candidato cuyos datos están más abajo.

Devuelve SOLO un JSON válido, sin markdown, sin etiquetas ```, sin texto adicional. No inventes información que el candidato no haya proporcionado.

Estructura exacta:

{{"nombre": "", "perfil": "", "email": "", "telefono": "", "linkedin": "", "formacion": "", "exp1": "", "exp2": "", "exp3": "", "hab1": "", "hab2": "", "hab3": "", "idioma1": "", "idioma2": ""}}

Reglas estrictas:
- "nombre": nombre completo del candidato
- "perfil": resumen profesional de 2-3 líneas como lo escribiría un recruiter senior (destacar años de experiencia, tecnologías principales, tipo de rol)
- "email", "telefono", "linkedin": copiar exactamente lo proporcionado
- "formacion": redactar en formato profesional si hay datos, si no hay datos dejar string vacío
- "exp1", "exp2", "exp3": redactar cada experiencia como una línea de CV real (empresa, período, logro concreto). Si el candidato no dio datos, dejar string vacío. NO INVENTES.
- "hab1", "hab2", "hab3": cada una una tecnología o skill clave. Vacío si no hay datos.
- "idioma1", "idioma2": idiomas con nivel. Vacío si no hay datos.

Datos del candidato:
Nombre: {nombre}
Email: {email}
Teléfono: {telefono}
LinkedIn: {linkedin}
Puesto: {puesto}
Estudios: {estudios}
Experiencia: {experiencia}
Habilidades: {habilidades}
Idiomas: {idiomas}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "temperature": 0.3,
                "max_output_tokens": 2048
            }
        )

        raw = response.text.strip()

        data = extraer_json(raw)

        cv = construir_cv(data)

        st.success("✅ CV generado correctamente")

        # Mostrar CV en un bloque de código con botón de copia integrado
        st.code(cv, language="text")

    except Exception as e:
        st.error(f"Error procesando respuesta: {e}")
