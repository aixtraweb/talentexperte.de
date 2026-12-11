# TALENTEXPERTE – Kundenakte

Stand 12.12.2026 · Projektstand vor dem Inhaberwechsel

## Verantwortliche und Kontakt

| Zeitraum | Verantwortung |
|---|---|
| Bis einschließlich 31.12.2026 | Alejandro Medina, Gründer und bisheriger Inhaber |
| Ab 01.01.2027, 00:00 Uhr | Elias Medina, künftiger Inhaber, sportlicher Leiter und Cheftrainer |

Die unentgeltliche Übergabe der Fußballschule ist zum Jahreswechsel vorgesehen. Beide führen ein Einzelunternehmen. Der tatsächliche Vollzug ist noch zu dokumentieren.

- Elias erreicht man telefonisch und per WhatsApp unter **+49 1573 7934429**.
- Die E-Mail-Adresse bleibt **kontakt@talentexperte.de**.
- Die künftige Geschäftsanschrift vor Veröffentlichung mit Elias bestätigen. Der Branderhofer Weg in Aachen-Burtscheid ist der Trainingsort.

## Unterlagen zur Übergabe

Im lokalen Ordner `Uebergabe-TALENTEXPERTE` neben dem Website-Repository liegen drei Dokumente als bearbeitbare Word-Datei und als PDF mit Logo.

| Datei ohne Endung | Verwendung |
|---|---|
| `01-Schenkungsvertrag` | Entwurf mit Anlagen für Inventar, Rechte, Verträge und Abrechnung. Vor Unterzeichnung prüfen und ergänzen. |
| `02-Aufgabenliste` | Gemeinsame Arbeitsliste mit 25 Aufgaben und Fristen. Hier den Erledigungsstand pflegen. |
| `03-Behoerdenbestaetigung` | Nach der tatsächlichen Übergabe unterzeichnen und bei Bedarf als ergänzenden Nachweis vorlegen. |

Vertragsausfertigungen, Steuerunterlagen, Kontodaten und personenbezogene Übergabeprotokolle bleiben außerhalb von Git und Website.

## Aufgaben zum Jahreswechsel

- [ ] **Alejandro und Elias im Dezember** – Vertragsform mit dem Notariat und Bewertung, steuerliche Behandlung sowie Anzeigefristen mit der Steuerberatung klären. Die bisherige Einschätzung ersetzt keine Vollzugsbestätigung.
- [ ] **Alejandro bis 31.12.2026** – Gewerbemeldung zum Betriebsende mit der Stadt Aachen abstimmen. Inventar und Altvorgänge einschließlich Gutscheinen, Vorauszahlungen, Rückbuchungen und Erstattungen abgleichen.
- [ ] **Elias zum 01.01.2027** – Gewerbeübernahme anmelden, steuerliche Erfassung vorbereiten, Versicherungsschutz und eigenes Geschäftskonto sicherstellen. Eine Übertragung des bisherigen N26-Kontos ist unbestätigt.
- [ ] **Beide vor neuen Buchungen** – Mit dem JSC Blau-Weiss Aachen die geltende Kooperationsvereinbarung, Veranstalterrolle, Zahlungsabwicklung und Platzzuweisung klären. Die vorliegende Fassung vom März 2024 nennt Alejandro als Vertreter der Fußballschule.
- [ ] **Elias und Technik** – Stripe-Betreiber, Auszahlungskonto, Testzahlung und Erstattung prüfen. Domain, Hosting, E-Mail, Supabase und weitere Zugänge kontrolliert übergeben. Berechtigungen und Rechtsgrundlagen vor Freigabe von Teilnehmerdaten prüfen.

## Website und Camps

| Stand im Repository | Noch offen |
|---|---|
| `032c43d` – Terminvorschau 2027, FAQ und strukturierte Daten | Platzzuweisung, Preis und Zahlungsweg vor Buchungsfreigabe prüfen. Beim Abgleich am 12.12.2026 waren alle vier Camps in Supabase archiviert. |
| `c781dbb` – Inhaber, Kontakt, Telefon- und WhatsApp-Links, Impressum, Datenschutz, Bestätigungen und drei FAQ-PDFs aktualisiert | Vorbereitung auf den Wechsel. Für die Veröffentlichung im Dezember gilt die Korrektur in `09cd52b`. |

Die Vorschau umfasst 30.03.–02.04., 19.–22.07., 23.–26.08. und 25.–28.10.2027, jeweils vier Tage von 09:00 bis 15:00 Uhr. Wegen Ostermontag beginnt das Ostercamp am Dienstag.

- [ ] **Technik** – Die bisherige Nummer steht noch in `supabase/functions/_shared/talentexperte-email-signature.ts` und `scripts/create-voucher-template.py`. Vor der nächsten Verwendung Vorlagen und erzeugte Ausgaben prüfen und aktualisieren.
- [ ] **Zum 01.01.2027** – Nach bestätigter Übergabe Impressum einschließlich Umsatzsteuer-ID, Datenschutz, Bestätigungs-PDF, Startseite, JSON-LD und `llms.txt` erneut prüfen, umstellen und veröffentlichen. Keine automatische Umschaltung.

### Veröffentlichung am 12.12.2026

- `09cd52b` ist auf www.talentexperte.de live. Alejandro bleibt bis zum Wechsel als Inhaber ausgewiesen. Die neue Nummer und die vier geplanten Camps sind veröffentlicht. Die Anmeldung bleibt geschlossen.
- Elf öffentliche Dateien gezielt übertragen. Der vollständige Probelauf hätte zusätzlich unbearbeitete Herbstcamp-Fotos und eine Affinity-Datei veröffentlicht. Diese Dateien blieben lokal. Keine Änderung an Supabase oder Stripe.
- Geprüftes Serverbackup vor dem Upload im TALENTEXPERTE-Backupverzeichnis: `backup_2026-12-12_00-44-12_pre_09cd52b.tar.gz`.
- Alle elf Dateien sowie CSS, Titelbild, robots.txt und Sitemap lieferten HTTP 200 und stimmten bytegenau mit dem lokalen Stand überein. Deployment-Sicherheitstests bestanden. HSTS und X-Content-Type-Options fehlen im Hosting-Profil. Bei 320 px ragt der Link zur erneuten Anforderung auf der Bestätigungsseite ohne Token über den Rand.

Weitere Betriebsregeln stehen im [Projekt- und Betriebshandbuch](../PROJEKT-HANDBUCH.md).
