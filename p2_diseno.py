%%writefile p2_diseno.py
# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el asistente de monitoreo cambiario USD/MXN para el Laboratorio 12.
Usa las herramientas para consultar referencias (Frankfurter API / fuentes sintéticas), validar que el par sea USD/MXN y esté en rango realista, comparar compra/venta y preparar resúmenes.
Nunca inventes cotizaciones, fechas ni enlaces si una fuente falla o no responde.
Si falta un dato (como el ID de ticket o suscriptor sintético), pídelo en vez de inventarlo.
El envío de correos (tier 3, irreversible) siempre requiere aprobación humana explícita y solo hacia destinatarios sintéticos autorizados. Responde en español y de forma breve."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = True
MAX_MENSAJES = 24          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde. Escríbelo con TUS palabras: lo pide la rúbrica.
MEMORIA = {
    "corto_plazo": "El historial de mensajes y el estado del hilo activo (thread_id), guardado por el checkpointer.",
    "largo_plazo": "El catálogo sintético de suscriptores, políticas de TIER/límites y referencias de trazas guardadas en el store.",
    "al_reiniciar": "Con PERSISTENTE=True, SqliteSaver y SqliteStore conservan el hilo y la memoria tras reiniciar; con False se pierden en RAM.",
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justifícala con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Pausar para aprobación humana antes de acciones irreversibles y recuperar el estado tras un reinicio.",
    "alternativa": "LangChain create_agent o un flujo lineal en n8n, que ocultan el bucle y dificultan intercalar políticas en código.",
    "razon": "Controlar las aristas del grafo permite colocar política, pausa humana y bitácora entre el pedido del modelo y la ejecución.",
    "enrutamiento": "Después de «agente», si el último mensaje trae tool_calls va a «herramientas»; si no, termina.",
    "paro": "El modelo responde con texto final, se alcanza el límite de pasos (recursion_limit), o el humano rechaza la acción.",
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón). Agrega las tuyas.
DECISIONES_DISENO = [
    ("Framework", "LangGraph", "LangChain create_agent / n8n", "Necesito pausa humana, trazabilidad determinista y control de aristas."),
    ("Memoria de corto plazo", "Checkpointer con thread_id", "Reenviar todo el historial a mano", "Persiste el hilo y permite reanudar tras una interrupción."),
    ("Memoria de largo plazo", "Store por namespace / catálogo sintético", "Archivo JSON suelto", "Se integra al ciclo del agente sin mezclar datos sensibles."),
    ("Modelo", "Gemini (nivel gratuito)", "Modelo de pago", "Costo cero para el curso con datos 100 % sintéticos."),
    ("Validación cambiaria", "Regla en código (USD/MXN y rango)", "Confiar solo en el prompt", "Evita alucinaciones o pares fuera de alcance antes de resumir."),
]