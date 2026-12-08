# Portfolio · Lucas Alonso

Mi portfolio como desarrollador Full Stack. En vez de una página larga, es **un mundo con cuatro islas**: Trabajo, Proyectos, Estudio y Quién soy. Cada visitante entra a lo que le interesa.

**🌐 [lucas-alonso-portfolio.vercel.app](https://lucas-alonso-portfolio.vercel.app)** · [English version](https://lucas-alonso-portfolio.vercel.app/en/)

![Vista previa del portfolio](img/og-es.jpg)

## Cómo funciona

- **Portada:** una burbuja rebota por la pantalla como el viejo logo de DVD. En cada rebote cambia de isla y de color, y si la tocás entrás a esa isla. Si pega justo en una esquina, festeja.
- **Mapa de islas:** las cuatro partes del portfolio, junto con un resumen de qué estoy haciendo hoy y un recuadro para quien busca contratar.
- **Islas:** cada una es una pantalla corta. Proyectos usa pestañas para mostrar un caso por vez, con el problema, la solución, las decisiones técnicas, la arquitectura, la demo y el código.
- **Celular:** barra de navegación inferior, tipo app.

## Decisiones técnicas

- **Sin framework.** Es un sitio estático en HTML, CSS y JavaScript vanilla. Carga rápido, no necesita build en Vercel y no tiene dependencias que mantener.
- **Un solo contenido para los dos idiomas.** Los textos en español e inglés viven en `build/content.py`, y `build/build.py` genera `index.html` y `en/index.html` con la misma estructura. Cambiar un dato es editar un solo archivo.
- **Navegación por hash** (`#proyectos`, `#estudio`…), con soporte para el botón "atrás" del navegador y para los links viejos de la versión anterior.
- **Accesibilidad:** foco en el título al cambiar de isla, pestañas que se manejan con el teclado, un menú alternativo para lectores de pantalla y respeto por "reducir movimiento".
- **SEO:** sitemap, `hreflang` entre idiomas, datos estructurados (`schema.org/Person`) y vista previa para compartir en cada idioma.
- **Estadísticas por isla** con Vercel Web Analytics. Los links con `?ref=empresa` registran qué empresa abrió el portfolio y qué islas recorrió.

## Estructura

```
index.html, en/index.html   # generados: no editar a mano
404.html                    # página de error
img/                        # foto, capturas de proyectos e imágenes para compartir
cv-lucas-alonso*.pdf        # CV en español e inglés
build/
  content.py                # todos los textos, en español e inglés
  build.py                  # genera las dos versiones del sitio
  site.css, site.js         # estilos y comportamiento
  cv/                       # plantillas HTML de los CV
```

## Editar y publicar

```bash
python3 build/build.py   # regenera index.html y en/index.html
git push                 # Vercel publica solo cada push a main
```

La carpeta `build/` no se publica (`.vercelignore`).

---

Hecho por [Lucas Alonso](https://www.linkedin.com/in/lucas-ezequiel-alonso/) · Buenos Aires
