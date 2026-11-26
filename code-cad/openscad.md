# OpenSCAD – erste Schritte

**In 30 Sekunden:** OpenSCAD ist ein kostenloses Programm (openscad.org). Links schreibst du Code, rechts siehst du das 3D-Modell. Mit **F5** gibt es eine schnelle Vorschau, mit **F6** wird das Modell fertig berechnet, danach exportierst du es als **STL**.

## Die Grundbausteine
```openscad
cube([40, 20, 5]);          // Quader: Länge, Breite, Höhe in mm
cylinder(h = 10, d = 6);    // Zylinder: Höhe 10, Durchmesser 6
sphere(d = 20);             // Kugel
```

## Verschieben und Drehen
```openscad
translate([10, 0, 0]) cube(5);   // 10 mm nach rechts verschieben
rotate([0, 90, 0]) cylinder(h=20, d=5);  // um 90° kippen
```

## Formen kombinieren
```openscad
union()        { ... }   // zusammenfügen
difference()   { ... }   // erstes Teil minus alle anderen (= Löcher bohren)
intersection() { ... }   // nur die Schnittmenge
```

## Beispiel: Platte mit zwei Schraubenlöchern
```openscad
// --- Parameter (hier änderst du die Maße) ---
laenge  = 60;
breite  = 25;
dicke   = 4;
loch_d  = 4.5;   // für M4-Schrauben etwas größer als 4
abstand = 8;     // Lochmitte vom Rand

$fn = 64;        // wie rund Kreise werden

difference() {
    cube([laenge, breite, dicke]);
    // Loch links
    translate([abstand, breite/2, -1]) cylinder(h = dicke + 2, d = loch_d);
    // Loch rechts
    translate([laenge - abstand, breite/2, -1]) cylinder(h = dicke + 2, d = loch_d);
}
```

**Trick:** Die Löcher sind etwas länger (`dicke + 2`) und starten bei `-1`. So schneiden sie sauber ganz durch und es bleibt keine hauchdünne Haut stehen.

## Nützliche Tipps
- `$fn = 64;` → runde Kreise. Ohne das werden Kreise eckig.
- `//` leitet einen Kommentar ein – praktisch für Notizen.
- Im **Customizer** (Menü *Fenster → Customizer*) erscheinen die Parameter als Schieberegler.
- Bibliothek **BOSL2** bringt Rundungen, Fasen, Gewinde und vieles mehr.

## Merke
> cube, cylinder, translate, difference – damit baust du schon 80 % aller Hofteile.

⬅️ [Code-CAD](was-ist-code-cad.md) · [Zur Übersicht](../README.md)
