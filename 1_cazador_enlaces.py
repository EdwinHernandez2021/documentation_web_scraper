import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
import os

def generar_nombre_archivo(url):
    url_limpia = url.split('?')[0].strip('/')
    segmentos = url_limpia.split('/')
    if len(segmentos) < 4:
        return "enlaces_inicio.txt"
    
    # Si el último segmento es un archivo .html, usamos el nombre de la carpeta anterior
    if '.html' in segmentos[-1] and len(segmentos) >= 2:
        return f"enlaces_{segmentos[-2]}.txt"
        
    return f"enlaces_{segmentos[-1]}.txt"

def cazar_proyecto():
    print("=== CAZADOR DE ENLACES UNIVERSAL ===")
    proyecto = input("Ingresa el nombre del proyecto (ej. python_docs): ").strip()
    
    ruta_base = os.path.join("proyectos", proyecto)
    archivo_semillas = os.path.join(ruta_base, "semillas.txt")
    carpeta_destino = os.path.join(ruta_base, "enlaces")

    if not os.path.exists(archivo_semillas):
        print(f"\n[X] Error: No se encontró el archivo {archivo_semillas}")
        return

    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)

    with open(archivo_semillas, 'r', encoding='utf-8') as f:
        urls_semilla = [linea.strip() for linea in f if linea.strip()]

    print(f"\nProcesando {len(urls_semilla)} semillas para el proyecto '{proyecto}'...")
    print("-" * 50)

    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0'}

    for url_principal in urls_semilla:
        print(f"Explorando: {url_principal}")
        enlaces_encontrados = set()
        
        dominio_permitido = urlparse(url_principal).netloc
        path_principal = urlparse(url_principal).path
        
        # === LA SOLUCIÓN AL FILTRO ESTRICTO ===
        if not path_principal or path_principal == "/":
            path_principal = "/" 
        else:
            ultimo_segmento = path_principal.split('/')[-1]
            # Si el segmento es un archivo (tiene un punto, ej. contents.html), 
            # nuestro filtro debe ser su carpeta contenedora (ej. /3.14/)
            if '.' in ultimo_segmento:
                path_principal = path_principal.rsplit('/', 1)[0] + '/'
            
        try:
            respuesta = requests.get(url_principal, headers=headers, timeout=10)
            respuesta.raise_for_status()
        except Exception as e:
            print(f"  [X] Error: {e}")
            continue

        soup = BeautifulSoup(respuesta.text, 'html.parser')
        
        for etiqueta_a in soup.find_all('a', href=True):
            enlace_completo = urljoin(url_principal, etiqueta_a['href'])
            url_analizada = urlparse(enlace_completo)
            
            if url_analizada.netloc == dominio_permitido:
                enlace_limpio = enlace_completo.split('#')[0].split('?')[0]
                path_enlace = urlparse(enlace_limpio).path
                
                # Filtro quirúrgico ahora basado en la carpeta correcta
                if path_principal != "/" and not path_enlace.startswith(path_principal):
                    continue 
                
                enlaces_encontrados.add(enlace_limpio)

        if enlaces_encontrados:
            nombre_txt = generar_nombre_archivo(url_principal)
            ruta_final = os.path.join(carpeta_destino, nombre_txt)
            
            with open(ruta_final, "w", encoding="utf-8") as f:
                for enlace in sorted(enlaces_encontrados):
                    f.write(enlace + "\n")
            print(f"  [OK] Guardados {len(enlaces_encontrados)} enlaces en '{nombre_txt}'.")
        else:
            print("  [!] No hay enlaces válidos aquí.")
        
        time.sleep(2)

    print("-" * 50)
    print("¡Cacería finalizada con éxito!")

if __name__ == "__main__":
    cazar_proyecto()