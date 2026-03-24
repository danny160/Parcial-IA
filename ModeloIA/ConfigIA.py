import lmstudio as lms
from fastapi import FastAPI, Body
from typing import Dict

app = FastAPI(title="Evaluador Profesional de Estrés")

# Modelo LM Studio 
model = lms.llm("llama-3.2-3b-instruct")

# -------------------------------
# 🔹 ANALISIS POR DIMENSIONES
# -------------------------------
def analizar_dimensiones(respuestas: Dict[str, int]):

    dimensiones = {
        "Sueño": [],
        "Ansiedad": [],
        "Fatiga": [],
        "Cognición": [],
        "Emocional": []
    }

    for key, value in respuestas.items():
        if "sueno" in key:
            dimensiones["Sueño"].append(value)
        elif "ansiedad" in key:
            dimensiones["Ansiedad"].append(value)
        elif "fatiga" in key:
            dimensiones["Fatiga"].append(value)
        elif "cognicion" in key:
            dimensiones["Cognición"].append(value)
        elif "emocional" in key:
            dimensiones["Emocional"].append(value)

    promedios = {}
    niveles = {}

    for dim, valores in dimensiones.items():
        if valores:
            promedio = round(sum(valores) / len(valores), 2)
        else:
            promedio = 0

        promedios[dim] = promedio

        # Clasificación interpretativa (más profesional)
        if promedio <= 2:
            niveles[dim] = "Bajo"
        elif promedio <= 3.5:
            niveles[dim] = "Moderado"
        else:
            niveles[dim] = "Alto"

    return promedios, niveles


# -------------------------------
# 🔹 PROMPT 
# -------------------------------
def generar_prompt(promedios, niveles, respuestas):

    prompt = f"""
Actúa como un analista en bienestar psicológico.

Se aplicó un instrumento tipo Likert (1 a 5) basado en frecuencia de síntomas durante la última semana.

Resultados por dimensión:
Promedios: {promedios}
Niveles: {niveles}

Respuestas individuales:
{respuestas}

Tareas:
1. Realiza un análisis general del estado del usuario (máximo 4 líneas).
2. Identifica las dimensiones más afectadas.
3. Explica brevemente qué implica tener niveles altos en esas dimensiones.
4. Proporciona exactamente 3 recomendaciones prácticas y aplicables.

Restricciones:
- No realizar diagnósticos médicos
- Lenguaje claro, técnico y estructurado
"""

    return prompt


# -------------------------------
# 🔹 ENDPOINT PRINCIPAL
# -------------------------------
@app.post("/evaluar-estres")
def evaluar_estres(respuestas: Dict[str, int] = Body(...)):

    # 1. Procesar encuesta
    promedios, niveles = analizar_dimensiones(respuestas)

    # 2. Prompt
    prompt = generar_prompt(promedios, niveles, respuestas)

    # 3. Modelo IA
    response = model.respond(prompt)

    try:
        texto = response.content
    except:
        texto = str(response)

    return {
        "promedios": promedios,
        "niveles": niveles,
        "analisis_ia": texto
    }


# -------------------------------
@app.get("/")
def home():
    return {"mensaje": "API profesional funcionando correctamente"}