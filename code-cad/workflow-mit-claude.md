# Arbeitsablauf: Modelle mit Claude bauen

**In 30 Sekunden:** Du **misst**, **beschreibst** und **prüfst**. Claude **schreibt den Code**. Dann druckst du und passt nach.

## Schritt für Schritt
1. **Messen:** Mit dem Messschieber das Gegenstück ausmessen (Rohrdurchmesser, Schraubenabstand, Wandstärke). Foto mit Zollstock daneben hilft.
2. **Beschreiben:** Sag Claude, was das Teil tun soll, nicht nur wie es aussieht.
3. **Code bekommen:** Claude schreibt OpenSCAD-Code mit den Maßen als Parameter oben.
4. **Ansehen:** Code in OpenSCAD einfügen, **F5** drücken. Passt die Form?
5. **Exportieren:** **F6**, dann *Datei → Exportieren → STL*.
6. **Slicen:** STL im Slicer öffnen, Material und Ausrichtung wählen, Vorschau prüfen.
7. **Drucken und testen**
8. **Nachbessern:** „Das Loch ist 0,3 mm zu klein“ → Claude ändert den Parameter.

## So beschreibst du ein Teil gut
**Schlecht:** „Mach mir einen Halter.“

**Gut:**
> „Ich brauche einen Halter für einen Besenstiel (Durchmesser 24 mm) an einer Holzwand im Stall. Er soll mit zwei Spax-Schrauben 4 mm angeschraubt werden. Der Besen soll von vorne einrasten. Druck in PETG, hängt drinnen. Bitte OpenSCAD mit Parametern.“

Enthalten sind: **Zweck, Maße, Befestigung, Material, Umgebung.**

## Checkliste für deine Beschreibung
- [ ] Wofür ist das Teil?
- [ ] Wichtige Maße (gemessen!)
- [ ] Wie wird es befestigt? (Schrauben, Kabelbinder, Kleben, Klemmen)
- [ ] Welche Kräfte? (hängt etwas Schweres dran? wird draufgetreten?)
- [ ] Drinnen oder draußen? Sonne? Nässe?
- [ ] Wie groß ist dein Druckbett?

## Tipp: erst ein Probestück
Bei Passungen (z. B. Klemme auf Rohr) erst nur einen **schmalen Ring** drucken. Kostet 5 Minuten statt 2 Stunden und zeigt, ob das Maß stimmt.

## Merke
> Messen → beschreiben → ansehen → drucken → nachbessern.

⬅️ [Code-CAD](was-ist-code-cad.md) · [Zur Übersicht](../README.md)
