# Der Slicer

**In 30 Sekunden:** Der Slicer ist ein Programm am Computer, das dein 3D-Modell (STL) in **hauchdünne Scheiben (Schichten)** schneidet und daraus eine Befehlsliste für den Drucker macht, den **G-Code**. Im Slicer stellst du ein, **wie** gedruckt wird: Material, Schichthöhe, Füllung, Stützen.

## Bekannte Slicer (alle kostenlos)
- **Bambu Studio** – für Bambu-Lab-Drucker
- **PrusaSlicer** – für Prusa, sehr ausgereift
- **OrcaSlicer** – Ableger von Bambu Studio, für viele Marken
- **Cura** – für viele Marken, z. B. Creality

Nimm am besten den Slicer, den der Hersteller deines Druckers empfiehlt – dort sind die Profile schon fertig.

## Die wichtigsten Einstellungen
| Einstellung | Bedeutung | Mehr |
|---|---|---|
| Schichthöhe | wie dick jede Schicht ist | [Layerhöhe](layerhoehe.md) |
| Wände / Perimeter | wie viele Außenlinien | [Infill & Wände](infill-waende.md) |
| Infill | Füllung innen | [Infill & Wände](infill-waende.md) |
| Stützen | Gerüst für Überhänge | [Stützstrukturen](stuetzstrukturen.md) |
| Filament-Profil | Temperaturen für das Material | [Filamente](../filamente/vergleich.md) |
| Ausrichtung | wie das Teil auf dem Bett liegt | [Konstruieren für 3D-Druck](../code-cad/konstruieren-fuer-3d-druck.md) |

## Tipp
Schau dir vor dem Druck die **Vorschau** an. Dort siehst du jede Schicht und erkennst Probleme (fehlende Stützen, Teile in der Luft), bevor du Filament verschwendest.

## Merke
> STL rein → Einstellungen wählen → Vorschau prüfen → G-Code an den Drucker.

⬅️ [Zur Übersicht](../README.md)
