%%writefile p1_alcance.py
# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts) · archivo: p1_alcance.py

PROYECTO = {
    "nombre": "Monitor de compraventa USD/MXN",
    "situacion": (
        "El seguimiento diario del tipo de cambio de compra y venta del dólar "
        "frente al peso mexicano requiere consultar fuentes cambiarias y enviar "
        "un resumen matutino."
    ),
    "brecha": (
        "La consulta manual y el flujo previo en n8n local carecen de "
        "trazabilidad unificada en código, memoria persistente por hilo y "
        "controles formales de política antes de acciones externas."
    ),
    "impacto": (
        "Riesgo de errores de lectura/comparación, retrasos si falla una "
        "fuente y exposición si se envían correos a destinatarios no válidos."
    ),
    "necesidad": (
        "Un agente con herramientas validadas, servidor MCP, memoria y "
        "aprobación humana antes de despachar notificaciones externas."
    ),
    "tareas": [
        (
            "Consulta cotizaciones sintéticas/API USD/MXN y valida rango en MXN",
            False,
            "",
        ),
        (
            "Genera el reporte comparativo (referencia vs. ventanilla) y marca anomalías",
            False,
            "",
        ),
        (
            "Envía el reporte por correo a destinatarios registrados",
            True,
            "El envío externo es irreversible y puede filtrar datos si el destinatario es incorrecto.",
        ),
    ],
    "no_hace": [
        "No ejecuta operaciones financieras ni órdenes reales de compra/venta.",
        "No envía correos a direcciones fuera de la lista de suscriptores sintéticos.",
        "No inventa cotizaciones ni fechas cuando una fuente no responde.",
    ],
    "requisitos_funcionales": [
        "Leer solicitudes/alertas cambiarias sintéticas y validar divisas.",
        "Detectar valores fuera de rango o entradas malformadas.",
        "Pausar para aprobación humana antes de enviar el correo.",
    ],
    "requisitos_no_funcionales": [
        "Responder en menos de 30 s usando el modelo gratuito de Gemini.",
        "Mantener memoria entre reinicios sin exponer llaves ni datos reales.",
        "Registrar trazas con etiquetas y metadatos en LangSmith.",
    ],
}

ENLACE_REPO = "https://github.com/fredy-tidy/agente-usd-mxn-lab12"