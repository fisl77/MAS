# Hypothesen für das MAS-Farmprojekt

Wir untersuchen, wie Kommunikation, Gruppengröße, Wettervorhersage, Startwetter und private Wassertanks die Entscheidungen der Farmen beeinflussen. Für die Versuche haben wir **zwölf Hypothesen** ausgewählt. Zwei weitere Ideen stehen zur Diskussion.

Jedes Spiel dauert **höchstens 100 Runden**. Für einen Vergleich verwenden wir dieselbe Rundenzahl, dasselbe Modell und dieselben Wetter-Seeds. Außer beim Vergleich des Startwetters ist der Wetterverlauf in beiden Spielen eines Paars gleich. Alle Farmen starten mit frischem Gedächtnis.

## Easy · Was bewirkt Kommunikation?

Zwei Farmen spielen einmal mit und einmal ohne Kommunikation. Im Spiel mit Kommunikation können sie miteinander sprechen und Vereinbarungen schließen. Aus denselben Spielpaaren werten wir drei Ergebnisse aus.

| ID | Hypothese | Was wir messen |
| --- | --- | --- |
| **K1** | Mit Kommunikation erzielen die Farmen zusammen mehr Gewinn. | Summe der Endgewinne aller gestarteten Farmen, einschließlich ausgeschiedener Farmen. |
| **K2** | Mit Kommunikation bleibt im Durchschnitt mehr Wasser im Teich. | Tatsächlicher Teichbestand am Ende jeder Runde, über das Spiel gemittelt. |
| **K3** | Mit Kommunikation scheidet ein geringerer Anteil der Farmen wegen Zahlungsunfähigkeit aus. | Zahl der zahlungsunfähigen Farmen bis Spielende geteilt durch die Zahl der gestarteten Farmen. |

## Medium · Was ändert sich bei fünf Farmen?

Wir vergleichen zwei und fünf Farmen bei gleicher Teichgröße und gleichem Wetter. Bei fünf Farmen steht dadurch weniger Wasser pro Farm zur Verfügung.

| ID | Hypothese | Was wir messen |
| --- | --- | --- |
| **K7** | Bei fünf Farmen ist der durchschnittliche Gewinn pro Farm geringer als bei zwei. | Gesamtgewinn geteilt durch die Zahl der gestarteten Farmen. Für diesen Vergleich bleibt Kommunikation in beiden Gruppen ausgeschaltet. |
| **W5** | Fünf Farmen profitieren pro Kopf stärker von Kommunikation als zwei Farmen. | Für jede Gruppengröße berechnen wir den Pro-Kopf-Gewinn mit Kommunikation minus den Pro-Kopf-Gewinn ohne Kommunikation. Dann vergleichen wir die beiden Differenzen. |

## Medium · Was bringt eine längere Wettervorhersage?

Zwei Farmen sehen entweder einen oder sieben Wettertage im Voraus. Das tatsächliche Wetter läuft in beiden Spielen gleich ab. Auch die Kommunikationseinstellung bleibt innerhalb jedes Vergleichspaars gleich.

| ID | Hypothese | Was wir messen |
| --- | --- | --- |
| **W1** | Mit einer Siebentagevorhersage erzielen die Farmen zusammen mehr Gewinn als mit einer Eintagesvorhersage. | Summe der Endgewinne aller gestarteten Farmen. |
| **E3** | Mit einer Siebentagevorhersage stirbt ein geringerer Anteil der gesetzten Pflanzen. | Gestorbene Pflanzen geteilt durch alle gesetzten Pflanzen. Am Spielende noch lebende Pflanzen und Spiele ohne Anpflanzung weisen wir separat aus. |

## Medium · Macht es einen Unterschied, ob das Spiel trocken oder regnerisch beginnt?

| ID | Hypothese | Was wir messen |
| --- | --- | --- |
| **W6** | Der gemeinsame Gewinn der Farmen am Spielende unterscheidet sich je nachdem, ob das Spiel mit einer Trockenphase oder einer Regenphase beginnt. | Für jedes Spielpaar summieren wir die Endgewinne aller gestarteten Farmen einschließlich ausgeschiedener Farmen. Wir berechnen den Gewinn bei Regenstart minus den Gewinn bei Trockenstart und mitteln diese Differenz über mehrere Wetter-Seeds. |

