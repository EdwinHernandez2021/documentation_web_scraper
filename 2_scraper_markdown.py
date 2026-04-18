import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md
import os
import time
import random
import glob

def extraer_documentacion(url, carpeta_destino):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0'} 
    try:
        respuesta = requests.get(url, headers=headers, timeout=10)
        respuesta.raise_for_status()
    except Exception as e:
        print(f"  [X] Error de red: {e}")
        return False 

    soup = BeautifulSoup(respuesta.text, 'html.parser')
    contenido_principal = None
    
    # === EL BUSCADOR UNIVERSAL EN CASCADA ===
    # El script probará estas estructuras una por una hasta encontrar el contenido
    selectores = [
        ('article', {'class': 'devsite-article'}), # 1. Documentación de Google/Android
        ('div', {'itemprop': 'articleBody'}),      # 2. Documentación de Python (Sphinx)
        ('div', {'class': 'body', 'role': 'main'}),# 3. Variante común en Python
        ('main', {}),                              # 4. Estándar HTML5 moderno
        ('article', {}),                           # 5. Artículos genéricos
        ('div', {'id': 'content'}),                # 6. Fallback clásico
        ('div', {'class': 'content'})              # 7. Fallback clásico alternativo
    ]

    for etiqueta, atributos in selectores:
        if atributos:
            contenido_principal = soup.find(etiqueta, **atributos)
        else:
            contenido_principal = soup.find(etiqueta)
            
        if contenido_principal:
            break # Si encuentra el contenido, detiene la búsqueda

    # Si después de todo no encuentra nada, avisa en consola
    if not contenido_principal:
        print(f"  [!] No se pudo aislar el texto en: {url}")
        return False

    # Convertimos el bloque encontrado a Markdown
    texto_markdown = md(str(contenido_principal), heading_style="ATX")

    # Generación de nombre limpio
    url_limpia = url.split('?')[0].strip('/')
    nombre_archivo = url_limpia.split('/')[-1]
    
    # Si la URL termina en el dominio principal o un número de versión, ajustamos el nombre
    if not nombre_archivo or nombre_archivo in ['3.14', 'developer.android.com']:
        nombre_archivo = "indice_principal"
    elif nombre_archivo.endswith('.html'):
        nombre_archivo = nombre_archivo.replace('.html', '')
    
    ruta_archivo = os.path.join(carpeta_destino, f"{nombre_archivo}.md")

    try:
        with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
            archivo.write(texto_markdown)
        return True
    except Exception as e:
        print(f"  [X] Error al guardar archivo: {e}")
        return False

def procesar_proyecto():
    print("=== CONVERSOR DE MARKDOWN UNIVERSAL ===")
    proyecto = input("Ingresa el nombre del proyecto (ej. android_studio): ").strip()
    
    carpeta_enlaces = os.path.join("proyectos", proyecto, "enlaces")
    carpeta_markdown = os.path.join("proyectos", proyecto, "markdown")

    if not os.path.exists(carpeta_enlaces):
        print(f"\n[X] Error: No se encontró la carpeta de enlaces '{carpeta_enlaces}'.")
        print("Debes ejecutar el cazador_enlaces.py primero.")
        return

    if not os.path.exists(carpeta_markdown):
        os.makedirs(carpeta_markdown)

    # Buscar todos los archivos .txt dentro de la carpeta de enlaces
    archivos_txt = glob.glob(os.path.join(carpeta_enlaces, "*.txt"))
    
    if not archivos_txt:
        print("\n[!] No hay archivos .txt para procesar en la carpeta de enlaces.")
        return

    print(f"\nSe encontraron {len(archivos_txt)} listas de enlaces para el proyecto '{proyecto}'.")
    
    for txt in archivos_txt:
        nombre_lista = os.path.basename(txt)
        print(f"\n--- Procesando lista: {nombre_lista} ---")
        
        with open(txt, 'r', encoding='utf-8') as f:
            urls = [linea.strip() for linea in f if linea.strip()]
            
        exitosos = 0
        for i, url in enumerate(urls):
            print(f"[{i+1}/{len(urls)}] Descargando...", end="\r") # \r sobreescribe la misma línea para no ensuciar la consola
            
            if extraer_documentacion(url, carpeta_markdown):
                exitosos += 1
                
            time.sleep(random.uniform(1.5, 3.0))
            
        print(f"[{len(urls)}/{len(urls)}] Finalizado: {exitosos} archivos guardados.     ")

    print("\n" + "=" * 50)
    print(f"¡Proceso completo! Revisa la carpeta '{carpeta_markdown}'.")

# Ejecutar
if __name__ == "__main__":
    procesar_proyecto()