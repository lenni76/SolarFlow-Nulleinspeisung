# SolarFlow-Nulleinspeisung 1.1.0

Vor dem Update Home Assistant sichern. Nach dem Update Home Assistant neu starten und die Integration unter Einstellungen → Geräte & Dienste → SolarFlow-Nulleinspeisung → Neu konfigurieren prüfen.

- Neue Altersgrenzen für HA-Meldungen (Netz 30 s, Gerät 120 s). Bei Überschreitung beginnt die konfigurierte Ausfallzeit. Grenzwerte an die tatsächlichen Meldeintervalle anpassen.
- Optionale AC-Betriebsart auswählen, damit die Regelung bei `1 (charge)` pausiert. Das Ausgangslimit bleibt dabei erhalten.
- Beim Ausschalten lässt sich einmalig 0 W anfordern. Diese Option ist standardmäßig aus.
- Die korrigierte Strategie begrenzt morgens die Abgabe bei niedrigem Ladestand und berücksichtigt die Abschaltschwelle in der Reserveberechnung. Die Kapazität ist konfigurierbar (Vorgabe 2700 Wh). Der Integralanteil wird bei Sättigung begrenzt.
- Vorhandene Entitätskennungen bleiben erhalten. Die historische Vergleichsrechnung bleibt unverändert.

Automatisierte Prüfung mit HA Core 2026.10.2 und simulierter Gerätekommunikation. Keine Garantie für unterbrechungsfreie Nulleinspeisung. Bei Problemen die Regelung deaktivieren, Ausgangslimit am Gerät kontrollieren und bei Bedarf v1.0.1 wieder installieren.
