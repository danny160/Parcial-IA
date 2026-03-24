import gradio as gr
import requests

API_URL = "http://localhost:8000/evaluar-estres"

opciones = [
    "1 - Nunca",
    "2 - Rara vez",
    "3 - A veces",
    "4 - Frecuentemente",
    "5 - Siempre"
]

def convertir(valor):
    return int(valor.split(" - ")[0])

def evaluar(*args):
    keys = ["sueno_1","sueno_2","ansiedad_1","ansiedad_2","fatiga_1","cognicion_1","emocional_1"]
    data = {k: convertir(v) for k, v in zip(keys, args)}
    try:
        response = requests.post(API_URL, json=data)
        res = response.json()
        promedios = "\n".join([f"{k}: {v}" for k, v in res["promedios"].items()])
        niveles   = "\n".join([f"{k}: {v}" for k, v in res["niveles"].items()])
        return promedios, niveles, res["analisis_ia"]
    except:
        return "Error API", "", ""


css = """
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&family=Lora:wght@400;600&display=swap');

/* ══════════════════════════════════════════
   VARIABLES
══════════════════════════════════════════ */
:root {
    --bg:        #080810;
    --card:      #0f0f1a;
    --input:     #16162a;
    --border:    #252540;
    --lav:  #c4b0f7;  --lav-a:  rgba(196,176,247,0.15);
    --mint: #8ee8c8;  --mint-a: rgba(142,232,200,0.15);
    --pch:  #ffb08a;  --pch-a:  rgba(255,176,138,0.15);
    --sky:  #8acff5;  --sky-a:  rgba(138,207,245,0.15);
    --lil:  #e4aef7;  --lil-a:  rgba(228,174,247,0.15);
    --yel:  #f5df8e;
    --tx:   #eae6ff;
    --txm:  #9e98c4;
    --txs:  #5a5578;
    --r:    14px;
}

/* ══════════════════════════════════════════
   RESET GLOBAL — cubrir TODO Gradio
══════════════════════════════════════════ */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body,
.gradio-container,
.gradio-container > .main,
.gradio-container > .main > .wrap,
.gradio-container > .main > .wrap > .contain,
.app, #root,
footer.svelte-1ax1toq,
.svelte-po604g {
    background: var(--bg) !important;
    font-family: 'Nunito', sans-serif !important;
    color: var(--tx) !important;
}

/* Fondo 100% sin márgenes */
.gradio-container {
    max-width: 100% !important;
    width: 100% !important;
    min-height: 100vh !important;
    padding: 0 !important;
}

/* Aura de fondo */
body::before {
    content: '';
    position: fixed; inset: 0; z-index: 0; pointer-events: none;
    background:
        radial-gradient(ellipse 60% 50% at 12% 20%, rgba(196,176,247,.08) 0%, transparent 60%),
        radial-gradient(ellipse 50% 60% at 85% 75%, rgba(142,232,200,.07) 0%, transparent 60%),
        radial-gradient(ellipse 40% 40% at 88% 12%, rgba(138,207,245,.06) 0%, transparent 60%);
    animation: aura 16s ease-in-out infinite alternate;
}
@keyframes aura {
    from { opacity:.7; transform:scale(1); }
    to   { opacity:1;  transform:scale(1.05); }
}

/* ══════════════════════════════════════════
   CONTENEDOR INTERIOR
══════════════════════════════════════════ */
.g-wrap {
    position: relative; z-index: 1;
    max-width: 1060px;
    margin: 0 auto;
    padding: 36px 28px 64px;
}

/* ══════════════════════════════════════════
   ANIMACIONES
══════════════════════════════════════════ */
@keyframes fadeUp {
    from { opacity:0; transform:translateY(24px); }
    to   { opacity:1; transform:translateY(0); }
}
@keyframes popIn {
    0%   { opacity:0; transform:scale(.88); }
    70%  { transform:scale(1.03); }
    100% { opacity:1; transform:scale(1); }
}
@keyframes float {
    0%,100% { transform:translateY(0) rotate(-1deg); }
    50%      { transform:translateY(-7px) rotate(1.5deg); }
}
@keyframes stripe {
    from { background-position: 0 0; }
    to   { background-position: 400px 0; }
}

/* ══════════════════════════════════════════
   HEADER
══════════════════════════════════════════ */
.g-header {
    text-align: center;
    padding: 54px 32px 46px;
    background: linear-gradient(160deg,#100d1e,#0b1018,#0c180e);
    border-bottom: 1px solid var(--border);
    position: relative; overflow: hidden;
    animation: fadeUp .9s ease both;
}
.g-header::before {                          /* raya multicolor arriba */
    content:'';
    position:absolute; top:0; left:0; right:0; height:3px;
    background: linear-gradient(90deg, var(--lav),var(--sky),var(--mint),var(--pch),var(--lil),var(--lav));
    background-size: 400% 100%;
    animation: stripe 5s linear infinite;
}
.g-badge {
    display:inline-block;
    background: rgba(196,176,247,.1);
    border: 1px solid rgba(196,176,247,.4);
    color: var(--lav);
    font-size:.72rem; font-weight:700; letter-spacing:.1em; text-transform:uppercase;
    padding:5px 16px; border-radius:100px; margin-bottom:18px;
    animation: popIn .6s .2s ease both;
}
.g-title {
    font-family:'Lora',serif;
    font-size: clamp(2rem, 4vw, 3.1rem);
    font-weight:600; line-height:1.2;
    color: var(--tx);
    margin-bottom:12px;
    animation: fadeUp .7s .3s ease both;
}
.g-title em { font-style:normal; color:var(--lav); }
.g-sub {
    color:var(--txm); font-size:.98rem; max-width:460px; margin:0 auto;
    animation: fadeUp .7s .45s ease both;
}
.g-deco {
    position:absolute;
    color:var(--lav); opacity:.35;
    animation: float 5s ease-in-out infinite;
    font-size:1.1rem; pointer-events:none;
}

/* ══════════════════════════════════════════
   BARRA ESCALA
══════════════════════════════════════════ */
.g-scale {
    display:flex; align-items:center; justify-content:center;
    flex-wrap:wrap; gap:8px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--r);
    padding: 12px 20px;
    margin-bottom: 24px;
    animation: fadeUp .6s .6s ease both;
}
.sc { font-size:.8rem; font-weight:700; padding:5px 13px; border-radius:100px; border:1px solid transparent; }
.sc1 { color:var(--mint); background:var(--mint-a); border-color:rgba(142,232,200,.25); }
.sc2 { color:var(--sky);  background:var(--sky-a);  border-color:rgba(138,207,245,.25); }
.sc3 { color:var(--yel);  background:rgba(245,223,142,.1); border-color:rgba(245,223,142,.25); }
.sc4 { color:var(--pch);  background:var(--pch-a);  border-color:rgba(255,176,138,.25); }
.sc5 { color:var(--lil);  background:var(--lil-a);  border-color:rgba(228,174,247,.25); }

/* ══════════════════════════════════════════
   GRID DE TARJETAS
══════════════════════════════════════════ */
.g-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 20px;
    margin-bottom: 22px;
}

/* ══════════════════════════════════════════
   TARJETA BASE
══════════════════════════════════════════ */
.g-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--r);
    padding: 26px 24px 22px 28px;
    position: relative; overflow: hidden;
    transition: transform .25s, box-shadow .25s, border-color .25s;
}
.g-card::before {           /* círculo decorativo */
    content:''; position:absolute; bottom:-50px; right:-50px;
    width:130px; height:130px; border-radius:50%; opacity:.05;
    transition: opacity .3s, transform .3s;
}
.g-card:hover { transform:translateY(-5px); box-shadow:0 10px 40px rgba(0,0,0,.5); }
.g-card:hover::before { opacity:.12; transform:scale(1.25); }

/* Borde izquierdo */
.g-card::after {
    content:''; position:absolute; left:0; top:16px; bottom:16px;
    width:3px; border-radius:4px;
    transition: width .2s;
}
.g-card:hover::after { width:4px; }

/* Por sección */
.c-sn  { animation:fadeUp .6s .50s ease both; border-color:rgba(138,207,245,.15); }
.c-sn::before { background:var(--sky); }
.c-sn::after  { background:var(--sky); }
.c-sn:hover   { border-color:rgba(138,207,245,.35); }

.c-an  { animation:fadeUp .6s .65s ease both; border-color:rgba(196,176,247,.15); }
.c-an::before { background:var(--lav); }
.c-an::after  { background:var(--lav); }
.c-an:hover   { border-color:rgba(196,176,247,.35); }

.c-fa  { animation:fadeUp .6s .80s ease both; border-color:rgba(255,176,138,.15); }
.c-fa::before { background:var(--pch); }
.c-fa::after  { background:var(--pch); }
.c-fa:hover   { border-color:rgba(255,176,138,.35); }

.c-co  { animation:fadeUp .6s .90s ease both; border-color:rgba(142,232,200,.15); }
.c-co::before { background:var(--mint); }
.c-co::after  { background:var(--mint); }
.c-co:hover   { border-color:rgba(142,232,200,.35); }

.c-em  { animation:fadeUp .6s 1.0s ease both; border-color:rgba(228,174,247,.15); }
.c-em::before { background:var(--lil); }
.c-em::after  { background:var(--lil); }
.c-em:hover   { border-color:rgba(228,174,247,.35); }

/* Cabecera de tarjeta */
.g-ch { display:flex; align-items:center; gap:12px; margin-bottom:22px; }
.g-ci { font-size:1.55rem; animation:float 5s ease-in-out infinite; }
.g-ct {
    font-family:'Lora',serif;
    font-size:1.05rem; font-weight:600;
    color:var(--tx); margin:0;
}

/* ══════════════════════════════════════════
   RADIO BUTTONS — ataque completo a Gradio
══════════════════════════════════════════ */

/* 1. Quitar fondo gris del fieldset/grupo */
fieldset,
.gr-group,
[data-testid="radio-group"],
.gradio-container .wrap,
.gradio-container span.svelte-1p9xokt,
.gradio-container .form {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    gap: 8px !important;
}

/* 2. Ocultar el bullet nativo */
input[type="radio"] { display:none !important; }

/* 3. Cada etiqueta = botón estilizado */
.gradio-container label:has(input[type="radio"]),
.gradio-container .gr-radio label,
.gradio-container [data-testid="radio-group"] label {
    display: inline-flex !important;
    align-items: center !important;
    background: var(--input) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 9px 16px !important;
    margin: 4px 4px 4px 0 !important;
    cursor: pointer !important;
    transition: background .18s, border-color .18s, color .18s !important;
    color: var(--txm) !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: .86rem !important;
    font-weight: 700 !important;
    user-select: none !important;
}

.gradio-container label:has(input[type="radio"]):hover {
    background: rgba(196,176,247,.12) !important;
    border-color: var(--lav) !important;
    color: var(--lav) !important;
}

.gradio-container label:has(input[type="radio"]:checked) {
    background: rgba(196,176,247,.18) !important;
    border-color: var(--lav) !important;
    color: var(--lav) !important;
    box-shadow: 0 0 0 1px rgba(196,176,247,.3) !important;
}

/* 4. Texto de la pregunta */
.gradio-container fieldset > div > label > span,
.gradio-container .gr-radio > label > span,
span.svelte-1p9xokt {
    color: var(--tx) !important;
    font-size: .9rem !important;
    font-weight: 700 !important;
    display: block !important;
    margin-bottom: 10px !important;
    padding: 0 !important;
}

/* 5. Contenedor de los radio items en fila */
.gradio-container .wrap.svelte-1p9xokt,
.gradio-container [role="radiogroup"] > div {
    display: flex !important;
    flex-wrap: wrap !important;
    gap: 6px !important;
    background: transparent !important;
    padding: 0 !important;
    border: none !important;
}

/* 6. Quitar separadores entre botones */
.gradio-container .wrap.svelte-1p9xokt > label::before,
.gradio-container .wrap.svelte-1p9xokt > label::after {
    display: none !important;
}

/* Separación entre preguntas dentro de una tarjeta */
.gradio-container .form > .gr-radio + .gr-radio,
.gradio-container .block + .block {
    margin-top: 18px !important;
}

/* ══════════════════════════════════════════
   BOTÓN
══════════════════════════════════════════ */
.g-btn {
    background: linear-gradient(135deg, var(--lav) 0%, var(--sky) 100%) !important;
    color: #080810 !important;
    border: none !important;
    border-radius: var(--r) !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important; font-size: 1.05rem !important;
    letter-spacing: .05em !important;
    padding: 16px !important; width: 100% !important;
    cursor: pointer !important;
    transition: transform .2s, box-shadow .2s, filter .2s !important;
    box-shadow: 0 4px 24px rgba(196,176,247,.3) !important;
    margin: 6px 0 28px !important;
    animation: popIn .6s 1.1s ease both;
}
.g-btn:hover {
    transform: translateY(-3px) scale(1.01) !important;
    box-shadow: 0 12px 36px rgba(196,176,247,.45) !important;
    filter: brightness(1.07) !important;
}
.g-btn:active { transform: scale(.98) !important; }

/* ══════════════════════════════════════════
   RESULTADOS
══════════════════════════════════════════ */
.g-results {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--r);
    padding: 30px 28px;
    position: relative; overflow: hidden;
    animation: fadeUp .6s 1.2s ease both;
}
.g-results::before {
    content:''; position:absolute; top:0; left:0; right:0; height:3px;
    background: linear-gradient(90deg, var(--mint), var(--sky), var(--lav));
}
.g-rtitle {
    font-family:'Lora',serif;
    font-size:1.3rem; font-weight:600;
    color:var(--tx); margin-bottom:22px;
}
.g-rgrid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px; margin-bottom: 16px;
}

/* Textboxes */
.gradio-container textarea,
.gradio-container .gr-textbox textarea {
    background: var(--input) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--tx) !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: .87rem !important; font-weight:500 !important;
    line-height: 1.7 !important;
    padding: 14px 16px !important;
    resize: none !important;
    transition: border-color .2s, box-shadow .2s !important;
}
.gradio-container textarea:focus {
    border-color: var(--lav) !important;
    outline: none !important;
    box-shadow: 0 0 0 3px rgba(196,176,247,.15) !important;
}
.gradio-container .gr-textbox label span,
.gradio-container .gr-textbox > label > span {
    color: var(--txs) !important;
    font-size:.76rem !important; font-weight:700 !important;
    text-transform:uppercase !important; letter-spacing:.08em !important;
}

/* ══════════════════════════════════════════
   FOOTER
══════════════════════════════════════════ */
.g-foot {
    text-align:center; color:var(--txs); font-size:.8rem;
    margin-top:28px; padding-top:20px;
    border-top:1px solid var(--border);
}

/* ══════════════════════════════════════════
   RESPONSIVE
══════════════════════════════════════════ */
@media (max-width:640px) {
    .g-grid  { grid-template-columns:1fr; }
    .g-rgrid { grid-template-columns:1fr; }
    .g-wrap  { padding:20px 14px 48px; }
}
"""

