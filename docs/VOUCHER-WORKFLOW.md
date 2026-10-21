# Gutscheine: schlichte Vorlage und Ablauf

Stand: 21. Oktober 2026
Dokumentationsstatus: bestätigt durch Betreiberfreigabe, Archivprüfung und geprüften Versand
Geltungsbereich: persönliche TALENTEXPERTE-Gutscheine für Campguthaben; keine Sponsorberechtigungen

## Verbindlicher Einstieg

**Direkt verwenden:** [Neutrale, ausfüllbare Gutscheinvorlage (PDF)](../output/pdf/TALENTEXPERTE-Gutschein-Vorlage.pdf). Sie enthält genau vier leere Formularfelder: Name, Datum, Gutschein-Nummer und Guthaben. Sie ist die wiederverwendbare Masterdatei ohne Kundendaten; eine erneute Gestaltung ist nicht nötig.

**Bestätigt:** Für neue Gutscheine direkt die nachstehende schlichte Briefvorlage verwenden. Standard ist ein einseitiges PDF auf weißem A4-Hochformat mit TALENTEXPERTE-Logo und kurzer persönlicher Begleitmail. Kein Campfoto, schwarzes Querformat, Werbemotiv, QR-Code oder Türkis. Eine reine E-Mail ersetzt den PDF-Gutschein nur auf ausdrücklichen Wunsch.

Diese Entscheidung wurde am 21.10.2026 nach Vergleich mit älteren Gutscheinen und anschließender Freigabe der schlichten Fassung bestätigt. Die später gefundene aufwendige Querformatvorlage ist **kein Standard**. Nicht bei jeder Anfrage erneut nach einem Design suchen.

**Historische Belege:** Mehrere schlichte PDF-/Pages-Vorlagen von 2021–2024 liegen lokal unter `~/Library/Mobile Documents/com~apple~CloudDocs/04-TALENTEXPERTE/Gutscheine/` und im Unterordner `Google Drive/Gutscheine/` von `04-TALENTEXPERTE`. Eine geprüfte Mail vom 23.03.2024 belegt PDF-Anhang plus kurze Begleitmail. Diese Archive enthalten personenbezogene Daten; nicht nach Git oder auf die Website kopieren. Historische Adressen, Telefonnummern, Unterschriften und Trainingsangebote nicht ungeprüft übernehmen.

## Masterdatei ausfüllen und erhalten

1. PDF **zuerst duplizieren** und die Arbeitskopie privat unter `steuerberater/gutscheine/JJJJ-MM-TT/` speichern. Die neutrale Masterdatei unter `output/pdf/` niemals mit Kundendaten speichern oder versenden.
2. In Vorschau oder einem PDF-Reader mit Formularunterstützung vier Felder ausfüllen: `name` (vollständiger Name), `datum` (TT.MM.JJJJ), `gutschein_nummer` (geprüfte eindeutige Referenz), `guthaben` (Umfang **mit Einheit**, etwa „3 volle Camptage“ oder ausdrücklich freigegebener Eurobetrag). Datum bis 10, Nummer bis 32, Name/Guthaben bis 50 Zeichen; Name und Guthaben sind mehrzeilig. Bei längeren Angaben nichts stillschweigend kürzen, sondern eine passende individuelle Kopie erstellen.
3. Speichern, schließen und erneut öffnen. Alle vier Werte und die vollständige Darstellung prüfen. Keine Testwerte oder leeren Pflichtfelder versenden. PDF-Reader erzwingen Pflichtfelder beim Speichern nicht zuverlässig; deshalb bleibt diese Prüfung notwendig.
4. Die neutralen Sätze beziehen sich auf Name und Guthaben im Kopf. Persönliche Anrede, Genesungswünsche und weitere Erläuterungen gehören in die Begleitmail; Herkunft und Bewilligung werden in Supabase dokumentiert. So sind keine weiteren Textstellen oder Unterschriften zu ersetzen. Die ausführliche Brieftextvorlage unten bleibt für ausdrücklich individuell formulierte Gutscheine verfügbar.

