# 🌾 Google Maps Scraper - Negocios Agropecuarios

Sistema automatizado para extraer información de negocios agropecuarios de Google Maps en las provincias de Santa Fe, Entre Ríos, Córdoba y Buenos Aires.

## 📋 Características

- ✅ Búsqueda automatizada en Google Maps
- ✅ Extracción de: nombre, dirección, teléfono, email, sitio web, rating
- ✅ Soporte para múltiples provincias argentinas
- ✅ 17 términos de búsqueda relacionados con agroinsumos
- ✅ Exportación a Excel, CSV y JSON
- ✅ Estadísticas detalladas
- ✅ Eliminación de duplicados

## 🚀 Instalación

### 1. Instalar Python

Asegúrate de tener Python 3.8 o superior instalado.

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar API Key

Necesitas obtener una API key de Google Cloud Platform:

1. Ve a [Google Cloud Console](https://console.cloud.google.com/)
2. Crea un nuevo proyecto o selecciona uno existente
3. Habilita las siguientes APIs:
   - Places API
   - Geocoding API
   - Maps JavaScript API
4. Ve a "Credenciales" y crea una API Key
5. Copia el archivo `.env.example` a `.env`:
   ```bash
   copy .env.example .env
   ```
6. Edita `.env` y pega tu API key:
   ```
   GOOGLE_MAPS_API_KEY=tu_api_key_aqui
   ```

### Alternativa: Outscraper

Si prefieres usar Outscraper (más resultados, servicio pago):

1. Regístrate en [Outscraper](https://outscraper.com/)
2. Obtén tu API key
3. Agrégala al archivo `.env`:
   ```
   OUTSCRAPER_API_KEY=tu_api_key_aqui
   ```
4. Instala el paquete adicional:
   ```bash
   pip install outscraper
   ```

## 💻 Uso

### Ejecutar el scraper

```bash
python google_maps_scraper.py
```

El programa te preguntará qué método usar:
- **Opción 1**: Google Places API (recomendado, hasta 60 resultados por búsqueda)
- **Opción 2**: Outscraper API (más resultados, servicio pago)

### Resultados

Los resultados se guardarán en la carpeta `resultados/` con:

- **Excel** (.xlsx): Para análisis en Excel
- **CSV** (.csv): Para importar a otras herramientas
- **JSON** (.json): Para procesamiento programático
- **Estadísticas** (_estadisticas.json): Resumen de los datos

## 🔍 Términos de Búsqueda

El scraper busca negocios con estos términos:

1. semillas + proveedor
2. semillas + distribuidor
3. fertilizantes + tienda agro
4. fertilizantes + proveedor mayorista
5. maquinaria agrícola + vendedor
6. maquinaria agrícola + repuestos
7. agroquímicos + distribuidor habilitado
8. agroinsumos + tienda online
9. insumos agro + proveedor
10. insumos rurales + venta
11. casa agrícola + semillas
12. tienda agro + fertilizantes
13. implementos agrícolas + vendedor
14. repuestos agrícolas + distribuidor
15. boyeros + proveedor agro
16. silos bolsa + distribuidor
17. productos veterinarios + agro

## 🗺️ Provincias

- Santa Fe, Argentina
- Entre Ríos, Argentina
- Córdoba, Argentina
- Buenos Aires, Argentina

## ⚙️ Configuración

Puedes modificar los parámetros en `config.py`:

```python
# Número máximo de resultados por búsqueda
MAX_RESULTS_PER_SEARCH = 60

# Delay entre requests (en segundos)
DELAY_BETWEEN_REQUESTS = 2
```

## 📊 Datos Extraídos

Para cada negocio se extrae:

- **Nombre** del comercio
- **Dirección** completa
- **Teléfono** (formato local e internacional)
- **Sitio web**
- **URL de Google Maps**
- **Email** (si está disponible)
- **Rating** y número de reseñas
- **Coordenadas** (latitud, longitud)
- **Estado** del negocio (operativo, cerrado, etc.)
- **Categorías** del negocio

## 💰 Costos

### Google Places API

- **Gratis**: $200 USD de crédito mensual
- Suficiente para ~28,000 requests de Place Details
- Este proyecto hace ~68 búsquedas iniciales + requests de detalles

**Estimación para este proyecto**: Probablemente dentro del tier gratuito.

### Outscraper

- Servicio pago por créditos
- Más resultados por búsqueda
- Más datos (incluyendo emails)

## ⚠️ Limitaciones

- Google Places API tiene un límite de 60 resultados por búsqueda
- Rate limiting: respeta los delays configurados
- Algunos negocios pueden no tener toda la información disponible

## 🛠️ Personalización

### Agregar más búsquedas

Edita `config.py` y agrega términos a `SEARCH_TERMS`:

```python
SEARCH_TERMS = [
    "tu nuevo término de búsqueda",
    # ... más términos
]
```

### Agregar más provincias

Edita `config.py` y agrega provincias a `PROVINCIAS`:

```python
PROVINCIAS = [
    "Nueva Provincia, Argentina",
    # ... más provincias
]
```

## 📝 Notas

- Los resultados se guardan con timestamp para evitar sobrescribir datos previos
- Los duplicados se eliminan automáticamente basándose en nombre y dirección
- El progreso se muestra en tiempo real con una barra de progreso

## 🤝 Soporte

Si tienes problemas:

1. Verifica que tu API key esté configurada correctamente
2. Asegúrate de haber habilitado todas las APIs necesarias en Google Cloud
3. Revisa que tengas crédito disponible en tu cuenta de Google Cloud
4. Verifica que todas las dependencias estén instaladas

## 📄 Licencia

Este proyecto es para uso personal y educativo.

---

**⚡ Happy Scraping! 🌾**


