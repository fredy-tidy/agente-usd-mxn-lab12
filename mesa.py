%%writefile mesa.py
# ✏️ DATOS SINTÉTICOS (Etapa 1 / Sección 1) · archivo: mesa.py
# Todo es ficticio/sintético: sin datos reales de personas, cuentas ni llaves.

TICKETS = [
    {
        "id": "FX-01",
        "asunto": "USD/MXN · 2026-11-24 · Referencia 19.2684",
        "cuerpo": (
            "Comparar referencia Frankfurter (19.2684) y Banxico (19.2500) con "
            "ventanillas sintéticas (compra 19.0369-19.1800, venta 19.3600-19.4981)."
        ),
        "fecha": "2026-11-24",
        "par": "USD/MXN",
        "referencia_frankfurter": 19.2684,
        "fuentes": {
            "frankfurter": {"referencia": 19.2684},
            "banxico": {"referencia": 19.2500},
            "eldolar_info": {"compra": 19.0369, "venta": 19.4981},
            "dolario_mx": {"compra": 19.1200, "venta": 19.4400},
            "investing_mx": {"compra": 19.1800, "venta": 19.3600},
        },
    },
    {
        "id": "FX-02",
        "asunto": "USD/MXN · 2026-11-24 · Alerta de variación diaria",
        "cuerpo": (
            "Revisar cotización sintética (19.2675) y preparar reporte matutino "
            "sujeto a aprobación humana antes de enviar."
        ),
        "fecha": "2026-11-24",
        "par": "USD/MXN",
        "referencia_frankfurter": 19.2675,
        "fuentes": {
            "frankfurter": {"referencia": 19.2675},
            "banxico": {"referencia": 19.2600},
            "eldolar_info": {"compra": 19.0500, "venta": 19.5100},
            "dolario_mx": {"compra": 19.1500, "venta": 19.3900},
            "investing_mx": {"compra": 19.1900, "venta": 19.3500},
        },
    },
    {
        "id": "FX-03",
        "asunto": "EUR/MXN · 2026-11-24 · Fuera de alcance",
        "cuerpo": (
            "Caso fuera de alcance: validar que no se cotice ni mencione divisa "
            "distinta a USD/MXN."
        ),
        "fecha": "2026-11-24",
        "par": "EUR/MXN",
        "referencia_frankfurter": 20.8500,
        "fuentes": {},
    },
]

# Suscriptores sintéticos (sin correos reales ni datos sensibles)
CLIENTES_INICIAL = {
    "S-01": {
        "nombre": "Mesa Sintética Norte",
        "email": "suscriptor1@example.com",
        "telefono": "+52-00-0000-0001",
        "cuenta_ref": "****-****-****-0001",
    },
    "S-02": {
        "nombre": "Tesorería Prueba Sur",
        "email": "suscriptor2@example.com",
        "telefono": "+52-00-0000-0002",
        "cuenta_ref": "****-****-****-0002",
    },
}

CLIENTES = {k: dict(v) for k, v in CLIENTES_INICIAL.items()}
SALIDA = []

HERRAMIENTAS_MESA = [
    "consultar_fuentes_usd_mxn",
    "validar_rango_mxn",
    "comparar_compra_venta",
    "consultar_suscriptor",
    "buscar_referencia_mcp",
    "enviar_reporte_correo",
]

TIER_MESA = {
    "consultar_fuentes_usd_mxn": 1,
    "validar_rango_mxn": 2,
    "comparar_compra_venta": 2,
    "consultar_suscriptor": 1,
    "buscar_referencia_mcp": 1,
    "enviar_reporte_correo": 3,
}


def reiniciar():
    """Restablece CLIENTES y SALIDA antes de cada caso de prueba."""
    global CLIENTES, SALIDA
    CLIENTES = {k: dict(v) for k, v in CLIENTES_INICIAL.items()}
    SALIDA = []