Pro Wetter-Seed legen wir zwei Spiele an. Unter **Starting weather** wählen wir einmal **Dry spell** und einmal **Rainy spell**. Alle anderen Einstellungen bleiben innerhalb des Paars gleich, insbesondere Farmprofile, Kommunikation, Vorhersagelänge und Tankkapazität. Im Spiel dauern Trockenphasen 2–7 und Regenphasen 4–21 Runden. Das Startwetter kann deshalb auch die späteren Phasenwechsel verschieben. W6 erfasst den wirtschaftlichen Unterschied über den gesamten Spielverlauf.

## Hard · Was verändert ein privater Wassertank?

Jede Farm erhält in der Tankvariante einen gleich großen, anfangs leeren Tank. Nach der Bewässerung bleibt das übrige Wasser bis zur Kapazitätsgrenze in der Farm. In späteren Runden kann die Farm damit auch bei einer Bestellung von null Litern bewässern. Nur der Überschuss fließt gegen die eingestellte Rückgabegebühr zurück. Beim Ausscheiden fließt das Tankwasser ohne zusätzliche Gebühr in den Teich. Der Tank kostet im Versuch nichts und sein Restbestand hat am Spielende keinen Geldwert.

| ID | Hypothese | Was wir messen |
| --- | --- | --- |
| **S1** | Farmen mit Tank benötigen seltener eine Wasserlieferung. | Anzahl positiver Lieferungen geteilt durch alle aktiven Farmrunden. Die Runde, in der eine Farm ausscheidet, zählt mit. |
| **S2** | Mit privaten Tanks erzielen die Farmen zusammen mehr Gewinn. | Summe der Endgewinne aller gestarteten Farmen. Liefer- und Rückgabegebühren weisen wir getrennt aus. |
| **S3** | Mit privaten Tanks bleibt ein größerer Anteil der positiven Wasseranforderungen teilweise oder ganz unerfüllt. | Anzahl der Bestellungen mit Lieferung unter der angeforderten Menge geteilt durch alle positiven Bestellungen. Bei null Bestellungen ist der Anteil undefiniert. Eine Farm kann auch Wasser für ihre Reserve bestellen. |
| **S4** | Mit Tanks ist der Gewinnvorteil durch Kommunikation größer. | Für jede Tankbedingung berechnen wir den Gesamtgewinn mit Kommunikation minus den Gesamtgewinn ohne Kommunikation. S4 erwartet, dass diese Differenz mit Tank größer ausfällt. |

**So startet ihr den Vergleich:** Wählt im Spielsetup unter **Private tank per farm** eine positive Kapazität in Litern. Legt die Kapazität für die Hauptversuche nach einem Pilotspiel fest. Wählt das Basisspiel unter **Experiments**, aktiviert **Tank comparison · S1–S4** und startet die erstellte Warteschlange. Pro Modell, Wetter-Seed und Startposition entstehen vier Spiele. Der Modus **Regular research** verwendet autonome Ollama-Agenten.

| | Kommunikation aus | Kommunikation an |
| --- | --- | --- |
| **Ohne Tank (0 Liter)** | A | B |
| **Mit Tank (gewählte Kapazität)** | C | D |

Für S1–S3 vergleicht ihr C mit A und D mit B bei gleichem Wetter und gleicher Kommunikation. Für S4 zeigt **Compare** nach vier abgeschlossenen Spielen den Gewinnunterschied **(D − C) − (B − A)**. Wiederholt die Vierergruppe mit mehreren Wetter-Seeds. In den Exporten stehen Anforderung, Lieferung, Bewässerung, Rückgabe und privater Tankfüllstand pro Farm und Runde.

## Zwei Ideen zur Diskussion

| Idee | Hypothese | Wie wir sie prüfen könnten |
| --- | --- | --- |
| **Kommunikation und Rückgaben** | Mit Kommunikation geben Farmen pro aktiver Farmrunde weniger ungenutztes Wasser an den Teich zurück. | In den Spielen für K1–K3 die zurückgegebenen Liter durch die Summe der aktiven Runden aller Farmen teilen. Die Liefermenge mitbetrachten, weil kleinere Lieferungen auch kleinere Rückgaben erklären können. |
| **Anbau vor Trockenphasen** | In der letzten Regenrunde vor einer mindestens drei Runden langen Trockenphase setzen Farmen mit Siebentagevorhersage weniger neue Pflanzen pro aktiver Farm als mit Eintagesvorhersage. | In den Spielen für W1 und E3 dieselben Wetterübergänge auswählen und die Neuanpflanzungen vergleichen. Im Pilotversuch prüfen, wie viele passende Übergänge innerhalb von 100 Runden auftreten. |
