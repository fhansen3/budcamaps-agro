"""
Quick Start - Ejemplo simple de uso del scraper
"""

import os
from dotenv import load_dotenv
from google_maps_scraper import GoogleMapsScraper
import config

# Cargar variables de entorno
load_dotenv()


def quick_test():
    """
    Hacer una búsqueda rápida de prueba
    Solo busca 2 términos en 1 provincia para probar
    """
    print("🧪 MODO DE PRUEBA - Búsqueda rápida")
    print("=" * 60)
    
    # Verificar API key
    api_key = os.getenv('GOOGLE_MAPS_API_KEY')
    if not api_key:
        print("❌ ERROR: No se encontró GOOGLE_MAPS_API_KEY en el archivo .env")
        print("\nPor favor:")
        print("1. Copia env_example.txt a .env")
        print("2. Edita .env y agrega tu API key")
        return
    
    # Configuración de prueba
    original_terms = config.SEARCH_TERMS.copy()
    original_provinces = config.PROVINCIAS.copy()
    
    # Solo probar con 2 búsquedas en 1 provincia
    config.SEARCH_TERMS = [
        "semillas + proveedor",
        "fertilizantes + tienda agro"
    ]
    config.PROVINCIAS = ["Santa Fe, Argentina"]
    
    print(f"\n📍 Provincia: {config.PROVINCIAS[0]}")
    print(f"🔍 Búsquedas de prueba:")
    for term in config.SEARCH_TERMS:
        print(f"   - {term}")
    print()
    
    try:
        # Crear scraper y ejecutar
        scraper = GoogleMapsScraper(method='google_places')
        df = scraper.search_all()
        
        if not df.empty:
            # Guardar con nombre especial
            scraper.save_results(df, filename="test_prueba")
            
            print("\n✅ Prueba exitosa!")
            print("   Revisa la carpeta 'resultados/' para ver los datos")
            print("\n💡 Para ejecutar la búsqueda completa:")
            print("   python google_maps_scraper.py")
        else:
            print("\n⚠️  No se encontraron resultados en la prueba")
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
    
    finally:
        # Restaurar configuración original
        config.SEARCH_TERMS = original_terms
        config.PROVINCIAS = original_provinces


if __name__ == "__main__":
    quick_test()


