from data_quest.engine.models import World, Challenge

def create_stub_world(number: int, world_id: str, title: str, week: str, lore: str) -> World:
    return World(
        world_id=world_id,
        number=number,
        title=title,
        week_mapped=week,
        lore=lore,
        challenges=[
            Challenge(
                challenge_id=f"{world_id}_LOCKED",
                title=f"Sector Clasificado: {title}",
                objective="Completa los mundos anteriores para desbloquear este sector de la estación.",
                business_analogy="El aprendizaje analítico requiere fundamentos sólidos antes de la automatización avanzada.",
                gotcha_alert="No intentes correr antes de saber caminar con la sintaxis básica.",
                starter_code="# Este sector se desbloqueará al dominar el Mundo anterior.\n",
                hints=["Avanza completando las misiones activas."],
                xp_reward=0,
                validation_function=lambda c, e, s: (False, "Mundo en desarrollo.")
            )
        ]
    )

STUB_WORLDS = [
    create_stub_world(
        3, "M3", "La Forja de Datos",
        "Semana 03: Estructuras Nativas y Modularización (Funciones)",
        "El Laboratorio de Alquimia Digital donde se gestionan catálogos y transacciones con diccionarios y funciones puras."
    ),
    create_stub_world(
        4, "M4", "Los Autómatas del Tránsito",
        "Semana 04: POO y Excepciones (Caso Tarjeta Metropolitano)",
        "El Hangar de Robótica donde modelarás la Tarjeta de Tránsito con clases y excepciones defensivas."
    ),
    create_stub_world(
        5, "M5", "El Gran Archivo",
        "Semana 05: Manipulación Tabular con Pandas (DataFrames y Series)",
        "La Biblioteca Central de Tablas masivas de retail para filtrar con .loc/.iloc sin advertencias de copia."
    ),
    create_stub_world(
        6, "M6", "El Valle Purificador",
        "Semana 06: EDA y Limpieza Profunda de Datos Sucios",
        "La Cámara de Descontaminación para sanear comas decimales, eliminar duplicados y neutralizar outliers."
    ),
    create_stub_world(
        7, "M7", "La Unión de Reinos",
        "Semana 07: Integración Relacional (pd.merge/pd.concat) y Visualización",
        "El Nexo Dimensional donde convergen los maestros de ventas y se descubren registros huérfanos con _merge."
    ),
    create_stub_world(
        8, "M8", "La Línea de Ensamblaje",
        "Semana 08: Automatización Analítica y Pipelines Reproducibles",
        "La Fábrica de Producción donde empaquetarás transformaciones de scikit-learn con FunctionTransformer."
    ),
    create_stub_world(
        9, "M9", "La Antena Dimensional",
        "Semana 09: Conexión con el Mundo Exterior (APIs REST y BCRP)",
        "El Transmisor de Hiperfrecuencia para interrogar endpoints HTTP del BCRP y tolerar fallas de red con timeout."
    ),
    create_stub_world(
        10, "M10", "El Rastreador Cibernético",
        "Semana 10: Web Scraping Ético (BeautifulSoup) y Persistencia Parquet",
        "La Fortaleza de la Red Silenciosa donde extraerás datos del DOM y los comprimirás en formato Parquet ultrarrápido."
    )
]
