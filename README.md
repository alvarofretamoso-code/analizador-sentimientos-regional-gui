# Analizador de Sentimiento Argentino 🇦🇷

**Proyecto personal** de un analizador de sentimiento para comentarios en redes sociales (Instagram, Twitter, etc.), enfocado en español argentino (lunfardo y regionalismos).

Detecta categorías locales: Positivo, Negativo, Neutro, Hater, Ofensivo y Constructivo. Usa **ponderación personalizada** , sobre todo en las categorias deofensivo y para el desarrollo de un score más realista.

Hecho **100% con Python estándar** – sin librerías externas (solo biblioteca built-in).

Ideal para análisis de reputación de marca, marketing digital o redes sociales en Argentina.

## ✨ Características
- Interfaz gráfica simple con Tkinter
- Selección de archivo CSV
- Limpieza básica de texto (minúsculas, acentos, stop words)
- Clasificación por diccionarios personalizados (lunfardo, emojis, slang argentino)
- Reporte ponderado con emojis

## 🚀 Cómo ejecutarlo
Requisitos: **Python 3.6 o superior** (sin pip install nada)

1. Cloná el repo:
```bash
git clone https://github.com/alvarofretamoso-code/analizador-sentimientos-regional-gui
cd analizador-sentimientos-regional-gui