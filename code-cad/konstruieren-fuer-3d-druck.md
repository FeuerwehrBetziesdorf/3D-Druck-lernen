# Konstruieren für den 3D-Druck

**In 30 Sekunden:** Ein Teil, das im Computer gut aussieht, druckt nicht automatisch gut. Ein paar Regeln machen Teile **stabiler, genauer und ohne Stützen** druckbar.

## 1. Schichten sind die Schwachstelle
Ein Druckteil ist wie ein **Stapel Blätter**: In der Fläche stabil, aber die Schichten können sich voneinander lösen.
→ **Teil so hinlegen, dass die Kraft entlang der Schichten wirkt, nicht quer dazu.**

*Beispiel:* Ein Haken, der stehend gedruckt wird, bricht am Bogen leicht ab. Liegend gedruckt hält er viel mehr.

## 2. Toleranzen (Spiel)
Gedruckte Teile sind nie ganz exakt. **Löcher werden meist etwas kleiner**, Außenmaße etwas größer.

| Passung | Spiel (gesamt) |
|---|---|
| fest gepresst | 0–0,1 mm |
| **steckbar, ohne Wackeln** | **0,2–0,3 mm** |
| locker, beweglich | 0,4–0,5 mm |

*Beispiel:* Für ein 24-mm-Rohr ein Loch mit 24,3 mm planen.

## 3. Überhänge vermeiden
- Waagerechte Unterseiten → durch **45°-Fasen** ersetzen
- Löcher in der Seitenwand → oben spitz („Tropfenform“) machen, dann druckt es ohne Stütze
→ [Stützstrukturen](../grundlagen/stuetzstrukturen.md)

## 4. Ecken abrunden
Scharfe Innenecken sind Sollbruchstellen. Eine kleine **Rundung oder Fase** (1–3 mm) macht Teile deutlich stabiler.

## 5. Wandstärken
- Minimum: ca. **2 Linienbreiten** (bei 0,4 mm Düse ≈ 0,8–1 mm)
- Für Zweckteile: **2–4 mm**
- Statt alles dicker zu machen: **Rippen** an der richtigen Stelle

## 6. Schrauben und Gewinde
- Gedruckte Gewinde sind schwach und nutzen sich ab.
- Besser: **Mutter einlegen** (sechseckige Tasche im Modell) oder **Einschmelzmuttern (Heat-Set-Inserts)** mit dem Lötkolben einsetzen.
- Für Holzschrauben: Loch ca. 0,5 mm größer als Schraube, Senkung für den Kopf.

## Merke
> Kraft entlang der Schichten, 0,3 mm Spiel, 45°-Fasen, Ecken runden, Muttern statt gedruckter Gewinde.

⬅️ [Zur Übersicht](../README.md)
