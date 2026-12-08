# Presupuesto de trabajos — Buda Tattoo → Dream Ink
Periodo: 12/10/2026 – 08/12/2026 · Tarifa junior 35 €/h · Importes sin IVA salvo indicación.
Fuentes: historial git (49 commits, 13 ramas, 12 PR), 5 chats de Claude del proyecto y el inventario de entregables de Buda. Las horas son estimaciones por tarea; las fechas de Buda son las del chat donde se trabajó.

## 1. Resumen

| Bloque | Periodo | Horas | Importe |
|---|---|---|---|
| 0. Buda Tattoo: auditoría, prototipo y panel | 12/10 – 01/12 | 52 | 1.820 € |
| A. Transición Buda → Dream Ink Studio (Friburgo) | 22/11 – 01/12 | 70 | 2.450 € |
| B. Web Dream Ink | 09/10 – 01/12 | 97 | 3.395 € |
| C. Ampliación de la web y perfiles | 01/12 – 08/12 | 63 | 2.205 € |
| **Total** | | **282** | **9.870 €** |

## 2. Detalle por tarea y fecha

### Bloque 0 — Buda Tattoo (budatattoo.ch)
| Fecha | Tarea | Entregable | Horas |
|---|---|---|---|
| Oct | Auditoría digital del sitio | Informe DOCX «Plan de acción» y presentación de 10 diapositivas | 12 |
| Oct | Comparativa y reunión con Jonathan | Comparativa antes/después, checklist de la reunión, email y resumen del proyecto | 5 |
| Oct–Dic | Prototipo y sitio web corregidos | Prototipo interactivo, sitio corregido (SEO, sitemap, robots, cabeceras, imágenes de perfiles, tabla de problemas) | 20 |
| 13/10 | Panel de administración | Alta de artistas nuevos con fotos y trabajos | 6 |
| Oct–Dic | Optimización de fotos | 27 fotos en WebP/JPG (WebP −41 %) | 3 |
| Oct | Versiones del proyecto integral | 3 presentaciones PPTX | 6 |
| | **Subtotal** | | **52** |

### Bloque A — Transición Buda → Dream Ink Studio (Friburgo)
| Fecha | Tarea | Entregable | Horas |
|---|---|---|---|
| 22/11 | Identidad | Monograma ID (oro, blanco, negro), avatares, tipografías, paleta | 10 |
| 22/11 | Web del estudio FR/PT | Sitio estático, SEO con «ex Buda Tattoo», JSON-LD, iconos | 15 |
| 22/11 | Redes sociales | Historias, panel 3×2, carrusel de 7, posts, teasers con cuenta atrás, FR/DE/ES/PT/EN (≈320 archivos) | 30 |
| 22/11 | Estrategia y plan de transición | Calendario D-14→D+30, SEO (301, Google Business, directorios), plantillas, riesgos | 10 |
| 01/12 | Plantillas con fotos del equipo | Retrato, grupo y trabajo en 5 idiomas, generador | 5 |
| | **Subtotal** | | **70** |

### Bloque B — Web Dream Ink
| Fecha | Tarea | Entregable | Horas |
|---|---|---|---|
| 09/10 | Sitio completo v1 | `index.html` (719 líneas), logo | 14 |
| 18/11 – 01/12 | Concepto y 3 prototipos de portada | v1-dioses, v2-atelier (WebGL), v3-mezcla | 24 |
| 01/12 | Portada v3 como web principal | Reescritura (+1.104/−682 líneas), logo DI vectorial, bustos marfil, móvil | 28 |
| 01/12 | Flujo de solicitud | Invitación en pasos, envío por WhatsApp | 6 |
| 01/12 | Assets | Bustos, fondos, webp | 11 |
| 01/12 | SEO, rendimiento y tipografía | canonical, og.jpg, caché, fuentes alojadas, textos revisados | 6 |
| 01/12 | Iteración y revisiones | Ajustes de v3 | 8 |
| | **Subtotal** | | **97** |

### Bloque C — Ampliación (01/12 – 08/12)
| Fecha | Tarea | Entregable | Horas |
|---|---|---|---|
| 01/12 | Capítulo «La obra» | Galería con 5 piezas | 5 |
| 02/12 | Páginas de proceso, maestros y legal | 3 páginas, sitemap/robots, investigación de datos fiscales | 12 |
| 02/12 | Página de maestros | Fotos reales de 5 artistas, bustos generados | 8 |
| 02–06/12 | Portada editorial y reserva | Estética piedra oscura, móvil, WhatsApp por maestro | 10 |
| 04–06/12 | Auditoría y seguridad | Arquitectura, contraste, jerarquía h1/h2, cabeceras CSP | 8 |
| 08/12 | Perfiles de artista | Davinia, Lucas, Vicente, Oscar, Yana y CSS compartido | 15 |
| 08/12 | Mejoras globales | HTML válido, imágenes, SEO, 404, sitemap/robots, caché | 5 |
| | **Subtotal** | | **63** |

## 3. Honorarios

| Concepto | Importe |
|---|---|
| Base (282 h × 35 €) | 9.870 € |
| **Precio cerrado propuesto** | **9.900 €** |
| IVA 21 % | 2.079 € |
| **Total con IVA** | **11.979 €** |

- Retención IRPF 15 % sobre 9.900 €, si aplica: −1.485 €.
- Extras aparte: revisiones adicionales 35 €/h, fotos y vídeo de artistas, dominio, hosting y licencias.

## 4. Estado y pendientes
- **En `main`:** portada v3, SEO, rendimiento, tipografía y cabeceras de seguridad.
- **Listo, sin fusionar:** PR #12 (perfiles y mejoras globales), PR #1 (kit de Friburgo), páginas de proceso, maestros y legal.
- **Pendiente del cliente:** razón social, IDE y domicilio para `legal.html`; confirmar si Davinia y Lucas figuran como socios; fotos del equipo para las plantillas; perfil de Nacho Romeu; Instagram de Oscar y Yana; credenciales del panel de budatattoo.ch.
- **Fuera de este presupuesto:** perfiles de Irene, Jonathan, Chris y Melcom.

## 5. Cómo se calculó
Las horas salen del tamaño de cada commit, de los entregables y de los resúmenes de los chats. Las fechas de Buda del bloque 0 son aproximadas, porque ese trabajo no deja commits. Si tienes tu registro real de horas, se sustituye tarea a tarea.
