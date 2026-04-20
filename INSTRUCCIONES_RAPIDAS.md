# 🚀 Instrucciones Rápidas

## Opción 1: Instalación Automática (Recomendada)

1. **Ejecutar el instalador**
   ```
   setup.bat
   ```

2. **Editar el archivo .env**
   - Abre el archivo `.env` con un editor de texto
   - Reemplaza `tu_api_key_aqui` con tu API key de Google Maps
   - Guarda el archivo

3. **Ejecutar el scraper**
   ```
   python google_maps_scraper.py
   ```

---

## Opción 2: Instalación Manual

### Paso 1: Instalar dependencias

Abre PowerShell o CMD en esta carpeta y ejecuta:

```bash
pip install -r requirements.txt
```

### Paso 2: Obtener API Key de Google Maps

1. Ve a: https://console.cloud.google.com/
2. Crea un proyecto nuevo (o usa uno existente)
3. Habilita estas APIs:
   - **Places API**
   - **Geocoding API** 
   - **Maps JavaScript API**
4. Ve a "Credenciales" → "Crear credenciales" → "Clave de API"
5. Copia la API key

### Paso 3: Configurar la API Key

1. Renombra `env_example.txt` a `.env`
2. Abre `.env` con un editor de texto
3. Pega tu API key:
   ```
   GOOGLE_MAPS_API_KEY=tu_api_key_real_aqui
   ```
4. Guarda el archivo

### Paso 4: Ejecutar

#### Prueba rápida (2 búsquedas):
```bash
python quick_start.py
```

#### Búsqueda completa (68 búsquedas):
```bash
python google_maps_scraper.py
```

---

## 📊 Dónde están los resultados

Los archivos se guardan en la carpeta `resultados/`:

- **negocios_agro_XXXXXX.xlsx** - Archivo Excel para análisis
- **negocios_agro_XXXXXX.csv** - Archivo CSV
- **negocios_agro_XXXXXX.json** - Archivo JSON
- **negocios_agro_XXXXXX_estadisticas.json** - Resumen de estadísticas

---

## ⚠️ Solución de Problemas

### "ModuleNotFoundError: No module named 'googlemaps'"
**Solución:** Ejecuta `pip install -r requirements.txt`

### "GOOGLE_MAPS_API_KEY no encontrada en .env"
**Solución:** 
1. Verifica que el archivo se llame `.env` (no `env.txt` o `.env.txt`)
2. Verifica que tenga el formato correcto:
   ```
   GOOGLE_MAPS_API_KEY=tu_api_key_aqui
   ```

### "API key not valid" o "API key expired"
**Solución:**
1. Verifica que hayas habilitado las APIs necesarias en Google Cloud Console
2. Asegúrate de que tu proyecto tenga crédito disponible
3. Copia la API key correctamente (sin espacios)

### El scraper es muy lento
**Solución:**
- Edita `config.py` y reduce `DELAY_BETWEEN_REQUESTS`
- Usa Outscraper en lugar de Google Places API

---

## 💡 Consejos

1. **Empieza con una prueba**: Ejecuta `python quick_start.py` antes de la búsqueda completa

2. **Monitorea los costos**: Google Places API tiene un tier gratuito de $200/mes, pero verifica tu uso en Google Cloud Console

3. **Personaliza las búsquedas**: Edita `config.py` para modificar términos o provincias

4. **Revisa los duplicados**: El scraper elimina duplicados automáticamente

---

## 📞 Estructura de Datos

Cada negocio extraído contiene:

- ✅ Nombre
- ✅ Dirección completa  
- ✅ Teléfono (local e internacional)
- ✅ Sitio web
- ✅ URL de Google Maps
- ✅ Rating y reseñas
- ✅ Coordenadas GPS
- ✅ Categoría del negocio

---

**¿Listo? Ejecuta:**

```bash
python quick_start.py
```

🌾 ¡Buena suerte con tu búsqueda!

