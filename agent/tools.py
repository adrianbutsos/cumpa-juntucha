# agent/tools.py — Herramientas del agente Cumpa (JUNTUCHA.BO)
# Generado por AgentKit

"""
Herramientas específicas para JUNTUCHA.BO.
Cumpa puede responder FAQs, sugerir actividades a usuarios
y ayudar a Hostings a gestionar eventos.
"""

import os
import yaml
import logging
from datetime import datetime

logger = logging.getLogger("agentkit")


def cargar_info_negocio() -> dict:
    """Carga la información del negocio desde business.yaml."""
    try:
        with open("config/business.yaml", "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        logger.error("config/business.yaml no encontrado")
        return {}


def obtener_info_juntucha() -> dict:
    """Retorna la información general de JUNTUCHA.BO."""
    info = cargar_info_negocio()
    return {
        "nombre": info.get("negocio", {}).get("nombre", "JUNTUCHA.BO"),
        "descripcion": info.get("negocio", {}).get("descripcion", ""),
        "horario": info.get("negocio", {}).get("horario", "24/7"),
    }


def buscar_en_knowledge(consulta: str) -> str:
    """
    Busca información relevante en los archivos de /knowledge.
    Retorna el contenido más relevante encontrado.
    """
    resultados = []
    knowledge_dir = "knowledge"

    if not os.path.exists(knowledge_dir):
        return "No hay archivos de conocimiento disponibles."

    for archivo in os.listdir(knowledge_dir):
        ruta = os.path.join(knowledge_dir, archivo)
        if archivo.startswith(".") or not os.path.isfile(ruta):
            continue
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
                if consulta.lower() in contenido.lower():
                    resultados.append(f"[{archivo}]: {contenido[:500]}")
        except (UnicodeDecodeError, IOError):
            continue

    if resultados:
        return "\n---\n".join(resultados)
    return "No encontré información específica sobre eso en mis archivos."


def identificar_tipo_usuario(mensaje: str) -> str:
    """
    Intenta identificar si el mensaje viene de un Usuario o un Hosting.
    Retorna: "usuario", "hosting" o "desconocido"
    """
    palabras_hosting = ["negocio", "local", "restaurante", "cafetería", "cowork",
                        "espacio", "ofrezco", "tengo un", "mi local", "hosting"]
    palabras_usuario = ["quiero ir", "busco", "actividad", "evento", "conocer gente",
                        "salir", "participar", "unirme", "solo", "aislado"]

    mensaje_lower = mensaje.lower()

    for palabra in palabras_hosting:
        if palabra in mensaje_lower:
            return "hosting"

    for palabra in palabras_usuario:
        if palabra in mensaje_lower:
            return "usuario"

    return "desconocido"


def sugerir_actividades(intereses: str) -> list[str]:
    """
    Sugiere tipos de actividades según los intereses del usuario.
    En producción esto se conectaría con la base de datos de JUNTUCHA.
    """
    sugerencias_base = [
        "Cafés de conversación — para conocer gente nueva en un ambiente relajado",
        "Noches de juegos de mesa — diversión grupal en locales amigables",
        "Talleres creativos — pintura, manualidades, fotografía",
        "Club de lectura — para los que aman los libros y la buena conversación",
        "Networking casual — conecta con profesionales de tu área",
        "Clases de idiomas grupales — aprende y conoce gente al mismo tiempo",
        "Noches de música en vivo — disfruta de artistas locales",
        "Deportes grupales — fútbol, vóley, básquet con nuevos amigos",
    ]

    # En el futuro: filtrar por intereses y ubicación real del usuario
    return sugerencias_base[:4]


def obtener_beneficios_hosting() -> dict:
    """Retorna los beneficios de ser un Hosting en JUNTUCHA.BO."""
    return {
        "visibilidad": "Tu local aparece en la plataforma ante todos los usuarios de la zona",
        "nuevo_publico": "Los participantes conocen tu negocio y pueden volver como clientes habituales",
        "consumo": "Los eventos generan consumo directo en tu local durante el evento",
        "comunidad": "Formas parte de un movimiento que combate el aislamiento social en Bolivia",
        "sin_costo_fijo": "El modelo es flexible — ganas cuando hay eventos en tu espacio",
    }
