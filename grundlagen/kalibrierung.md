# Kalibrierung

**In 30 Sekunden:** Kalibrieren heißt, den Drucker so einzustellen, dass er **genau** druckt. Moderne Drucker (z. B. Bambu Lab, Prusa) erledigen das Meiste **automatisch** per Knopfdruck. Trotzdem hilft es zu wissen, was dahintersteckt.

## Die wichtigsten Kalibrierungen
| Was | Bedeutung | Automatisch bei modernen Druckern? |
|---|---|---|
| **Bett-Leveling** | Bett vermessen, damit überall gleicher Abstand zur Düse ist | meist ja |
| **Z-Offset** | Abstand Düse ↔ Bett bei der ersten Schicht | meist ja |
| **Vibrationsausgleich (Input Shaping)** | verhindert Wellen an Kanten bei hoher Geschwindigkeit | meist ja |
| **Flussrate (Flow)** | wie viel Kunststoff rauskommt | teils |
| **Pressure Advance / Linear Advance** | Druck in der Düse bei Tempowechsel ausgleichen – saubere Ecken | teils |
| **Temperatur** | beste Temperatur für ein bestimmtes Filament | nein → Temperaturturm |
| **Einzug (Retraction)** | gegen Fäden zwischen Teilen | nein → Testdruck |

## Wann kalibrieren?
- Beim **ersten Einrichten**
- Bei **neuem Filament** (anderes Material oder anderer Hersteller): Flow und ggf. Temperatur
- Nach **Düsenwechsel** oder Umbau
- Wenn die erste Schicht plötzlich schlecht aussieht

## Testdrucke, die helfen
- **Temperaturturm:** druckt Stufen bei verschiedenen Temperaturen – die schönste Stufe gewinnt
- **Kalibrierwürfel (20 mm):** nachmessen mit Messschieber, ob die Maße stimmen
- **Retraction-Test:** zwei Türmchen nebeneinander – zieht es Fäden?

## Werkzeug-Tipp
Ein **digitaler Messschieber** (ca. 20–30 €) ist für Code-CAD Pflicht: Du misst damit Teile auf dem Hof aus und prüfst deine Drucke.

## Merke
> Automatische Kalibrierung laufen lassen, bei neuem Filament Flow prüfen, Messschieber kaufen.

⬅️ [Zur Übersicht](../README.md)