**Technik:** Einseitiges AcroForm-PDF; feste Texte in eingebettetem Arial, die vier editierbaren Felder in der PDF-Standardschrift Helvetica für Reader-Kompatibilität. Keine Kundendaten, versteckten Alttexte oder persönlichen Unterschriften. Die Masterdatei ist intern versioniert und wird von der Website-Allowlist nicht veröffentlicht. Ausgefüllte Kopien bleiben ausschließlich in der privaten Ablage.

**Reproduktion:** [`scripts/create-voucher-template.py`](../scripts/create-voucher-template.py) erzeugt ausschließlich die leere Masterdatei und prüft ihre vier Felder. Mit Python einschließlich `reportlab` und `pypdf` aus den verfügbaren Codex-Workspace-Abhängigkeiten ausführen: `python3 scripts/create-voucher-template.py`. Der Generator verwendet lokal installiertes Arial unter `/System/Library/Fonts/Supplemental/Arial.ttf`; fehlt es, bricht er vor einer Änderung ab. Er ist kein Ausfüllskript und darf keine Kundendaten erhalten.

## Reproduzierbare PDF-Gestaltung

**Bestätigt:** Maße der am 21.10.2026 freigegebenen schlichten Fassung, in PDF-Punkten (1 pt = 1/72 Zoll); Koordinaten ab linker unterer Seitenecke:

| Element | Vorgabe |
|---|---|
| Seite | A4 hoch, 595,28 × 841,89 pt, weiß, eine Seite |
| Logo | [`ci/logo.png`](../ci/logo.png), x=32, y=702, Breite 68 pt; Höhe proportional, transparente Fläche erhalten |
| Kopfzeile | x=110, Grundlinie y=730; Arial 12 pt, `#555555`; `FUSSBALLSCHULE TALENTEXPERTE \| GUTSCHEIN` |
| Kontaktzeile | x=110, y=708; Arial 8 pt, `#555555`; aktuelle TALENTEXPERTE-Kontaktdaten |
| Trennlinie | x=110 bis 550, y=692; 1 pt, `#e50000` |
| Brieftext | x=110 bis maximal 550; Arial 10,5 pt, `#202020`; mindestens 16 pt Zeilenabstand |
| Reihenfolge | Datum ab y=652; Kind und Nummer ab y=613; Anrede ab y=539; danach Guthaben, Herkunft, Bedingungen, Einlösung, Gruß und Absender |
| Abschluss | TALENTEXPERTE und bestätigte Trainingsanschrift; ausreichend Weißraum |

Text umbrechen, wenn Namen oder Erläuterungen länger sind; keine feste Zeichenposition überlaufen lassen. Absätze mindestens 14 pt voneinander trennen. Keine Schriftverkleinerung zum Erzwingen einer Seite. Keine privaten Geburtstage, Wohnanschriften oder medizinischen Details hinzufügen. Arial ist die belegte Briefschrift; die Display-Schrift der Website ist hier nicht anzuwenden.

PDF mit eingebetteter Schrift erzeugen, Text extrahieren und die gerenderte Seite visuell prüfen. Vorhandene lokale PDF-Werkzeuge verwenden; kein neues Designsystem erforderlich. Persönliche handschriftliche Unterschriften niemals aus alten Gutscheinen kopieren. Eine vom Betreiber ergänzte Unterschrift und dessen finale Anhangsfassung erhalten.

Die neutrale Formularfassung übernimmt Kopf und Briefgestaltung. Ihre vier Felder beginnen bei x=225, sind 325 pt breit und liegen bei y=640 (Datum), 599 (Name), 558 (Nummer), 503 (Guthaben). Datum/Nummer sind 24 pt, Name/Guthaben 36 pt hoch. Der neutrale Brieftext beginnt bei y=461. Diese Fassung benötigt keine zusätzliche Anrede oder Herkunftszeile im PDF.

## Ausfüllbare Textvorlage: Camptage

Alle eckigen Platzhalter vor Ausgabe ersetzen. Nur bestätigte Angaben einsetzen; Singular/Plural anpassen. Der folgende Block ist die wiederverwendbare Inhaltsvorlage, kein bereits ausgestellter Gutschein:

