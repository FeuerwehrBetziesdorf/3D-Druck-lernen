# Infill und Wände

**In 30 Sekunden:** Druckteile sind innen **nicht massiv**. Außen gibt es feste **Wände** (Perimeter) und oben/unten feste **Deckschichten**. Innen ist ein Gitter, das **Infill**. Die Prozentzahl gibt an, wie dicht dieses Gitter ist.

## Wichtigste Erkenntnis
> **Die Festigkeit kommt vor allem aus den Wänden, nicht aus dem Infill.**
> Lieber 4 Wände und 20 % Infill als 2 Wände und 60 % Infill.

## Richtwerte
| Teil | Wände | Infill |
|---|---|---|
| Deko, Prototyp | 2 | 10–15 % |
| **normales Zweckteil** | **3** | **15–25 %** |
| belastetes Teil (Halter, Haken) | 4–6 | 30–50 % |
| maximal stabil | 6+ | 50–100 % |

Mehr als ~50 % Infill bringt meist wenig zusätzliche Festigkeit, kostet aber viel Zeit und Material.

## Infill-Muster
- **Gyroid:** wellenförmig, in alle Richtungen gleich stabil – guter Standard
- **Grid / Rectilinear:** einfach, schnell
- **Cubic / Adaptive Cubic:** stabil, spart Material
- **Lightning:** nur als Stütze für die Deckschicht, für Deko-Teile

## Merke
> 3 Wände, 20 % Gyroid = guter Start. Mehr Halt? Erst Wände erhöhen.

⬅️ [Zur Übersicht](../README.md)
