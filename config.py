"""
Configuración de búsquedas para Google Maps
"""

# Provincias a buscar
PROVINCIAS = [
    "Santa Fe, Argentina",
    "Entre Ríos, Argentina",
    "Córdoba, Argentina",
    "Buenos Aires, Argentina"
]

# Términos de búsqueda
SEARCH_TERMS = [
    "semillas + proveedor",
    "semillas + distribuidor",
    "fertilizantes + tienda agro",
    "fertilizantes + proveedor mayorista",
    "maquinaria agrícola + vendedor",
    "maquinaria agrícola + repuestos",
    "agroquímicos + distribuidor habilitado",
    "agroinsumos + tienda online",
    "insumos agro + proveedor",
    "insumos rurales + venta",
    "casa agrícola + semillas",
    "tienda agro + fertilizantes",
    "implementos agrícolas + vendedor",
    "repuestos agrícolas + distribuidor",
    "boyeros + proveedor agro",
    "silos bolsa + distribuidor",
    "productos veterinarios + agro"
]

# Configuración de scraping
MAX_RESULTS_PER_SEARCH = 60  # Número máximo de resultados por búsqueda
DELAY_BETWEEN_REQUESTS = 2  # Segundos entre requests para evitar rate limiting