```text
FUSSBALLSCHULE TALENTEXPERTE | GUTSCHEIN
[AKTUELLE TELEFONNUMMER] | kontakt@talentexperte.de | www.talentexperte.de

Ausgestellt am: [TT.MM.JJJJ]

Für: [VOLLSTÄNDIGER KINDESNAME]
Gutschein-Nr.: [EINDEUTIGE REFERENZ]

[PASSENDE ANREDE],

[VORNAME] erhält diesen Gutschein für [ANZAHL IN WORTEN] volle Tage
bei einem unserer Fußballcamps.

Die Gutschrift umfasst [BESTÄTIGTE CAMPS UND TAGE].

Dieser Gutschein ist unbefristet gültig und auf andere Personen übertragbar.

Bitte nennen Sie uns die Gutschein-Nummer vor der nächsten Campbuchung
per E-Mail an kontakt@talentexperte.de, damit wir die Tage anrechnen können.

Mit freundlichen Grüßen

[BESTÄTIGTER AUSSTELLERNAME]

FUSSBALLSCHULE TALENTEXPERTE
Trainingsanschrift: [AKTUELLE BESTÄTIGTE TRAININGSANSCHRIFT]
```

**Bestätigt:** Unbefristete Gültigkeit und Übertragbarkeit stehen in den geprüften Altvorlagen und in der freigegebenen schlichten Fassung. Ein abweichender Einzelfall benötigt eine ausdrückliche Entscheidung. Ein Tagesguthaben nicht selbstständig in Euro umrechnen. Für ausdrücklich beauftragte Wertgutscheine den bestätigten Eurobetrag statt Camptagen einsetzen und den Leistungsumfang prüfen. Historische Einlösbarkeit für Stützpunkt-, Einzel- oder Duo-Training ist keine automatische Freigabe für neue Gutscheine.

## Ablauf pro Vorgang

1. **Anmeldung und Anspruch prüfen.** Kind und Camp eindeutig in Supabase bestimmen. Zahlung und etwaige Erstattung nach [`PAYMENT-INQUIRY-WORKFLOW.md`](PAYMENT-INQUIRY-WORKFLOW.md) abgleichen. Frühere Zusagen im TALENTEXPERTE-Postfach und vorhandene Notizen prüfen; fehlenden Nachweis offen benennen. Elternwunsch allein ist keine Betreiberfreigabe für eine neue Gutschrift.
2. **Doppelausstellung ausschließen.** Nach bereits ausgestellten, versendeten und eingelösten Gutscheinen in Anmeldenotizen, `admin_todos`, Postfach und privater Ablage suchen. Bei erneutem Versand vorhandene Referenz und Restguthaben erhalten. Neue Referenz vor Anlage auf Kollision prüfen; ein mögliches Schema ist `TE-JJJJMMTT-<kurze eindeutige Kennung>`. Bestehende Nummern nicht umnummerieren. Die Referenz ist kein Sponsor- oder automatisch gültiger Online-Rabattcode.
3. **Gutschein ausstellen.** Freigegebenen Umfang mit obiger Vorlage umsetzen. Privat unter `steuerberater/gutscheine/JJJJ-MM-TT/` speichern; der Ordner ist gitignoriert. Nicht unter dem öffentlich deployten `pdf/`, `images/` oder `ci/` ablegen. Den ausgestellten Gutschein nicht mit einem alten Kunden-PDF als bearbeitbarer Vorlage verwechseln: keine fremden Metadaten oder verdeckten Texte übernehmen.
4. **In Supabase dokumentieren.** Vorhandene Notizen erhalten. Referenz, Ausstellungsdatum, freigegebenen Umfang, Herkunft, Restguthaben und Status „noch nicht versendet / noch nicht eingelöst“ an der konkreten Anmeldung ergänzen. Bei mehreren Quellanmeldungen eindeutig verknüpfen und kein zweites Guthaben erzeugen. Offene Versandaufgabe in `admin_todos` mit Anmeldung verknüpfen; vorhandene Aufgabe aktualisieren. Eine Gutscheinnotiz ändert weder Zahlungsstatus noch erzeugt sie eine Erstattung.
5. **Freundliche Begleitmail vorbereiten.** Anrede aus dem Schriftverkehr übernehmen, PDF und Umfang nennen, bei Verzögerung knapp entschuldigen und bei Krankheit gute Besserung wünschen. Keine Diagnosen wiederholen oder unnötige Nachweise anfordern. Mit Einlösungshinweis und passender Hilfe enden. Genau eine aktuelle TALENTEXPERTE-Signatur; Ausstellername im PDF und tatsächlichen Mailabsender jeweils prüfen, keine Personen stillschweigend austauschen.
6. **Konto, Inhalt und Anhang prüfen.** Ausschließlich bestätigtes TALENTEXPERTE-Postfach bzw. bestätigter Resend-Weg gemäß [`INTEGRATIONS.md`](INTEGRATIONS.md). `kontakt@talentexperte.de` als Absender; tatsächliches Konto, SMTP-/Dienstidentität, sichtbaren Namen, Reply-To, Empfänger, CC/BCC, Signatur und finalen PDF-Anhang kontrollieren. Bei Resend zusätzlich dessen BCC-Archivregel beachten. Der AIXTRA-WEB-Gmail-Connector ist kein zulässiger Ersatz. Apple Mail mit bestätigtem TALENTEXPERTE-Konto wurde als funktionierender Weg geprüft; die Identität ist jedes Mal neu zu kontrollieren.
7. **Versand getrennt behandeln.** „Vorbereiten“, „ausstellen“ oder eine Layoutfreigabe autorisiert keinen Mailversand. Bei ausdrücklichem Versandauftrag ohne erneute Rückfrage senden. Bearbeitet der Nutzer den Entwurf oder Anhang selbst, seine Änderungen erhalten und nicht parallel senden. Meldet er eigenen Versand, keinen weiteren Versand auslösen.
8. **Erfolg nachweisen und abschließen.** Gesendet-Ordner bzw. Dienstnachweis auf Empfänger, Absender, Zeitpunkt und PDF-Anhang prüfen. Ein verschwundenes Fenster oder eine leere Entwurfsliste beweist keinen Versand. Erst nach Nachweis die Versandnotiz mit Zeitpunkt und Nachrichtenreferenz ergänzen und `admin_todos` auf erledigt setzen. Bei unklarem Ausgang zuerst prüfen, niemals blind erneut senden. Versand bedeutet nicht Einlösung: das Restguthaben bleibt bestehen.

