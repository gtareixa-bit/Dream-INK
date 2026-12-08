# Informe de trabajo — Dream Ink
Fuente: historial git del repo `Dream-INK` (11 commits, 2 fechas). Horas = **estimación** a validar; tarifa junior 35 €/h.

## 1. Desglose por fecha

| Fecha | Hito | Entregable | Relevancia |
|---|---|---|---|
| 09/10/2026 | Sitio completo v1 | `index.html` (719 líneas), logo foto raster | Alta (base) |
| 01/12/2026 | 3 prototipos de portada | v1-dioses (bustos mármol negro, mirada con cursor, invitación 7 pasos) · v2-atelier (tinta champán WebGL, capítulos editoriales) · v3-mezcla | Alta |
| 01/12/2026 | Web principal = prototipo 3 | Reescritura de `index.html` (+1.104/−682), v0 archivado | Muy alta |
| 01/12/2026 | Identidad visual | Logo DI redibujado en vector limpio, interacción de inclinación con cursor | Alta |
| 01/12/2026 | Dirección de arte v3 | Bustos marfil sobre taupe/champán, centrado, cobertura móvil | Media-alta |
| 01/12/2026 | SEO / redes | URL absoluta, canonical, tarjeta `og.jpg` 1200×630 | Media |
| 01/12/2026 | Rendimiento | Caché `img/` 7 días + SWR, preconnect Google Fonts, `vercel.json` | Media |

## 2. Desglose por área (para presupuesto)

| Área | Alcance | Horas est. |
|---|---|---|
| Concepto y dirección de arte | 3 propuestas de portada, paleta, narrativa | 16–24 |
| Diseño de marca | Logo DI vectorial, versión espejo | 6–10 |
| Desarrollo front (HTML/CSS/JS) | Sitio completo, interacciones, WebGL, responsive | 30–45 |
| Imagen / assets | Bustos mármol, fondos, optimización webp | 8–14 |
| Flujo de solicitud | Invitación en pasos, envío por WhatsApp | 4–8 |
| SEO y redes | Meta, canonical, og.jpg | 2–4 |
| Rendimiento y despliegue | Caché, preconnect, Vercel | 2–4 |
| Iteración y revisiones | Ajustes de v3 | 6–10 |
| **Total** | | **74–119 h** |

Presupuesto = horas × tarifa (€/h) + extras (licencias/fuentes, hosting, dominio).

## 3. Pendientes (próxima fase)
- Fotos de artistas y vídeo de intro (faltan permisos e imagen definitiva)
- `exp-alegria.webp` ausente en v1
- Formularios sin almacenamiento de datos (solo WhatsApp)

## 4. Limitación
El repo **no contiene historial de "Buda"** (solo aparece como texto en un base64). El trabajo previo al 09/10/2026 no figura aquí; añadir fechas/entregables de Buda para completar.

## 5. Honorarios (perfil junior, 35 €/h, sin IVA)

| Escenario | Horas | Base | IVA 21 % | Total |
|---|---|---|---|---|
| Mínimo | 74 | 2.590 € | 543,90 € | 3.133,90 € |
| **Recomendado (precio cerrado)** | 96 | **3.400 €** | 714 € | **4.114 €** |
| Máximo | 119 | 4.165 € | 874,65 € | 5.039,65 € |

- Si aplica retención IRPF 15 % sobre 3.400 €: −510 €.
- Extras aparte: revisiones adicionales 35 €/h, fotos/vídeo de artistas, dominio y hosting.
