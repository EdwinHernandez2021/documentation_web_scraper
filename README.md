# 🕷️ Universal Docs to Markdown Scraper (Optimizado para RAG y LLMs Locales)

Este proyecto automatiza la extracción estructurada de documentación web (como Android Developers, Python Docs, etc.) y su conversión a archivos Markdown (`.md`) limpios. 

Está diseñado con una arquitectura modular de dos fases, pensada específicamente para **preparar datasets de alta calidad** que alimenten bases de conocimiento (Vector DBs), sistemas RAG (Retrieval-Augmented Generation) y agentes de IA agéntica en editores de código (como Cline o Continue.dev) utilizando modelos locales (vía LM Studio u Ollama).

## ✨ Características Principales

- **Arquitectura Modular en Dos Fases:** Separa la recolección de enlaces de la descarga de contenido para evitar bloqueos y pérdidas de datos.
- **Filtro Quirúrgico de Enlaces:** Detecta automáticamente el dominio y la ruta para aislar categorías específicas (ej. extraer solo `/design` y descartar `/studio`).
- **Extractor HTML en Cascada:** Compatible con múltiples arquitecturas de documentación web (Google DevSite, Sphinx para Python, HTML5 semántico estándar, etc.).
- **Aislamiento por Proyectos:** Genera un entorno de trabajo independiente para cada tecnología escrapeada, manteniendo el contexto limpio para la IA.
- **Anti-Baneo Integrado:** Pausas aleatorias y rotación básica de encabezados para simular comportamiento humano.

## 📁 Estructura del Proyecto

El sistema utiliza un diseño escalable donde todo el contenido generado se aísla dentro de la carpeta `proyectos/`:

```text
UNIVERSAL_SCRAPER/
├── cazador_enlaces.py       # Fase 1: Rastreador y filtro de URLs
├── scraper_markdown.py      # Fase 2: Descargador y conversor a Markdown
├── README.md
└── proyectos/               # (Generado automáticamente)
    ├── android_studio/      
    │   ├── semillas.txt     <-- Tú colocas los índices aquí
    │   ├── enlaces/         <-- El cazador guarda los .txt aquí
    │   └── markdown/        <-- El scraper guarda los .md finales aquí
    └── python_docs/
        └── semillas.txt
