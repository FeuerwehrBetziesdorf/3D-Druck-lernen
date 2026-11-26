# Typische Druckfehler und was hilft

Jeder Fehler mit: **So sieht’s aus → Ursache → Lösung.**

---

## Teil haftet nicht / löst sich (Spaghetti)
**So sieht’s aus:** Erste Schicht hält nicht, Teil verrutscht, am Ende ein Knäuel aus Plastikfäden.
**Ursache:** schmutziges Bett, Düse zu hoch, Bett zu kalt.
**Lösung:** Platte mit Spüli waschen, Z-Offset prüfen, Betttemperatur prüfen, Brim nutzen. → [Druckbett](../grundlagen/druckbett.md)

---

## Warping (Ecken heben sich)
**So sieht’s aus:** Ecken biegen sich vom Bett hoch, besonders bei großen, flachen Teilen.
**Ursache:** Kunststoff schrumpft beim Abkühlen. Typisch bei ASA/ABS, auch bei PETG.
**Lösung:** Gehäuse/Drucker geschlossen halten, kein Luftzug, Brim, höhere Betttemperatur, scharfe Ecken im Modell abrunden.

---

## Stringing
**So sieht’s aus:** Feine Fäden wie Spinnweben zwischen Teilen.
**Ursache:** Filament tropft beim Leerfahren aus der Düse. Feuchtes Filament verstärkt das.
**Lösung:** Filament trocknen, Temperatur 5–10 °C senken, Einzug (Retraction) erhöhen. Kleine Fäden mit Heißluftföhn kurz anblasen.

---

## Elefantenfuß
**So sieht’s aus:** Die untersten Schichten stehen seitlich etwas über.
**Ursache:** Erste Schicht zu stark angedrückt, Bett zu heiß.
**Lösung:** Z-Offset minimal erhöhen, Betttemperatur etwas senken, im Slicer „Elefantenfuß-Kompensation“ nutzen oder im Modell eine kleine Fase an der Unterkante.

---

## Unterextrusion (Lücken, dünne Linien)
**So sieht’s aus:** Löchrige Wände, schwammige Oberfläche, Linien berühren sich nicht.
**Ursache:** teilweise verstopfte Düse, zu schnell, zu kalt, Spule hakt, Filament feucht.
**Lösung:** Spule frei laufen lassen, Temperatur erhöhen, langsamer drucken, Düse reinigen (Cold Pull) oder tauschen. → [Düse](../grundlagen/duese.md)

---

## Schichten trennen sich (Delamination)
**So sieht’s aus:** Teil bricht sauber zwischen zwei Schichten, Risse an hohen Teilen.
**Ursache:** zu kalt, zu viel Lüfter (besonders ASA/ABS), Luftzug.
**Lösung:** Düsentemperatur erhöhen, Lüfter reduzieren, Gehäuse schließen.

---

## Überhänge hängen durch
**So sieht’s aus:** Unterseiten von Überhängen sind wellig oder hängen herunter.
**Ursache:** zu flacher Überhang, zu wenig Kühlung.
**Lösung:** Stützen aktivieren, Teil drehen, Modell mit 45°-Fasen ändern, Lüfter erhöhen (bei PLA/PETG). → [Stützstrukturen](../grundlagen/stuetzstrukturen.md)

---

## Maße stimmen nicht
**So sieht’s aus:** Loch zu klein, Teil passt nicht.
**Ursache:** normale Druckungenauigkeit, Schrumpf, Elefantenfuß.
**Lösung:** Spiel im Modell einplanen (0,2–0,3 mm), Probestück drucken, Flow kalibrieren. → [Konstruieren für 3D-Druck](../code-cad/konstruieren-fuer-3d-druck.md)

---

## Allgemeiner Tipp
> Wenn etwas schiefgeht: **Foto machen und Claude zeigen.** Mit Bild lässt sich die Ursache meist schnell finden.

⬅️ [Zur Übersicht](../README.md)
