# Informe de trabajo — Buda Tattoo → Dream Ink
Fuente: historial git del repo `Dream-INK` (49 commits, 09/10–08/12/2026, 13 ramas, 12 PR). Horas = **estimación** a validar; tarifa junior 35 €/h.

## 1. Cronología por fecha y relevancia

| Fecha | Hito | Entregable | Relevancia |
|---|---|---|---|
| 09/10 | Sitio completo v1 | `index.html` (719 líneas), logo raster | Alta (base) |
| 22/11 | **Transición Buda Tattoo → Dream Ink Studio (Friburgo)** | Logo monograma ID (oro/blanco/negro, avatares), tipografías, paleta | **Muy alta** |
| 22/11 | Web del estudio FR/PT | Sitio estático listo para subir, SEO con «ex Buda Tattoo», JSON-LD | Muy alta |
| 22/11 | Lanzamiento en redes | Historias, panel de perfil 3×2, carrusel de 7, posts, teasers con cuenta atrás (lanzamiento 25/11) | Muy alta |
| 22/11 | Material en 5 idiomas | FR, DE, ES, PT, EN: historias, posts, panel, web y captions (≈320 archivos) | Alta |
| 22/11 | Plan de transición y estrategia | Calendario D-14→D+30, SEO (301, Google Business, directorios), plantillas de mensaje, riesgos | Alta |
| 01/12 | Plantillas con fotos del equipo | Retrato, grupo y trabajo en 5 idiomas | Media |
| 01/12 | 3 prototipos de portada → web principal | v1-dioses, v2-atelier (WebGL), v3-mezcla como `index` | Muy alta |
| 01/12 | Identidad y arte v3 | Logo DI vectorial, bustos marfil/taupe, móvil | Alta |
| 01/12 | SEO, rendimiento y tipografía | canonical, og.jpg, caché, fuentes alojadas, textos revisados | Media |
| 01/12 | Capítulo «La obra» | Galería con 5 piezas de 3 maestros | Media |
| 02/12 | Páginas de proceso, maestros y legal | 3 páginas nuevas + sitemap/robots | Alta |
| 02/12 | Página de maestros | Fotos reales de 5 artistas, bustos generados (Canva/Figma AI) | Alta |
| 02–04/12 | Portada editorial y flujo de reserva | Estética piedra oscura, ajustes móvil, WhatsApp al maestro elegido | Alta |
| 04–06/12 | Auditoría | Arquitectura, contraste, jerarquía h1/h2, cabeceras de seguridad (CSP, nosniff, DENY, Referrer, Permissions) | Media-alta |
| 08/12 | Perfiles de artista | Davinia, Lucas, Vicente, Oscar, Yana + CSS compartido, tarjeta B/N | Alta |
| 08/12 | Mejoras globales | HTML válido, imágenes, SEO, navegación entre perfiles, sitemap y robots de budatattoo.ch | Media |

## 2. Desglose por área (horas estimadas)

### A. Transición Buda → Dream Ink Studio Fribourg (22/11 y 01/12)
| Área | Alcance | Horas |
|---|---|---|
| Identidad | Monograma ID, variantes, avatares, tipografías, paleta | 8–12 |
| Web del estudio | FR/PT, SEO, JSON-LD, iconos | 12–18 |
| Redes sociales | Historias, panel 3×2, carrusel, posts, teasers, 5 idiomas | 24–36 |
| Estrategia y plan | Calendario, SEO de transición, plantillas, riesgos | 8–12 |
| Plantillas de equipo | Retrato, grupo, trabajo en 5 idiomas | 4–6 |
| **Subtotal A** | | **56–84** |

### B. Web Dream Ink (09/10 – 01/12)
| Área | Alcance | Horas |
|---|---|---|
| Concepto y dirección de arte | 3 propuestas de portada, paleta, narrativa | 16–24 |
| Marca | Logo DI vectorial, versión espejo | 6–10 |
| Desarrollo front | Sitio completo, interacciones, WebGL, responsive | 30–45 |
| Imagen y assets | Bustos, fondos, optimización webp | 8–14 |
| Flujo de solicitud | Invitación en pasos, envío por WhatsApp | 4–8 |
| SEO, rendimiento y despliegue | Meta, canonical, og.jpg, caché, Vercel | 4–8 |
| Iteración y revisiones | Ajustes de v3 | 6–10 |
| **Subtotal B** | | **74–119** |

### C. Ampliación de la web (01/12 – 08/12)
| Área | Alcance | Horas |
|---|---|---|
| Capítulo «La obra» | Galería de 5 piezas | 4–6 |
| Páginas proceso, maestros y legal | 3 páginas + SEO técnico | 10–14 |
| Página de maestros | Fotos de 5 artistas, bustos generados | 6–10 |
| Portada editorial y reserva | Estética, móvil, WhatsApp por maestro | 8–12 |
| Auditoría y seguridad | Arquitectura, accesibilidad, cabeceras | 6–10 |
| Perfiles de artista | 5 perfiles + CSS compartido | 12–18 |
| Mejoras globales | HTML válido, imágenes, sitemap/robots | 4–6 |
| **Subtotal C** | | **50–76** |

**Total A + B + C: 180–279 h**

## 3. Honorarios (perfil junior, 35 €/h, sin IVA)

| Escenario | Horas | Base | IVA 21 % | Total |
|---|---|---|---|---|
| Mínimo | 180 | 6.300 € | 1.323 € | 7.623 € |
| **Recomendado (precio cerrado)** | ≈230 | **8.000 €** | 1.680 € | **9.680 €** |
| Máximo | 279 | 9.765 € | 2.050,65 € | 11.815,65 € |

- Retención IRPF 15 % sobre 8.000 €, si aplica: −1.200 €.
- Extras aparte: revisiones adicionales 35 €/h, fotos y vídeo de artistas, dominio, hosting y licencias.

## 4. Estado y pendientes
- En `main`: portada v3, SEO, rendimiento, tipografía y cabeceras de seguridad.
- En ramas/PR sin fusionar: páginas de proceso, maestros y legal, perfiles de artista, mejoras globales, «La obra» y el material de Friburgo.
- Pendiente: fotos reales de artistas y vídeo de intro (faltan permisos), formularios sin almacenamiento de datos, contenido de sedación pendiente de validación legal en Suiza.
