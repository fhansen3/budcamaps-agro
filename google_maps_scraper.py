"""
Google Maps Scraper - Extrae información de negocios agropecuarios
Soporta múltiples métodos: Google Places API, Outscraper, y Playwright
"""

import os
import time
import json
import pandas as pd
from datetime import datetime
from typing import List, Dict, Optional
from dotenv import load_dotenv
from tqdm import tqdm
import config

# Cargar variables de entorno
load_dotenv()


class GoogleMapsScraper:
    """Clase principal para hacer scraping de Google Maps"""
    
    def __init__(self, method='google_places'):
        """
        Inicializar el scraper
        
        Args:
            method: 'google_places', 'outscraper', o 'playwright'
        """
        self.method = method
        self.results = []
        
        if method == 'google_places':
            self.api_key = os.getenv('GOOGLE_MAPS_API_KEY')
            if not self.api_key:
                raise ValueError("GOOGLE_MAPS_API_KEY no encontrada en .env")
            import googlemaps
            self.gmaps = googlemaps.Client(key=self.api_key)
        
        elif method == 'outscraper':
            self.api_key = os.getenv('OUTSCRAPER_API_KEY')
            if not self.api_key:
                raise ValueError("OUTSCRAPER_API_KEY no encontrada en .env")
            try:
                from outscraper import ApiClient
                self.outscraper = ApiClient(api_key=self.api_key)
            except ImportError:
                print("Instalando outscraper...")
                os.system("pip install outscraper")
                from outscraper import ApiClient
                self.outscraper = ApiClient(api_key=self.api_key)
        
        elif method == 'playwright':
            print("Usando Playwright - asegúrate de ejecutar: playwright install")
    
    def search_with_google_places(self, query: str, location: str) -> List[Dict]:
        """
        Buscar usando Google Places API
        
        Args:
            query: Término de búsqueda
            location: Ubicación (provincia)
        
        Returns:
            Lista de negocios encontrados
        """
        results = []
        
        try:
            # Buscar lugares
            places_result = self.gmaps.places(
                query=f"{query} in {location}",
                language='es'
            )
            
            for place in places_result.get('results', []):
                place_id = place.get('place_id')
                
                # Obtener detalles del lugar
                details = self.gmaps.place(
                    place_id=place_id,
                    fields=['name', 'formatted_address', 'formatted_phone_number', 
                           'international_phone_number', 'website', 'url', 
                           'business_status', 'rating', 'user_ratings_total',
                           'types', 'geometry']
                )
                
                place_details = details.get('result', {})
                
                business = {
                    'nombre': place_details.get('name', ''),
                    'direccion': place_details.get('formatted_address', ''),
                    'telefono': place_details.get('formatted_phone_number', ''),
                    'telefono_internacional': place_details.get('international_phone_number', ''),
                    'sitio_web': place_details.get('website', ''),
                    'url_google_maps': place_details.get('url', ''),
                    'estado': place_details.get('business_status', ''),
                    'rating': place_details.get('rating', ''),
                    'num_reviews': place_details.get('user_ratings_total', ''),
                    'tipos': ', '.join(place_details.get('types', [])),
                    'latitud': place_details.get('geometry', {}).get('location', {}).get('lat', ''),
                    'longitud': place_details.get('geometry', {}).get('location', {}).get('lng', ''),
                    'termino_busqueda': query,
                    'provincia': location,
                    'fecha_extraccion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                
                results.append(business)
                
                # Delay para evitar rate limiting
                time.sleep(0.5)
            
            # Buscar más páginas si hay
            while 'next_page_token' in places_result:
                time.sleep(2)  # Requerido por la API
                places_result = self.gmaps.places(
                    query=f"{query} in {location}",
                    page_token=places_result['next_page_token'],
                    language='es'
                )
                
                for place in places_result.get('results', []):
                    place_id = place.get('place_id')
                    details = self.gmaps.place(
                        place_id=place_id,
                        fields=['name', 'formatted_address', 'formatted_phone_number', 
                               'international_phone_number', 'website', 'url', 
                               'business_status', 'rating', 'user_ratings_total',
                               'types', 'geometry']
                    )
                    
                    place_details = details.get('result', {})
                    
                    business = {
                        'nombre': place_details.get('name', ''),
                        'direccion': place_details.get('formatted_address', ''),
                        'telefono': place_details.get('formatted_phone_number', ''),
                        'telefono_internacional': place_details.get('international_phone_number', ''),
                        'sitio_web': place_details.get('website', ''),
                        'url_google_maps': place_details.get('url', ''),
                        'estado': place_details.get('business_status', ''),
                        'rating': place_details.get('rating', ''),
                        'num_reviews': place_details.get('user_ratings_total', ''),
                        'tipos': ', '.join(place_details.get('types', [])),
                        'latitud': place_details.get('geometry', {}).get('location', {}).get('lat', ''),
                        'longitud': place_details.get('geometry', {}).get('location', {}).get('lng', ''),
                        'termino_busqueda': query,
                        'provincia': location,
                        'fecha_extraccion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    }
                    
                    results.append(business)
                    time.sleep(0.5)
                
                if len(results) >= config.MAX_RESULTS_PER_SEARCH:
                    break
        
        except Exception as e:
            print(f"Error en búsqueda '{query}' en {location}: {str(e)}")
        
        return results
    
    def search_with_outscraper(self, query: str, location: str) -> List[Dict]:
        """
        Buscar usando Outscraper API
        
        Args:
            query: Término de búsqueda
            location: Ubicación (provincia)
        
        Returns:
            Lista de negocios encontrados
        """
        results = []
        
        try:
            # Buscar en Google Maps
            search_results = self.outscraper.google_maps_search(
                [f"{query} in {location}"],
                limit=config.MAX_RESULTS_PER_SEARCH,
                language='es',
                region='AR'
            )
            
            for place in search_results[0]:
                business = {
                    'nombre': place.get('name', ''),
                    'direccion': place.get('full_address', ''),
                    'telefono': place.get('phone', ''),
                    'telefono_internacional': place.get('phone', ''),
                    'sitio_web': place.get('site', ''),
                    'url_google_maps': place.get('google_url', ''),
                    'estado': place.get('status', ''),
                    'rating': place.get('rating', ''),
                    'num_reviews': place.get('reviews', ''),
                    'tipos': place.get('type', ''),
                    'latitud': place.get('latitude', ''),
                    'longitud': place.get('longitude', ''),
                    'email': place.get('emails', ''),
                    'termino_busqueda': query,
                    'provincia': location,
                    'fecha_extraccion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                
                results.append(business)
        
        except Exception as e:
            print(f"Error en búsqueda '{query}' en {location}: {str(e)}")
        
        return results
    
    def search_all(self) -> pd.DataFrame:
        """
        Realizar todas las búsquedas configuradas
        
        Returns:
            DataFrame con todos los resultados
        """
        all_results = []
        total_searches = len(config.SEARCH_TERMS) * len(config.PROVINCIAS)
        
        print(f"\n🚀 Iniciando scraping de Google Maps")
        print(f"📊 Total de búsquedas: {total_searches}")
        print(f"🔍 Método: {self.method}\n")
        
        with tqdm(total=total_searches, desc="Progreso") as pbar:
            for provincia in config.PROVINCIAS:
                for search_term in config.SEARCH_TERMS:
                    pbar.set_description(f"Buscando: {search_term[:30]}... en {provincia.split(',')[0]}")
                    
                    if self.method == 'google_places':
                        results = self.search_with_google_places(search_term, provincia)
                    elif self.method == 'outscraper':
                        results = self.search_with_outscraper(search_term, provincia)
                    else:
                        results = []
                    
                    all_results.extend(results)
                    pbar.update(1)
                    
                    # Delay entre búsquedas
                    time.sleep(config.DELAY_BETWEEN_REQUESTS)
        
        # Convertir a DataFrame
        df = pd.DataFrame(all_results)
        
        # Eliminar duplicados basándose en nombre y dirección
        if not df.empty:
            df = df.drop_duplicates(subset=['nombre', 'direccion'], keep='first')
        
        print(f"\n✅ Scraping completado!")
        print(f"📈 Total de negocios encontrados: {len(df)}")
        
        return df
    
    def save_results(self, df: pd.DataFrame, filename: str = None):
        """
        Guardar resultados en múltiples formatos
        
        Args:
            df: DataFrame con los resultados
            filename: Nombre base del archivo (sin extensión)
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"negocios_agro_{timestamp}"
        
        # Crear carpeta de resultados
        os.makedirs('resultados', exist_ok=True)
        
        # Guardar en Excel
        excel_path = f"resultados/{filename}.xlsx"
        df.to_excel(excel_path, index=False, engine='openpyxl')
        print(f"💾 Excel guardado: {excel_path}")
        
        # Guardar en CSV
        csv_path = f"resultados/{filename}.csv"
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        print(f"💾 CSV guardado: {csv_path}")
        
        # Guardar en JSON
        json_path = f"resultados/{filename}.json"
        df.to_json(json_path, orient='records', force_ascii=False, indent=2)
        print(f"💾 JSON guardado: {json_path}")
        
        # Guardar estadísticas
        self.save_statistics(df, filename)
    
    def save_statistics(self, df: pd.DataFrame, filename: str):
        """
        Guardar estadísticas de los resultados
        
        Args:
            df: DataFrame con los resultados
            filename: Nombre base del archivo
        """
        stats = {
            'total_negocios': len(df),
            'con_telefono': df['telefono'].notna().sum(),
            'con_sitio_web': df['sitio_web'].notna().sum(),
            'con_email': df.get('email', pd.Series()).notna().sum() if 'email' in df.columns else 0,
            'por_provincia': df.groupby('provincia').size().to_dict(),
            'por_termino_busqueda': df.groupby('termino_busqueda').size().to_dict(),
            'fecha_generacion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        stats_path = f"resultados/{filename}_estadisticas.json"
        with open(stats_path, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
        
        print(f"📊 Estadísticas guardadas: {stats_path}")
        
        # Imprimir resumen
        print(f"\n📊 RESUMEN DE RESULTADOS:")
        print(f"   Total de negocios: {stats['total_negocios']}")
        print(f"   Con teléfono: {stats['con_telefono']}")
        print(f"   Con sitio web: {stats['con_sitio_web']}")
        if stats['con_email'] > 0:
            print(f"   Con email: {stats['con_email']}")
        print(f"\n   Por provincia:")
        for prov, count in stats['por_provincia'].items():
            print(f"      {prov}: {count}")


def main():
    """Función principal"""
    print("=" * 70)
    print("🌾 GOOGLE MAPS SCRAPER - NEGOCIOS AGROPECUARIOS")
    print("=" * 70)
    
    # Seleccionar método
    print("\n📋 Selecciona el método de scraping:")
    print("1. Google Places API (Recomendado - requiere API key)")
    print("2. Outscraper API (Alternativa - requiere API key)")
    print("3. Playwright (Manual - más lento)")
    
    choice = input("\nOpción (1/2/3): ").strip()
    
    if choice == '1':
        method = 'google_places'
    elif choice == '2':
        method = 'outscraper'
    elif choice == '3':
        method = 'playwright'
        print("\n⚠️  Playwright aún no implementado. Usa Google Places o Outscraper.")
        return
    else:
        print("❌ Opción inválida")
        return
    
    try:
        # Crear scraper
        scraper = GoogleMapsScraper(method=method)
        
        # Ejecutar búsquedas
        df = scraper.search_all()
        
        if not df.empty:
            # Guardar resultados
            scraper.save_results(df)
        else:
            print("⚠️  No se encontraron resultados")
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nAsegúrate de:")
        print("1. Haber creado el archivo .env con tu API key")
        print("2. Haber instalado las dependencias: pip install -r requirements.txt")


if __name__ == "__main__":
    main()


