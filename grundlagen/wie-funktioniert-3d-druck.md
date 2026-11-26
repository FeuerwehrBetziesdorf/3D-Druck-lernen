# Wie funktioniert ein 3D-Drucker?

**In 30 Sekunden:** Ein normaler Heim-3D-Drucker (Fachbegriff **FDM** oder **FFF**) ist im Grunde eine **computergesteuerte Heißklebepistole**. Ein Kunststoff-Draht (das **Filament**) wird geschmolzen und Schicht für Schicht auf eine Platte gelegt, bis das Teil fertig ist.

## Der Weg vom Gedanken zum Teil
1. **Modell erstellen** – am Computer, z. B. mit Code-CAD (OpenSCAD). → [Code-CAD](../code-cad/was-ist-code-cad.md)
2. **STL-Datei exportieren** – die 3D-Form als Datei
3. **Slicen** – der Slicer zerlegt das Modell in Schichten und erzeugt Anweisungen für den Drucker. → [Slicer](slicer.md)
4. **Drucken** – der Drucker baut das Teil Schicht für Schicht
5. **Nacharbeiten** – Stützen entfernen, ggf. schleifen, bohren, Gewindeeinsätze setzen

## Die wichtigsten Bauteile
| Teil | Was es macht |
|---|---|
| **Extruder** | schiebt das Filament vorwärts |
| **Hotend** | schmilzt das Filament (Heizblock + Düse) |
| **Düse** | kleines Loch, meist 0,4 mm, aus dem der Kunststoff kommt → [Düse](duese.md) |
| **Druckbett** | beheizte Platte, auf der das Teil wächst → [Druckbett](druckbett.md) |
| **Bauteillüfter** | kühlt den frischen Kunststoff |
| **Gehäuse** (optional) | hält Wärme drin – wichtig für ASA/ABS |

## Bauformen kurz
- **Bettschubser (Bed Slinger):** Bett fährt vor und zurück. Günstig, offen.
- **CoreXY:** Bett fährt nur nach unten, Kopf flitzt oben herum. Schneller, oft mit Gehäuse.

## Merke
> Filament rein → schmelzen → Schicht für Schicht ablegen. Alles andere sind Details.

⬅️ [Zur Übersicht](../README.md)