## Einlösung und Grenzen

**Vorläufiger manueller Arbeitsweg:** Guthaben und Historie vor Anrechnung prüfen; beanspruchte Tage bzw. Betrag, Zielanmeldung, Datum und neuen Restbestand nachvollziehbar dokumentieren. Parallele Bearbeitung desselben Guthabens vermeiden und vor Abschluss erneut lesen; widersprüchliche Änderungen vor Anrechnung klären. Vollständig verbrauchte Gutscheine als eingelöst kennzeichnen; Teilguthaben erhalten. Zahlungsbeträge und Links einer Zielanmeldung nur im dafür geprüften Betriebsablauf anpassen, nicht durch einen geratenen Status „bezahlt“.

**Offen:** Eine eigenständige automatische Verwaltung persönlicher Tages-/Wertgutscheine samt Teileinlösung und Online-Anrechnung ist hier nicht belegt. Vor technischen Änderungen Live-Schema und vorhandene Abläufe prüfen. Bis dahin manuelle Anrechnung und Rücksprache vor Buchung; nicht versprechen, dass Eingabe der Nummer im Onlineformular ausreicht. `sponsoring_entitlements` gehört zum separaten Sponsoringablauf und darf nicht zweckentfremdet werden.

## Abschlusskontrolle

- [ ] Freigegebene schlichte Briefgestaltung; eine lesbare, visuell geprüfte Seite mit Logo.
- [ ] Kind, Referenz, Datum, Guthaben, Bedingungen und Kontaktdaten stimmen; keine Platzhalter oder fremden Daten.
- [ ] Konto, Empfänger, Reply-To, Signatur und tatsächlich angehängte finale PDF-Fassung geprüft.
- [ ] Versand ausdrücklich autorisiert oder Betreiber hat selbst gesendet; Erfolg nachgewiesen, kein Doppelversand.
- [ ] Supabase-Notiz und Aufgabe aktuell; Restguthaben weiterhin korrekt.
- [ ] Personenbezogene PDF-/Maildaten bleiben privat und außerhalb von Git/Deployment.
