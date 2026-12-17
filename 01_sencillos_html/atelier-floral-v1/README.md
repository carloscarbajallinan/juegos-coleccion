# Atelier Floral • Prototipo Web de Armado de Ramos Botánicos

Prototipo interactivo minimalista para diseño y armado de ramos florales estilo alta floristería (inspirado en **Florería Bloom**).

## Características

- **Diseño Vectorial Nativo (SVG):** Ilustraciones botánicas de alta fidelidad (Girasoles Bloom, Rosas Rojas Pasión, Rosas Rosadas Dulces, Paniculata/Gipsófila, Eucalipto Perimetral y Bayas de Hipericum).
- **Flujo en 2 Fases:**
  1. *Fase 1 (Armado libre):* Mesa despejada con cúpula guía para componer las flores con zoom sin papel.
  2. *Fase 2 (Envoltorio final):* Colocación de ramos en papel kraft/seda/noir o floreros de cerámica.
- **Envoltorio Auto-Adaptativo y Proporcional:** El cono de papel (`wrap-back` y `wrap-front`) calcula automáticamente el bounding box de las flores colocadas, ajustando su ancho, altura y cuello en tiempo real al tamaño exacto de la creación.
- **Sistema Sandwich de 2 Capas:**
  - `wrap-back`: Al fondo, detrás de las flores.
  - `stems-layer`: En el medio, con tallos de doble longitud.
  - `wrap-front`: Adelante, cubriendo el 100% de los tallos con el lazo satinado.
- **Desplazamiento Vertical Espacioso:** Permite deslizar arriba y abajo suavemente para apreciar la cúpula completa y el envoltorio hasta la mesa.
- **Zoom Centrado Estable:** Escalado geométrico desde el centro exacto sin desfasajes de posición.
- **Generador de Inspiración Bloom:** Crea arreglos con girasoles, rosas, paniculata y eucalipto en proporciones armónicas.
- **Exportación en Alta Definición:** Captura la composición y genera un PNG descargable en 2x DPR.

## Ejecución Local

```bash
node server.js
```
Abre en tu navegador: `http://localhost:3000`
