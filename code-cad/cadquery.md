# CadQuery – Code-CAD mit Python

**In 30 Sekunden:** CadQuery ist eine Python-Bibliothek. Sie arbeitet ähnlich wie ein „richtiges“ CAD-Programm: Du zeichnest eine Fläche, ziehst sie hoch, wählst Kanten aus und rundest sie ab. Besonders **Fasen und Rundungen** gehen viel leichter als in OpenSCAD.

## Installation (kurz)
- Python installieren, dann `pip install cadquery`
- Zum Anschauen: **CQ-Editor** oder die Erweiterung *OCP CAD Viewer* für VS Code
- Wenn das zu viel Technik ist: Bleib bei [OpenSCAD](openscad.md) – völlig in Ordnung.

## Beispiel: Platte mit Löchern und abgerundeten Ecken
```python
import cadquery as cq

laenge, breite, dicke = 60, 25, 4
loch_d = 4.5

teil = (
    cq.Workplane("XY")
    .box(laenge, breite, dicke)
    .edges("|Z").fillet(3)               # senkrechte Kanten abrunden
    .faces(">Z").workplane()             # auf die Oberseite
    .rarray(laenge - 16, 1, 2, 1)        # zwei Punkte im Abstand
    .hole(loch_d)                        # Durchgangslöcher
)

cq.exporters.export(teil, "platte.stl")
```

## Wann CadQuery statt OpenSCAD?
- viele Rundungen und Fasen
- Teile, die genauer an echte CAD-Programme übergeben werden sollen (**STEP-Datei**)
- wenn du sowieso Python hast

## Merke
> CadQuery = mächtiger, aber mehr Technik. Für den Anfang reicht OpenSCAD.

⬅️ [Code-CAD](was-ist-code-cad.md) · [Zur Übersicht](../README.md)