# ══════════════════════════════════════════════════════════════════
with gr.Blocks(css=css, theme=gr.themes.Base()) as app:

    # HEADER
    gr.HTML("""
    <div class="g-header">
      <span class="g-deco" style="top:24px;right:80px;">✦</span>
      <span class="g-deco" style="bottom:28px;left:100px;font-size:.7rem;color:#8ee8c8;animation-delay:-2.5s;">✦</span>
      <span class="g-deco" style="top:42px;left:160px;font-size:.55rem;color:#8acff5;animation-delay:-1s;">●</span>
      <div class="g-badge">🌿 Herramienta de Bienestar</div>
      <h1 class="g-title">Evaluación de <em>Estrés</em> Profesional</h1>
      <p class="g-sub">Responde con honestidad según tu experiencia en la <strong>última semana</strong></p>
    </div>
    """)

    gr.HTML('<div class="g-wrap">')

    # ESCALA
    gr.HTML("""
    <div class="g-scale">
      <span class="sc sc1">1 — Nunca</span>
      <span class="sc sc2">2 — Rara vez</span>
      <span class="sc sc3">3 — A veces</span>
      <span class="sc sc4">4 — Frecuentemente</span>
      <span class="sc sc5">5 — Siempre</span>
    </div>
    """)

    # GRID
    gr.HTML('<div class="g-grid">')

    # Sueño
    gr.HTML("""
    <div class="g-card c-sn">
      <div class="g-ch"><span class="g-ci">💤</span><h3 class="g-ct">Sueño</h3></div>
    """)
    sueno1 = gr.Radio(opciones, label="¿Has tenido dificultad para dormir?")
    sueno2 = gr.Radio(opciones, label="¿Te despiertas durante la noche?")
    gr.HTML("</div>")

    # Ansiedad
    gr.HTML("""
    <div class="g-card c-an">
      <div class="g-ch"><span class="g-ci">😰</span><h3 class="g-ct">Ansiedad</h3></div>
    """)
    ansiedad1 = gr.Radio(opciones, label="¿Sientes preocupación constante?")
    ansiedad2 = gr.Radio(opciones, label="¿Sientes tensión o nerviosismo?")
    gr.HTML("</div>")

    # Fatiga
    gr.HTML("""
    <div class="g-card c-fa">
      <div class="g-ch"><span class="g-ci">😩</span><h3 class="g-ct">Fatiga</h3></div>
    """)
    fatiga1 = gr.Radio(opciones, label="¿Te sientes cansado durante el día?")
    gr.HTML("</div>")

    # Cognición
    gr.HTML("""
    <div class="g-card c-co">
      <div class="g-ch"><span class="g-ci">🧩</span><h3 class="g-ct">Cognición</h3></div>
    """)
    cognicion1 = gr.Radio(opciones, label="¿Tienes dificultad para concentrarte?")
    gr.HTML("</div>")

    # Emocional
    gr.HTML("""
    <div class="g-card c-em">
      <div class="g-ch"><span class="g-ci">💬</span><h3 class="g-ct">Estado Emocional</h3></div>
    """)
    emocional1 = gr.Radio(opciones, label="¿Te sientes irritable o de mal humor?")
    gr.HTML("</div>")

    gr.HTML("</div>")  # cierre g-grid

    # BOTÓN
    btn = gr.Button("✨  Evaluar mi nivel de estrés", elem_classes=["g-btn"])

    # RESULTADOS
    gr.HTML('<div class="g-results"><p class="g-rtitle">📊 Resultados del Análisis</p><div class="g-rgrid">')
    salida_prom = gr.Textbox(label="Promedios por dimensión", lines=6)
    salida_niv  = gr.Textbox(label="Nivel de afectación", lines=6)
    gr.HTML("</div>")
    salida_ia = gr.Textbox(label="Análisis profesional IA", lines=10)
    gr.HTML("</div>")

    gr.HTML('<p class="g-foot">⚠️ Los resultados son orientativos y no reemplazan la consulta con un profesional de la salud mental.</p>')
    gr.HTML("</div>")  # cierre g-wrap

    btn.click(
        fn=evaluar,
        inputs=[sueno1, sueno2, ansiedad1, ansiedad2, fatiga1, cognicion1, emocional1],
        outputs=[salida_prom, salida_niv, salida_ia]
    )

if __name__ == "__main__":
    app.launch()
