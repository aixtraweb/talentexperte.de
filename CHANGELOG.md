# Changelog

## 2026-10-21 — Schlichte Gutscheinvorlage und Betriebsablauf festgehalten

- Neutrale AcroForm-Masterdatei unter `output/pdf/TALENTEXPERTE-Gutschein-Vorlage.pdf` ergänzt: vier leere Felder für Name, Datum, Gutschein-Nummer und Guthaben. Reproduzierbarer Generator unter `scripts/create-voucher-template.py`; Ausfüllen nur in privater Kopie.
- PDF-Prüfung: eine Seite, vier leere kanonische Formularfelder samt Widgets; Speichern/Wiederöffnen mit synthetischen Testwerten und Umlauten sowie visuelle Kontrolle von leerer und ausgefüllter Fassung.
- `docs/VOUCHER-WORKFLOW.md`: freigegebener A4-Brief mit Logo, konkreten Layoutmaßen, neutraler Textvorlage und Ablauf für Prüfung, Ausstellung, private Ablage, Begleitmail, Versandnachweis und manuelle Einlösung.
- Standard in Handbuch, Designsystem, Inhaltsleitfaden, Entscheidungen und Dokumentationsinventar verknüpft. Aufwendige Querformatgestaltung ist kein Standard.
- Klare Trennung von persönlichen Guthaben und Sponsorcodes sowie von Ausstellung, Versand und Einlösung. Betreiberänderungen am Entwurf und eigener Versand werden berücksichtigt.
- Dokumentationsänderung ohne Website-, Datenbank- oder Versandänderung. Relative Links, Diff, Datenschutz und Ausschluss der privaten PDF-Ablage aus Git/Deployment geprüft. Bestehende offene Sponsor-Rolloutfrage bleibt unverändert; automatische persönliche Gutscheinverwaltung wird nicht behauptet.

## 2026-10-17 — Ankunft und Campinformationen vereinheitlicht

- Startseite samt FAQ-Schema, Bestätigungsseite und PDF-Ausgabe: Ankunft ab 09:00 Uhr, täglich zwischen 09:00 und 10:00 Uhr möglich.
- Drei FAQ-PDFs und Sponsoring-Generator abgeglichen; Packliste nennt Fußballschuhe ohne zusätzliche Schienbeinschoner-Vorgabe.
- Stark eingeschränkte Erreichbarkeit während 09:00–15:00 Uhr und Bitte um kurze Nachricht bei Erkrankung/Nichtteilnahme ergänzt.
- Betreiberentscheidung in Handbuch und Inhaltsleitfaden festgehalten; E-Mail bleibt Vorlage zur Kontrolle.
- QA: Sicherheitstests bestanden; FAQ auf Desktop (1440 px) und Mobil (390 px), Tastatur, Konsole und JSON-LD geprüft. Geänderte FAQ-Seiten und persönliche PDF-Ausgabe mit lokalen Testdaten visuell geprüft.
- Veröffentlichung: gezielte Übertragung ausschließlich der zwei HTML-Dateien und drei PDFs nach Backup im bestätigten TALENTEXPERTE-Webroot; keine Löschsynchronisation oder Übertragung fremder Änderungen.

## 2026-10-14 — Herbstcamp II abgesagt und Anmeldung gesperrt

- Herbstcamp II (26.–29.10.2026) auf Betreiberauftrag in Supabase auf `abgesagt` gesetzt; Herbstcamp I bleibt `aktiv` und buchbar. Bestehende Buchungen unverändert.
- Startseite: Absage im Hero und in der Campkarte, keine Anmeldelinks zu Camp II; widersprüchliche Wochenwahl, Countdown und Plakate mit beiden Terminen aktualisiert.
- Stylesheet-Link auf der Startseite versioniert, da ein älterer Browsercache noch ohne aktuelle Herbstcamp-Stile geladen wurde; CSS selbst unverändert.
- Elternformular zeigt Camp II deaktiviert als abgesagt; Firmenformular schließt es über den bestehenden Aktiv-Filter aus. Meta-/FAQ-/Eventdaten, `llms.txt` und Sitemap aktualisiert.
- Migration `20261014160000_respect_camp_status_in_public_availability.sql`: `buchbar` berücksichtigt den Aktivstatus statt nur freie Plätze; Spalten, Grants und Aggregatgrenze bleiben erhalten.
- Sicherheitstests erweitert: abgesagtes Camp ist öffentlich nicht buchbar; gültige Eltern-/Firmen-Testanfragen werden vor Speicherung oder Versand mit HTTP 409 abgewiesen.

## 2026-09-28 — Search-Console-Verifizierung (Ausnahme zur Projekttrennung)

- Betreiberentscheidung: Property per `googled0f4b13b6eb20b6f.html` mit dem AIXTRA-WEB-Google-Konto bestätigen, Reporting-Service-Account lesend als „Nutzer“ berechtigen (siehe `docs/DECISIONS.md`).
- `ci/deploy.sh`: Verifizierungsdatei auf die Positivliste, damit `--delete-excluded` sie nicht entfernt.

## 2026-09-28 — Allergieangaben 3 Monate nach Campende leeren

- Betreiberentscheidung: ausschließlich Allergie-/Gesundheitsangaben werden 3 Monate nach Campende entfernt; alle übrigen Anmeldedaten bleiben für Steuer/Finanzamt erhalten.
- Migration `20260928090000_clear_expired_health_data.sql` eingespielt: `clear_expired_health_data()` leert `anmeldungen.allergien`/`firmen_anmeldungen.allergien` und bereinigt Kopien in `security_audit_log`; täglicher pg_cron-Job 03:30 UTC; Protokoll `health_data_cleanup_runs`. Probelauf mit Rollback, danach erster Lauf: 18 + 2 Datensätze (Ostercamp I/II); Anmeldungen, Notizen und Teilnahmedaten unverändert.
- `code.gs`: `previewAllergyCleanup()`, `clearExpiredAllergies()`, `setupAllergyCleanupTrigger()` für Google-Tabelle (Spalte M) und Google-Kontakte; `setupTrigger()` ersetzt nur noch den eigenen Trigger. Muss im Apps-Script-Projekt eingefügt und einmal eingerichtet werden.
- `datenschutz.html`: Löschfrist für Gesundheitsangaben in Abschnitt 3 und 12.

## 2026-09-27 — Aufbewahrung statt Löschroutine

- Betreiberentscheidung: Zu Anmeldungen wird nichts gelöscht (Aufbewahrung für Steuerberater und Finanzamt). Die vorbereiteten, **nie eingespielten** Migrationen `20260927120000_add_retention_policy.sql` und `20260927121000_schedule_retention_policy.sql` entfernt; Datenbank geprüft: keine Funktionen, Tabellen oder Cron-Jobs angelegt, nichts gelöscht.
- `docs/LOESCHKONZEPT.md` als Aufbewahrungskonzept neu gefasst.
- `datenschutz.html` Abschnitt 12: Anmelde-, Teilnahme-, Zahlungs- und Rechnungsdaten bis zu 10 Jahre (§ 147 AO, § 257 HGB), E-Mails bis 6/10 Jahre, Bestätigungslinks ungültig 30 Tage nach Campende, Server-Logs 7 Tage; Löschwunsch → Löschung bzw. Sperrung.

## 2026-09-27 — Löschkonzept (vorbereitet, Aktivierung ausstehend)

- `docs/LOESCHKONZEPT.md`: Fristen R1–R13 für Datenbank, Google Workspace, Postfach, Server-Logs (7 Tage, geprüft), Browser und Fotos.
- Migration `20260927120000_add_retention_policy.sql`: `retention_counts()`, `retention_preview()`, `apply_retention_policy()` (R1 Freitext/Allergien 3 Monate, R2 Teilnahme 12 Monate, R3 Tokens, R4 Formularschutz, R5 Outbox, R6 Sicherheitsprotokoll; bereinigt Protokollkopien mit), Tabelle `retention_runs`. Migration `20260927121000_schedule_retention_policy.sql`: täglicher pg_cron-Lauf 03:30 UTC.
- `datenschutz.html` Abschnitt 12 „Speicherdauer und Löschfristen“ neu – **noch nicht deployt**, bis die Löschroutine aktiv ist.

## 2026-09-27 — Impressum-Anschrift

- `impressum.html`: Anschrift nach § 5 TMG auf Betreiberanweisung von Würselener Wall 8, 52070 Aachen auf Kornelimünsterweg 15a, 52066 Aachen geändert (jetzt identisch mit der verantwortlichen Stelle in der Datenschutzerklärung).

## 2026-09-27 — Datenschutzerklärung komplett neu, keine Drittanbieter-Ressourcen mehr

- `datenschutz.html` vollständig neu gefasst (15 Abschnitte): Verantwortlicher (Kornelimünsterweg 15a laut Betreiber), Rechtsgrundlagen inkl. Art. 9 für Allergieangaben, Hoster Feyer Media GmbH (hostingwerk), Session Storage statt Cookies, Camp-Anmeldung (Supabase Frankfurt, Google Workspace Sheet/Kontakte), Förderpartner, Anwesenheit/Trainingswerte, Stripe/PayPal/Überweisung/bar, Resend (DPF + SCC) mit BCC-Archiv, Bewertungsanfragen (§ 7 Abs. 3 UWG, Widerspruch), WhatsApp-Links, Live-Plätze, OpenStreetMap, Google-Links, Instagram-Feed, Fotos/Videos (Einwilligung laut AGB), Drittlandübermittlung, Speicherdauer, Betroffenenrechte, LDI NRW. Newsletter-Abschnitt entfernt (kein Angebot).
- jsPDF 2.5.1 (bisher cdnjs) und Supabase JS 2.49.1 (bisher jsDelivr) nach `vendor/` übernommen; npm-Prüfsummen und Abgleich mit den CDN-Dateien.
- `agb.html`, `impressum.html`, `datenschutz.html` luden Google Fonts von Google-Servern – auf lokale `css/fonts.css` umgestellt.
- Statische Prüfung aller öffentlichen Seiten: keine externen Ressourcen außer eigener Supabase-Datenbank und OpenStreetMap-Kacheln.

## 2026-09-27 — Datenschutzerklärung ergänzt

- `datenschutz.html`: neuer Abschnitt „8. Plugins und Tools“ (OpenStreetMap-Kacheln mit lokal gehostetem Leaflet, Google-Links für Route/Rezensionen erst nach Klick, Live-Anzeige freier Plätze über Supabase, Server Frankfurt). Instagram-Absatz auf den lokalen Feed umgestellt (keine Übermittlung beim Seitenaufruf, Anbieter Meta Platforms Ireland).
- Fakten vor Veröffentlichung geprüft: Supabase-Region `eu-central-1`, Supabase-Anschrift laut Nutzungsbedingungen, UK-Angemessenheitsbeschluss (erneuert 19.12.2025, gültig bis 27.12.2031).

## 2026-09-27 — Google-Bewertungen per eigenem Sync

- Neues Skript `scripts/google-reviews-sync.mjs`: liest den öffentlichen Google-Maps-Eintrag (ohne Login, Cookie-Banner abgelehnt, Identitätsprüfung Name + Adresse) und schreibt Note, Anzahl und neueste Rezensionen statisch in `index.html` (Karten, JSON-LD, Hero, Footer) und `anmeldung.html` (Sterne-Leiste, Zitate).
- Markerblöcke `GOOGLE-REVIEWS`, `GOOGLE-TRUST`, `GOOGLE-QUOTES` um die bestehenden Inhalte gesetzt.
- Rückfallstufe für Googles eingeschränkte Ansicht (aktuell aktiv): nur Note abgleichen, Anzahl/Zitate unverändert. Erster Lauf: Note 5,0 bestätigt, keine inhaltliche Änderung.

## 2026-09-27 — Instagram-Feed ohne Elfsight

- Elfsight-Widget (deaktiviert, leerer Bereich) entfernt: Container, Lazy-Loader-Skript, Preconnect sowie `elfsightcdn.com`/`*.elfsight.com` und `unpkg.com` aus der CSP von `index.html`.
- Neues Skript `scripts/instagram-sync.mjs`: liest @talentexperte öffentlich ohne Login (Playwright, wenige Seitenaufrufe), lädt die letzten 8 Beiträge als vollständige 4:5-Bilder nach `images/instagram/` (JPG + WebP, 640×800) und schreibt das Raster statisch zwischen die `INSTAGRAM-FEED`-Marker in `index.html` (Alt-Texte aus Bildunterschrift ohne Emojis/Hashtags).
- `css/main.css`: `.insta-grid`/`.insta-post` (4 Spalten, mobil 2).
- Eigenständige TALENTEXPERTE-Umsetzung nach dem Prinzip des Elfsight-Ersatzes; keine AIXTRA-WEB-Skripte, -Widgets oder -Datenquellen (Projekttrennung).

## 2026-09-26 — Leaflet lokal, Datenschutz-Entwurf Karte

- Leaflet 1.9.4 aus dem offiziellen npm-Paket (Prüfsumme gegen Registry verifiziert) nach `vendor/leaflet-1.9.4/` übernommen (JS, CSS, Bilder, Lizenz); `index.html` lädt nicht mehr von `unpkg.com`.
- `ci/deploy.sh`: `/vendor/***` in die Deployment-Allowlist aufgenommen.
- Entwurf für die Datenschutzerklärung (OpenStreetMap, Route-Link, Live-Plätze via Supabase) in `docs/DATENSCHUTZ-ENTWURF-KARTE.md` – nicht veröffentlicht, Freigabe offen.

## 2026-09-26 — Dokumentation der Web-Arbeiten, JSON-LD Anmeldung

- `anmeldung.html`: vergangene Oster-/Sommer-Events aus JSON-LD entfernt, Herbst-Events mit Kampagnenbildern (jetzt konsistent zur Startseite).
- Dokumentiert in `docs/DESIGN-SYSTEM.md` (Hell/Dunkel, Herbst-Tokens, Medienpfade), `docs/COMPONENTS.md` (Saisonkampagne, Live-Verfügbarkeit, Videos, Anmeldung-Kopf, Karte), `docs/DECISIONS.md`, `docs/STRUCTURED-DATA.md`, `docs/SEO-GEO.md`, `docs/INTEGRATIONS.md`, `docs/OPEN-QUESTIONS.md` (Elfsight, Datenschutz Karte, statische Bewertungszahl, faq-camps.pdf).

## 2026-09-26 — Startseite: Hell/Dunkel-Rhythmus

- Neue Klassen `.theme-light` / `.theme-light--white` in `css/main.css` (Variablen-Overrides + Karten, Bewertungen, Ablauf, FAQ).
- Hell: Über uns, Bewertungen, Training, Ablauf, Galerie, Instagram, FAQ. Dunkel bleiben Hero, Herbstcamp, Leistungen, Termine, Videos, Standort, CTA und Footer.

## 2026-09-26 — Bestätigungsseite hell

- `css/bestaetigung.css`: heller, kontrastreicher Stil passend zur Anmeldung (weiße Karten, dunkle Schrift, abgedunkelte Status-Farben für Grün/Türkis/Gelb/Rot, helle Statuskarten für Sponsoring und offene Zahlung, helle Buttons und Kontaktlinks, Lookup-Karte). Navigation bleibt dunkel; Logik unverändert.

## 2026-09-26 — Anmeldeseite: heller, kontrastreicher, Vertrauensnachweise

- Formularbereich auf helles, warmes Design umgestellt (weiße Karten, dunkle Schrift, sichtbare Feldränder, Fokus-Ringe); Navigation und Erfolgs-/Fehler-Overlays bleiben dunkel.
- Großes Herbst-Banner durch kompakte Herbst-Leiste ersetzt, Navigation verschlankt, Kopfbereich verkürzt: Camp-Auswahl liegt auf Desktop und Mobil jetzt im ersten Bildschirm; Stepper klebt korrekt unter der Navigation.
- Sterne-Leiste „5,0 · 43 Google-Rezensionen“ (Link zu Google) plus „Seit 2005 · 4.000+ Kinder · Sichere Zahlung“ im Kopf; zwei echte Google-Elternstimmen direkt vor AGB und Absenden.
- Camp-Auswahl zweispaltig, Grün-/Rottöne für helle Flächen kontraststark angepasst.

## 2026-09-26 — Standortkarte repariert

- CARTO-Kacheln verlangen inzwischen einen API-Key („API KEY REQUIRED“); Leaflet-Karte auf OpenStreetMap-Standardkacheln umgestellt, dezent entsättigt, mit lesbarer Namensnennung.
- Button „Route planen“ (Google-Maps-Routenziel Branderhofer Weg 15) unter der Karte ergänzt.

## 2026-09-26 — Ehemaliger Trainer entfernt

- Foto des nicht mehr aktiven Trainers (`images/trainer.*`, `trainer-480/768.*`) aus „Alles inklusive“ entfernt und gelöscht; ersetzt durch Pokal-Foto aus Sommercamp II.

## 2026-09-26 — Herbstcamp-Kampagne und Design-Upgrade der Startseite

### Startseite (`index.html`, `css/main.css`)

- Neuer Hero „Deine Ferien. Dein Spiel.“ mit beiden Herbstcamp-Terminen als klickbaren Karten, Countdown bis zum Anpfiff und Herbstcamp-Plakat.
- Live-Verfügbarkeit der Herbstcamps aus der öffentlichen View `camp_verfuegbarkeit_public` (nur `freie_plaetze`); ab ≤10 Plätzen „Nur noch X Plätze“, bei 0 „Ausgebucht“.
- Neue Sektion `#herbstcamp` mit Nutzen für Kinder und Eltern, Fakten und 5 Herbst-Motiven (Lightbox).
- Termine: Herbstcamps als hervorgehobene Karten mit Motiv; Oster- und Sommercamps 2026 nur noch als gedämpfter „Rückblick 2026“.
- Neue Sektion `#videos`: 6 Hochkant-Videos und 4 Teamfotos aus Sommercamp II (Teamfotos ohne Titelzeile und ohne AIXTRA-WEB-Fußzeile zugeschnitten).
- CTA-Banner auf Herbst umgestellt, Sticky-Anmelde-Leiste auf Mobilgeräten, Navigation um Herbstcamp/Videos ergänzt.
- Meta-Title/Description/OG-Bild auf Herbstcamp 2026; JSON-LD: vergangene Oster-/Sommer-Events entfernt, Herbst-Events mit neuen Bildern, neue FAQ „Wann sind die Herbstcamps 2026?“.
- JSON-LD `aggregateRating.ratingCount` von 87 auf 43 an die sichtbare Angabe „43 Google-Rezensionen“ angeglichen.
- `pdf/faq-camps.pdf` wiederhergestellt (lokal versehentlich gelöscht, aber von Startseite und Bestätigung verlinkt).
- Fix: Fotostreifen-Bilder schrumpften auf Mobilgeräten auf wenige Pixel (`flex-shrink`).
- Neue Assets: `images/herbstcamp-2026/`, `images/sommercamp-2026/`, `images/videos/` (AVIF/WebP/JPG bzw. MP4 mit `faststart`).

### Anmeldung (`anmeldung.html`, `css/anmeldung.css`)

- Abgelaufene Camps erscheinen nicht mehr in der Auswahl, nur noch als Hinweiszeile „Bereits abgeschlossen: …“.
- Vorauswahl per Link `anmeldung.html?camp=<camp-id>` (von den Herbstcamp-Buttons der Startseite genutzt).
- Herbstcamp-Banner oberhalb der Anmeldung.

## 2026-09-05 — Social-Produktion vorläufig pausiert

- Vier Sommercamp-Codex-Aufgaben bleiben PAUSED.
- Zwei Sommercamp-LaunchAgents auf dem MacBook und zwei kombinierte Blog-/Social-LaunchAgents auf dem Mini deaktiviert und entladen.
- Betriebspause im Handbuch dokumentiert; Entwürfe und Zugangsdaten erhalten.


## 2026-08-23 — Persistente Aufgabenliste im Admin-Dashboard

### Admin-Dashboard und Supabase

- Neuer Tab „Aufgaben“ mit Offen-/Alle-/Erledigt-Filter, offener Anzahl, Priorität, Fälligkeit und responsiver Camp-Einsatz-Ansicht.
- Aufgaben können angelegt, bearbeitet, erledigt, wieder geöffnet und gelöscht werden; eine optionale Anmeldungsverknüpfung öffnet direkt den privaten Teilnehmerdatensatz.
- Neue Tabelle `admin_todos` ausschließlich für freigeschaltete Dashboard-Admins; anonyme Rollen bleiben gesperrt und jede Änderung wird im vorhandenen `security_audit_log` protokolliert.
- Migration ohne konkrete Teilnehmernamen oder Zahlungsdetails gehalten; operative Sommercamp-II-Aufgaben wurden separat als private Live-Daten angelegt.
- Anonymer Negativtest für `admin_todos` in den Sicherheitstest aufgenommen.
- Migration und Dashboard produktiv ausgerollt; lokale und entfernte Hashes von `admin.html` und `css/admin.css` stimmen überein, der Deployment-Sicherheitstest besteht.
- Rollbackpunkt des Website-Rollouts: `/srv/www/medina-82/backups/talentexperte/backup_2026-08-23_21-48-32.tar.gz`.

## 2026-07-20 — Tagesgesamtzahl der anwesenden Kinder im Dashboard

### Admin-Dashboard

- Bei ausgewähltem Camp zeigt die Anmeldeliste oberhalb der Tabelle für jeden Camptag die Anzahl der bereits als anwesend markierten Kinder im Verhältnis zu allen aktiven Camp-Anmeldungen.
- Die Tagesgesamtzahl steigt oder sinkt unmittelbar mit jedem Anwesenheitshaken und bleibt durch den vorhandenen lokalen Cache auch bei ausstehender Offline-Synchronisierung aktuell.
- Stornierte und erstattete Anmeldungen werden wie in der bestehenden Anwesenheitsansicht nicht in die Gesamtzahl einbezogen; Such- und Statusfilter verfälschen den Camp-Gesamtwert nicht.
- Die gemeinsame Tagesanzeige wurde für Desktop und Mobilgeräte kontrastreich und responsiv gestaltet.
- Das sichtbare Format auf die reine Anwesenheitszahl reduziert: beispielsweise `48` statt `48 / 59`.
- Produktiv auf das bestätigte TALENTEXPERTE-Hostingwerk-Ziel ausgerollt; der Dry-Run enthielt ausschließlich `admin.html` und `css/admin.css`, ohne Löschungen.
- Aktueller Rollbackpunkt nach der Formatkorrektur: `/srv/www/medina-82/backups/talentexperte/backup_2026-07-20_20-56-25.tar.gz`. Lokale, serverseitige und öffentlich ausgelieferte SHA-256-Hashes der beiden Dateien stimmen überein; Deployment-Sicherheitstest und Schutz interner Pfade bestanden.

## 2026-07-20 — Workflow für einzelne Zahlungsrückfragen dokumentiert

### Dokumentation

- `docs/PAYMENT-INQUIRY-WORKFLOW.md` als verbindliches operatives Runbook ergänzt: vorhandene Live-Zugänge zu Supabase, Admin-Dashboard und Stripe werden bei neuen Rückfragen ohne erneute Zugangsklärung direkt verwendet.
- Suchreihenfolge über Anmeldungs-ID, unterschiedliche E-Mail-Adressen, Namen, Betrag und Zeitfenster festgelegt; PayPal-Zahlerdaten innerhalb von Stripe ausdrücklich aufgenommen.
- Sichere Verbuchung für Einzel- und gemeinsame Geschwisterzahlungen, Schutz vor doppelter Erstattung, Erhalt der ursprünglichen Namensschreibweise und abschließende Reminder-/Outbox-Prüfung dokumentiert.
- Handbuch, Root-Runbook, Integrationsübersicht, Dokumentationsinventar, Entscheidungslog und README mit dem neuen Workflow verknüpft.

## 2026-07-20 — Zahlungsfrist auf neue Anmeldungen begrenzt

- Automatik unmittelbar gestoppt, nachdem klargestellt wurde, dass aktuell vorhandene Anmeldungen während des laufenden Campbetriebs nicht verändert werden dürfen; bis dahin war kein Platz automatisch freigegeben worden.
- Eine additive Policy-Grenze ergänzt: Nur Anmeldungen ab dem produktiven Aktivierungszeitpunkt werden vom Zahlungsfrist-Prozessor berücksichtigt.
- Bestehende Anmeldungen werden weder nachträglich erinnert noch automatisch storniert oder freigegeben; der Prozessor arbeitet bei fehlender Policy-Konfiguration fail-closed.
- Die sieben bereits versendeten Letzterinnerungen können nicht zurückgerufen werden. Die betroffenen bestehenden Anmeldungen sind von der automatischen Freigabe ausgeschlossen; ihre fachlichen Anmeldungs-, Zahlungs-, Camp- und Kapazitätswerte werden nicht weiter verändert.
- Policy ab 20.07.2026, 15:15:34 Uhr MESZ produktiv aktiviert. Dry-Run und kontrollierter Echtlauf lieferten jeweils 0 Kandidaten, 0 Mails und 0 Freigaben; die anonymen Fingerabdrücke aller 166 bestehenden Anmeldungen und 6 Camps blieben über den Rollout identisch.

## 2026-07-20 — Git-Ausnahme und absolutes E-Mail-Verbot präzisiert

- Den bestehenden Remote `github.com/aixtraweb/talentexperte.de` als korrekten und einzigen erlaubten Berührungspunkt mit AIXTRA-WEB bestätigt; Fetch, Pull und Push sind zulässig.
- Festgelegt, dass diese Git-Ausnahme keinerlei AIXTRA-WEB-Freigabe für andere Dienste begründet.
- `kontakt@aixtra-web.de` als Absender, Alias, Reply-To, Weiterleitung, Signaturbestandteil und technischen Versandweg für TALENTEXPERTE ausdrücklich ausgeschlossen.

## 2026-07-20 — Zahlungsfrist produktiv aktiviert

### Produktionsstand

- Supabase-Projekt `feriencamps` in der Organisation `TALENTEXPERTE`, Stripe-Konto `FUSSBALLSCHULE TALENTEXPERTE` und die verifizierte Resend-Domain `talentexperte.de` vor dem Rollout bestätigt.
- Migrationen für Zahlungsfristen, sichere Platzfreigabe, `pg_cron`, Vault-Secrets und zwei kontrollierbare 15-Minuten-Jobs produktiv angewendet.
- Abhängige Edge Functions und statische Website mit vorherigem Hosting-Backup aktualisiert; produktive Sicherheits- und Webroot-Tests bestanden.
- Der erste Dry-Run meldete sieben fällige offene Elternzahlungen für das Sommercamp II ohne Stripe- oder Zuordnungskonflikt.
- Sieben eindeutige Letzterinnerungen erfolgreich über TALENTEXPERTE versendet; die Plätze bleiben bis 21.07.2026, 14:15 Uhr MESZ reserviert. Beim Rollout wurde kein Platz freigegeben.
- Zahlungsfrist-Prozessor und E-Mail-Outbox laufen geheimnisgeschützt alle 15 Minuten. Ein erneuter Dry-Run war idempotent und meldete keine weiteren Kandidaten; der erste automatische Doppellauf um 14:15 Uhr lieferte zweimal HTTP 200.

## 2026-07-19 — Verbindliche Zahlungsfrist und automatische Platzfreigabe vorbereitet

### Umsetzung

- Für neue Elternanmeldungen eine 72-Stunden-Zahlungsfrist und eine Letzterinnerung mit mindestens 24 Stunden Nachfrist als gemeinsame Datenbankregel ergänzt.
- `process-payment-deadlines` gleicht fällige Anmeldungen vor jeder Mail und Freigabe mit Stripe ab, stoppt bei API-/Zuordnungsfehlern und schließt Sponsor, Firma sowie begonnene Camps aus.
- Remindertext nennt Kind, Camp, Betrag sowie konkretes Datum/Uhrzeit und kommuniziert eindeutig die automatische Stornierung ohne weitere Nachricht.
- Outbox und atomare RPCs verhindern Doppelversand und stellen sicher, dass eine fehlgeschlagene Mail keine Freigabefrist startet.
- Anmeldung, Bestätigung, PDF, Zahlungsstart und Admin-Dashboard zeigen den Friststatus konsistent; alte Zahlungslinks prüfen vor Stripe den aktuellen Buchungsstatus.
- Bestehende offene Elternanmeldungen werden beim Rollout zuerst für die neue Letzterinnerung fällig und nicht ohne diese rückwirkend storniert.
- Ein geschützter Dry-Run liefert vor Aktivierung nur anonymisierte Kandidatenzahlen je Camp und führt weder Versand noch Datenbankänderungen oder Platzfreigaben aus.

### Rolloutgrenze

- Repository-Umsetzung ist vorbereitet. Produktiv sind Migration, Functions, ausschließlich TALENTEXPERTE zugeordnete Resend-/Stripe-/Supabase-Identitäten, `PAYMENT_DEADLINE_PROCESSOR_SECRET`, Zeitplan und kontrollierte Testfälle getrennt zu aktivieren. Es wurden keine Mails versendet und keine Plätze freigegeben.

## 2026-07-19 — Strikte Trennung von TALENTEXPERTE und AIXTRA-WEB festgelegt

### Dokumentation

- Die Betreiberentscheidung dokumentiert, TALENTEXPERTE auf Marken-, Konto-, Absender-, Connector-, Speicher-, Publishing-, Zahlungs-, Hosting- und Integrationsebene vollständig von AIXTRA-WEB zu trennen.
- Ein verbindliches Versand-Gate ergänzt: tatsächlichen Absender, Anzeigenamen, Reply-To, Signatur, Empfänger und sichtbare Testdarstellung unmittelbar vor jeder TALENTEXPERTE-Mail prüfen.
- AIXTRA-WEB-Konten dürfen nicht als Testweg, Fallback oder technisches Zwischenkonto für TALENTEXPERTE verwendet werden; allgemeine Versand-/Publish-Freigaben heben diese Regel nicht auf.
- Einen priorisierten Bestandsaudit für vorhandene AIXTRA-WEB-Verknüpfungen in E-Mail, GitHub, Testskripten und weiteren externen Diensten aufgenommen.

### Bekannte offene Punkte

- Der bestehende AIXTRA-WEB-Gmail-Connector und hart codierte AIXTRA-WEB-Testempfänger sind bis zu ihrer kontrollierten Ablösung für externe TALENTEXPERTE-Aktionen gesperrt. Der später ausdrücklich bestätigte Git-Remote ist davon ausgenommen.

## 2026-07-18 — Projektdokumentation konsolidiert

### Dokumentation

- Das gesamte Repository, alle vorhandenen Markdown-Dateien, produktiven Seiten, Styles, Skripte, Supabase-Funktionen und Migrationen sowie die Deployment-Allowlist wurden inventarisiert.
- `AGENTS.md`, `README.md` und `PROJEKT-HANDBUCH.md` wurden als kurze verbindliche Einstiegsebene ergänzt, ohne bestehende fachliche Regeln oder lokale Fremdänderungen zu verwerfen.
- Unter `docs/` wurden ausschließlich die für die komplexe Website-, Anmelde-, Zahlungs-, Admin-, SEO/GEO- und Integrationsarchitektur erforderlichen Fachdateien angelegt.
- Historische Audit-, Status-, Kampagnen- und Wochenplan-Dateien bleiben unverändert erhalten; ihre Gültigkeit, Widersprüche und empfohlene Behandlung sind in `docs/DOCUMENTATION-INVENTORY.md` dokumentiert.

### Bekannte offene Punkte

- Live-Stände von Campdaten, Sponsor-Rollout, Hosting-Headern, Social-API-Zugängen und Zahlungsabgleich wurden bei dieser Repository-Dokumentation nicht als bestätigt ausgegeben.
- Die Deployment-Allowlist veröffentlicht derzeit den gesamten Ordner `images/` mit Ausnahme von `images/social-input/`; darin liegen große Rohmedien und PSD-Dateien. Eine Einschränkung erfordert eine gesonderte, geprüfte Umsetzungsaufgabe.
- Geschäfts-, Datenschutz- und Camp-Ortsadressen sind im Bestand nicht vollständig konsistent und dürfen ohne fachliche/rechtliche Klärung nicht vereinheitlicht werden.

## 2026-07-13 — Bewertungsbereich repariert und live deployt

- Das nicht mehr initialisierende Elfsight-Bewertungswidget auf der Startseite wurde durch einen nativen, responsiven Bewertungsblock ersetzt. Dadurch bleiben die Bewertungen ohne externe Widget-Konfiguration sichtbar und für Suchmaschinen sowie Screenreader lesbar.
- Eingebunden sind drei öffentlich verifizierte Google-Rezensionen, die Gesamtbewertung von 5,0 Sternen bei 43 Rezensionen und ein Link zum Google-Unternehmensprofil.
- Desktop- und Mobilansicht geprüft: drei Spalten auf Desktop, eine Spalte auf Mobilgeräten; das alte Bewertungswidget ist nicht mehr im DOM vorhanden.
- Sicherheitsprüfungen `npm run test:security` und `npm run test:security:deployment` bestanden. Der rsync-Dry-Run enthielt ausschließlich `index.html` und `css/main.css`; keine Live-Dateien wurden gelöscht.
- Deployment mit `ci/deploy.sh` nach `/srv/www/medina-82/public/talentexperte`. Vor dem Upload wurde das Remote-Backup `/srv/www/medina-82/backups/talentexperte/backup_2026-07-13_22-09-13.tar.gz` erstellt.
- Live-Verifikation bestanden: lokale, ausgelieferte und serverseitige SHA-256-Prüfsummen von `index.html` und `css/main.css` stimmen überein; Startseite, Anmeldung, Impressum, Datenschutz, Sitemap, robots.txt und Stylesheet liefern HTTP 200.

## 2026-07-12 — Hotfix: Camp-Auswahl lud nicht mehr („Camps konnten nicht geladen werden")

Die RLS-Härtung aus `20260710090000` entzog `anon` den Lesezugriff auf `anmeldungen`/`firmen_anmeldungen`. Die öffentliche View `camp_verfuegbarkeit_public` lief aber mit `security_invoker=true` und zählt `freie_plaetze` über genau diese Tabellen → `permission denied` beim `select *` des Anmeldeformulars (Teilselektionen ohne `freie_plaetze` funktionierten weiter, daher fiel es erst im Formular auf). Fix: View auf Besitzerrechte umgestellt (`security_invoker=false`, Migration `20260712100000`) — sie liefert ausschließlich Camp-Metadaten und aggregierte Zahlen. Direkt in Prod angewendet und verifiziert; alle übrigen Views bleiben invoker-basiert und ohne anon-Zugriff.

## 2026-07-10 (Sitzung 3) — Gutschein-Prüfung automatisch, ohne Button

- **„Code prüfen"-Button entfernt** (`anmeldung.html` + CSS): Die Nummer wird automatisch im Hintergrund geprüft, sobald mind. 4 Zeichen eingegeben und ein Camp gewählt sind (debounced, 700 ms; auch bei Camp-/Namensänderung). Ohne Camp: neutraler Hinweis „Bitte wähle oben ein Camp aus …" statt Fehlermeldung.
- **Keine Pflichtfelder mehr für die Prüfung**: `validate_sponsor` verlangt serverseitig nur noch Nummer + Camp (Name/Geburtsdatum optional, nur für namensgebundene Berechtigungen relevant; Geburtsdatum wird als `null` toleriert).
- **Submit bleibt Sicherheitsnetz**: Vor dem Absenden wird ein eingegebener Code immer erneut geprüft; ein Code-Versuch fällt nie still in den Zahlweg.
- Fehlermeldungen vereinheitlicht („Diese Gutschein-Nummer wurde nicht gefunden …", „… bereits verwendet").

**Hinweis:** Bis `supabase functions deploy register --no-verify-jwt` ausgeführt ist, antwortet die alte Live-Function bei leeren Namensfeldern mit einem generischen Fehler — der Client zeigt dafür eine freundliche Fallback-Meldung. Nach Function-Deploy + Import ist der Ablauf vollständig.

## 2026-07-10 (Sitzung 2) — ÖF-Gutscheinliste angebunden

Der Verein hat die echte Gutscheinliste geliefert (`gutschein-nummern.ods`, 30 Nummern): Format `Talent <Camp-Startdatum TTMMJJJJ> <4 Ziffern>`, nur Nachnamen/Einrichtungsnamen (11 von 30 sind Einrichtungen wie Haus1/ZFSA/Maria im Tann), keine Geburtsdaten.

- **Prüfung ist jetzt code-gebunden statt namensgebunden**: `register`-Function expandiert Elterneingaben („1118" → `TALENT200720261118` anhand des gewählten Camps) und prüft zusätzlich zur Kindesnamen-Identität die Code-Identität (Berechtigungen aus `--code-only`-Importen). Einmal-Verwendung bleibt atomar garantiert.
- **Import-Skript**: neuer Modus `--code-only` (Namen optional, `child_name_normalized` = normalisierter Code, Platzhalter für Pflicht-Namensspalten, `import_mode` in Metadata). Self-Test erweitert.
- **`gutschein-nummern-import.csv`** aus der ODS generiert: 29 Berechtigungen (22× Sommercamp I, 7× Sommercamp II). **Konflikt:** `Talent 20072026 2061` doppelt vergeben (Bazaiba + Sheptytska) → nur Bazaiba in der CSV; Sheptytska braucht neue Nummer vom Verein.
- Formular-Platzhalter: „z. B. 1118 (die letzten 4 Ziffern genügen)".
- Deploy-/Git-Ausschlüsse für `*.ods` und `gutschein-nummern*` (Klartext-Codes dürfen nie auf Webserver/Git).
- Fehlertexte sprechen jetzt von „Gutschein-Nummer".

**Noch offen:** `supabase functions deploy register --no-verify-jwt`, dann Import mit `--code-only --apply` (Secrets erforderlich), Testfall laut Abnahme-Checkliste, ODS + CSV nach Import sicher verschieben/löschen.

## 2026-07-10 — ÖF-Gutschein-Feinschliff + Ostercamps als Vergangenheit

### Vereinsname korrigiert: „Öcher Fans for Kenger e.V." (ÖF)
Der Kooperationsverein heißt „Öcher Fans for Kenger e.V.", nicht „Öcher Kenger e.V.". Korrigiert in: Migration-Seed (`20260710090000`), neuer idempotenter Migration `20260710150000_rename_sponsor_partner_oef.sql` (greift auch, wenn der alte Seed schon angewendet wurde), `register`-Fehlertext, `send-missing-confirmations`-Fallback, `admin.html` (Filter-Button jetzt „🤝 ÖF / Sponsoring" + Fallback-Name), `SPONSORING-RUNBOOK.md`, `README.md`.

### Anmeldeformular: Gutschein-Panel klar erkennbar
Panel-Copy in `anmeldung.html` nennt jetzt explizit „Gutschein-Nummer" und den Verein: Kicker „Optional · Gutschein vom Verein / Förderpartner", Überschrift „Gutschein-Nummer vom Verein erhalten?", Label „Gutschein-Nummer / Vereinscode".

### Abgelaufene Camps im Formular + serverseitiger Schutz
- `loadCamps()` markiert Camps mit `datum_bis < heute` als „⏳ Abgelaufen · Vergangenheit" (sichtbar, aber deaktiviert, ans Listenende sortiert) — betrifft die in der DB noch `aktiv` stehenden Ostercamps.
- `register`-Function lehnt Buchungen für beendete Camps mit 409 ab (Datumsprüfung zusätzlich zum Status).
- JSON-LD: Ostercamp-Events auf `EventCompleted` + `SoldOut` gesetzt (`index.html` Ostercamp II, `anmeldung.html` beide).

### Deploy
Website via `ci/deploy.sh` deployt (Remote-Backup vorab). Neu: `SPONSORING-RUNBOOK.md` vom Deploy ausgeschlossen (internes Ops-Dokument). Live verifiziert: Gutschein-Panel, Ostercamp-Markierung, tokenbasierte `bestaetigung.html`, Admin-ÖF-Filter.

**Noch offen (braucht Supabase-CLI/Secrets):** `supabase functions deploy register --no-verify-jwt` (Datums-Guard + Fehlertext), Migration `20260710150000` anwenden (bzw. `update sponsoring_partners set name='Öcher Fans for Kenger e.V.' where slug='oecher-kenger';` im SQL-Editor), ÖF-Vereinsliste importieren (Runbook), ggf. `resend-signed-confirmation-links.mjs --scope=all_future` (Alt-Links aus E-Mails vor der RLS-Härtung sind bereits jetzt ungültig).

## 2026-04-11 — Offline-Queue-Audit + Saint-Gobain-Normalisierung

### Audit: Offline-Queue + Session-Refresh (`admin.html`)
Vollständige Prüfung nach Datenverlust-Sorge ("was, wenn ich mich erst Tage später am Mac einlogge?"). **Ergebnis: Mechanik ist robust, aber iPad-Queue ist gerätegebunden.**

- `doLogout()` (Zeile 200) löscht bewusst **nicht** `teilnahme_q` → Queue überlebt Logout
- `showDashboard()` (Zeile 201) flusht 1,5 s nach jedem Login/Reload → verspätete Syncs greifen automatisch
- `doRefreshToken()` (Zeile 962) schluckt Netzwerkfehler in `catch` → offline führt nicht zu Auto-Logout
- **Wichtig:** Daten, die auf dem iPad in `localStorage.teilnahme_q` liegen, erreichen den Server erst, wenn das iPad selbst wieder online geht. Der Mac kann iPad-Queue-Daten nicht abrufen.
- **Offene Lücken** (nicht kritisch, aber verbesserbar): kein `visibilitychange`-Flush; keine Warnung beim Tab-Schließen bei nicht-leerer Queue; iOS Safari kann localStorage unter Speicherdruck theoretisch purgen.

### Datenkorrektur: Saint-Gobain firma_name normalisiert
In `firmen_anmeldungen` lagen drei Schreibweisen nebeneinander: `"Firma"`, `"Compagnie de Saint-Gobain"`, `"Saint-Gobain Sekurit Deutschland GmbH"`. **7 Rows** (3 Kinder × mehrere Camp-Buchungen) auf einheitlich `"Saint-Gobain"` gesetzt — betrifft Anouar Hawali, Lukas Häuselmann, Gökay Yildiz.

### Gefunden: Verwaiste `teilnahme`-Rows in Ostercamp I
Diff `teilnahme=40` vs. `anmeldungen=36 + firmen_anmeldungen=2 = 38` → **2 Orphan-Rows**. Die zugehörigen Anmeldungen wurden via Dashboard-DELETE gelöscht, die `teilnahme`-Rows blieben zurück (keine FK-Kaskade). Konsequenz: Anwesenheits-Summen im Dashboard können um gelöschte Kinder abweichen, und gelöschte Anmeldungen sind nicht mehr rekonstruierbar. **Neue Regel: stornieren statt löschen** — siehe `RUNBOOK.md` §7d.

## 2026-03-31 (Sitzung 2)

### Admin-Dashboard: Offline-Queue + Session Auto-Refresh (`admin.html`)

**Problem:** Trainerdaten (Sprint/Torschuss/Dribbling, Anwesenheit), die auf dem iPad während des Camps eingetragen wurden, gingen verloren — weil entweder die WLAN-Verbindung fehlte oder die Supabase-Session abgelaufen war (401 → automatischer Logout).

**Lösung — Offline Write Queue:**
- Jede Änderung (Checkbox, Metrik) wird **zuerst in `localStorage` persistiert** (`teilnahme_q`) bevor der Server kontaktiert wird
- Bei fehlender Verbindung (`navigator.onLine === false`) bleibt der Eintrag in der Queue, das UI reagiert normal (optimistisches Update)
- `window.addEventListener('online', flushQueue)` — sobald WLAN zurückkommt, werden alle ausstehenden Writes automatisch an Supabase gesendet
- Mehrere Offline-Änderungen am selben Kind werden gemergt (letzter Wert gewinnt pro Feld)
- Beim nächsten Seitenaufruf / Login wird die Queue sofort geflusht (`setTimeout(flushQueue, 1500)` in `showDashboard`)
- `loadTeilnahme()` legt Queue-Daten über DB-Daten (lokal ist immer neuer als der letzte DB-Stand)

**Lösung — Session Auto-Refresh:**
- Token-Ablaufzeit (`expires_in`) wird bei Login in `localStorage` gespeichert
- `doRefreshToken()` erneuert den Token per `grant_type=refresh_token`
- `setInterval` ruft Refresh automatisch alle **50 Minuten** auf (Token läuft nach 1h ab)
- Bei einem 401-Fehler im Upsert: einmaliger Refresh-Versuch + Retry — kein sofortiger Logout mehr
- `ensureFreshToken()` prüft vor jedem Upsert ob der Token < 2 Min vor Ablauf steht

**Lösung — Sync-Indikator:**
- Neuer `<span id="syncIndicator">` neben dem Aktualisieren-Button im Anwesenheits-Tab
- **✓ Gespeichert** (grün) — alle Daten in Supabase
- **⏳ N ausstehend** (gelb, pulsierend) — Offline-Queue nicht leer

**Multi-Device-Sicherheit (iPad + Office gleichzeitig):**
- Jedes Feld (Sprint, Torschuss, Dribbling) wird einzeln gesendet — überschreibt nie Felder anderer Geräte
- `Prefer: resolution=merge-duplicates` auf PostgREST-Ebene stellt sicher, dass nur die tatsächlich gesendeten Spalten aktualisiert werden

## 2026-03-31

### Admin-Dashboard: Anwesenheit in Anmeldungen-Tab integriert (`admin.html`, `css/admin.css`)
- **Anwesenheits-Checkboxen direkt in der Haupttabelle**: Wenn ein Camp im Filter ausgewählt ist, erscheinen die Tages-Spalten (Mo, Di, …) direkt in der Anmeldungs-Tabelle — kein Tab-Wechsel mehr nötig
- **Camp-Spalte auto-ausblendet**: Bei aktivem Camp-Filter wird die Camp-Spalte automatisch ausgeblendet (kein Informationsgewinn, da Camp bekannt)
- **Neue Spaltenreihenfolge**: Kind → Alter → Status → [Anwesenheits-Tage] → Aktionen → Eltern → E-Mail → Telefon → Betrag → Datum
- **Standard-Sortierung**: Vorname aufsteigend (vorher: Datum absteigend); Kind-Sortierung nutzt jetzt Vorname statt Nachname
- **Dynamischer Tabellenkopf**: `<thead>` wird per JS generiert — Spaltenanzahl passt sich je nach Camp-Auswahl an
- **`toggleAnwesenheitMain()`**: Neue Funktion für Anwesenheitsklicks in der Haupttabelle (nimmt `campId` als Parameter statt globale Variable)
- **Anwesenheit lädt automatisch**: `filterTable()` lädt `teilnahme`-Daten wenn Camp-Filter gesetzt wird; `loadAll()` aktualisiert Cache bei Reload

### PayPal CSV Backfill-Script (`scripts/paypal-backfill-sync.mjs`)
- Neues Script zum Abgleich von PayPal-Zahlungen gegen offene Supabase-Anmeldungen
- Matching per E-Mail (primär) + Nachname (Fallback für abweichende PayPal-E-Mails)
- Dry-Run-Modus (Standard) zeigt Treffer ohne Änderungen; `--apply` führt Updates durch
- Liest `.env` aus `steuerberater/` automatisch ein
- Felder: `zahlungsstatus=bezahlt`, `zahlung_am` (PayPal-Datum), `stripe_payment_id` (PayPal-TX-ID)

### Manuelle Zahlungskorrekturen (6 Anmeldungen via PayPal CSV abgeglichen)
- Laurens Derks, Jonah Schmittkamp, Nicolas Schmittkamp, Benjamin Sun, Tim Sun, Haval Mohamad per direktem Supabase-PATCH auf `bezahlt` gesetzt

## 2026-03-29 (Sitzung 2)

### Admin-Dashboard: Anwesenheit & Leistungsdaten (`admin.html`, `css/admin.css`)
- **Neuer Tab "📅 Anwesenheit"**: Dritter Tab neben Camps und Anmeldungen
- **Camp-Auswahl**: Dropdown lädt alle Camps inkl. Datumsbereich
- **Anwesenheitsliste**: Zeigt alle Kinder des Camps (privat + Saint-Gobain + ÖF), sortiert nach Vorname
- **Tages-Checkboxen**: Spalten automatisch aus `datum_von`/`datum_bis` generiert; Klick speichert sofort per Upsert in Supabase (`teilnahme`-Tabelle, JSONB-Feld `anwesenheit`)
- **Leistungsspalten**: Sprint (s), Torschuss, Dribbling (s) als Zahleneingabe; speichert on blur
- **Tageszusammenfassung**: Anzeige wieviele Kinder pro Tag anwesend waren (z.B. `8/12`)
- **Timezone-Fix**: `getCampDays()` nutzt lokale Datumsformatierung statt `toISOString()` (verhinderte Off-by-one-Tag bei UTC+2)
- **Neue Supabase-Tabelle `teilnahme`**: `referenz_id` + `quelle` + `camp_id` + `anwesenheit` (jsonb) + `sprint` + `torschuss` + `dribbling`; unique auf `(referenz_id, camp_id)`

## 2026-03-29

### Admin-Dashboard: Manuelle Anmeldung & Datenbearbeitung (`admin.html`, `css/admin.css`)
- **Manuell erfassen**: Neues Modal (➕-Button) zum Eingeben von Kindern, die über andere Kanäle (Telefon, Vor Ort, E-Mail) angemeldet wurden — alle Felder inkl. Camp-Auswahl, Betrag-Autofill, Zahlungsstatus direkt setzbar
- **Anmeldetyp**: Dropdown „Privat" / „ÖF (Förderverein)" im Erfassungsformular
- **Daten bearbeiten**: ✏️-Button in Tabellenzeile und Detail-Panel öffnet Edit-Modal mit vorausgefüllten Feldern; speichert per PATCH
- **`apiPost`**: Neue Hilfsfunktion mit `Prefer: return=minimal` und echtem Fehlertext im Toast

### Admin-Dashboard: Zahlungsstatus & UX (`admin.html`, `css/admin.css`)
- **Zahlungsstatus manuell setzen**: Dropdown im Detail-Panel (Offen / Bezahlt Banküberweisung / Bezahlt Barzahlung / Storniert / Erstattet) — funktioniert von jedem Ausgangsstatus
- **Barzahlung**: Als eigene Option in Detail-Panel und Erfassungsformular; DB-Wert bleibt `bezahlt`
- **„→ Bezahlt"-Button**: Von „✓ Bezahlt" umbenannt, Farbe gelb wie OFFEN-Badge — kein visueller Widerspruch mehr
- **E-Mail-Farbe**: Grau wie Telefonnummern (nicht mehr rot)
- **Spalten-Toggle**: Buttons „👤 Eltern" und „💶 Betrag" blenden Spalten ein/aus; standardmäßig ausgeblendet

### Admin-Dashboard: Saint-Gobain & ÖF-Typ (`admin.html`, `css/admin.css`)
- **„Mitarbeiter" → „Saint-Gobain"**: Filterbutton und Badge umbenannt; Badge-Farbe lila (`.status-sg`)
- **ÖF (Förderverein)**: Neuer Anmeldungstyp mit türkisem Badge (`.status-oef`), eigenem Filterbutton; Betrag 0, Status automatisch „bezahlt"; Typ-Marker `[TYP:ÖF]` wird in `notizen` gespeichert und in `normalize()` erkannt — keine DB-Schema-Änderung nötig
- **Stats-Zeile**: Zeigt Saint-Gobain- und ÖF-Anzahl separat an

### Deploy & Infrastruktur
- **Permissions-Fix**: Lokale Datei-Permissions auf `644` gesetzt; verhindert 403-Fehler nach rsync-Deploy

## 2026-03-25

### Stripe-Zahlungssync (Backfill)
- Stripe-Backfill über Browser-JS ausgeführt: 25 Anmeldungen von `offen` auf `bezahlt` gesetzt
- Matching-Logik: E-Mail + Betrag + Zeitfenster (24h vor bis 60 Tage nach Anmeldung)
- Ergebnis: 35 bezahlt / 24 offen, 5.215 € Umsatz (vorher: 10 bezahlt / 48 offen)
- Verbleibende 24 offene: entweder tatsächlich unbezahlt oder E-Mail-/Betrags-Mismatch zwischen Stripe und Supabase

### Admin-Dashboard: Bulk-Aktionen (`admin.html`, `css/admin.css`)
- **Checkbox-Auswahl**: Einzelne oder alle Anmeldungen per Checkbox markieren
- **Bulk-Leiste**: Erscheint bei Auswahl mit Aktionen: Bezahlt setzen, Stornieren, Zahlungserinnerung, Löschen, Auswahl aufheben
- **Bulk-Status**: Mehrere Anmeldungen gleichzeitig auf bezahlt/storniert setzen
- **Bulk-Löschen**: Mehrere Einträge mit Sicherheitsabfrage gleichzeitig löschen
- **Zahlungserinnerung**: Per Resend Edge Function (primär) oder mailto-Fallback (wenn Server nicht erreichbar)
- **📨 Badge**: Zeigt an, wenn eine Erinnerung bereits versendet wurde (mit Datum im Tooltip)
- Feld `erinnerung_gesendet_am` in der Detailansicht ergänzt

### Admin-Dashboard: UI-Optimierung (`css/admin.css`)
- **Link-Farben**: Kein Browser-Blau mehr. E-Mail-Links rot (Theme-konform), Telefon grau mit Hover-Effekt
- **Datums-Spalte**: `min-width:130px` + Tabular-Nums, Format TT.MM.JJ HH:MM — wird nicht mehr abgeschnitten
- **Betrag-Spalte**: Rechtsbündig mit Tabular-Nums für saubere Ausrichtung
- **Bulk-Bar**: Größere Buttons, Gradient-Hintergrund, animierter Pulse-Dot, Hover-Lift mit Shadow
- **Action-Buttons**: Größer, mit Hover-Lift-Effekt, doppeltes `class`-Attribut gefixt
- **E-Mail-Spalte**: max-width mit Ellipsis bei langen Adressen

### Resend E-Mail-Integration (NEU)
- `supabase/functions/send-reminder/index.ts`: Supabase Edge Function für Zahlungserinnerungen per Resend API
- Personalisierte HTML-E-Mails mit TALENTEXPERTE-Branding (roter Header, Pay-Button mit Stripe-Link)
- Absender: `TALENTEXPERTE Fußballschule <kontakt@talentexperte.de>`
- DNS-Einträge für Domain-Verifizierung erstellt: DKIM, SPF (MX + TXT), DMARC
- `dns-eintraege-resend.txt`: Fertige Vorlage für den Hosting-Provider

### Stripe-Backfill-Script (NEU)
- `scripts/stripe-backfill-sync.mjs`: Node.js-Script zum Abgleich von Stripe-Zahlungen gegen Supabase
- Dry-Run-Modus (Default) + `--apply` für echte Updates
- Matching per E-Mail + Betrag + Zeitfenster

### Dokumentation
- `RUNBOOK.md`: Backfill-Anleitung und Verweis auf `STRIPE-SUPABASE-STATUS.md` ergänzt
- `STRIPE-SUPABASE-STATUS.md`: Neues Statusdokument für Stripe/Supabase/Webhook-Probleme

## 2026-03-19

### UI-Fixes (index.html, css/main.css)
- **Photo Strip mobil:** Bildgröße 140×94px → 200×133px, Animationsdauer 18s → 24s, Gap 6px → 8px
- **Hero-Video-Overlay mobil:** Opacity-Werte von `.5/.85/.95` auf `.3/.62/.78` reduziert — Video ist deutlich besser sichtbar
- **Galerie Lightbox deaktiviert:** Kein Vergrößern von Bildern per Klick; Zoom-Icon, Hover-Dunkeleffekt und Click-Handler entfernt; `cursor:default`

### Deploy-Sicherheit (ci/deploy.sh)
- `steuerberater/`, `.claude/`, `.agents/`, `.agent/`, `.orchids/`, `node_modules/`, `*.bak`, `*.bak2` von rsync-Auslieferung ausgeschlossen
- Verhindert versehentliches Deployment von Stripe-Belegen, API-Keys und internen Werkzeugordnern
- Hotfix: `steuerberater/` nach versehentlichem erstem Deployment manuell vom Server entfernt (`ssh rm -rf`)

### Steuerberater / Stripe-Belegarchiv

- `steuerberater/stripe-sync.js` — wiederverwendbares Node.js-Script für den monatlichen Stripe-Datenexport
  - Lädt Charges + Balance Transactions für einen beliebigen Monat oder Datumsbereich
  - Erstellt pro Monat: `stripe-zahlungen-YYYY-MM.csv`, `stripe-kontoauszug-YYYY-MM.csv`, `ZUSAMMENFASSUNG-YYYY-MM.txt`, Einzelbelege als JSON
  - Aufruf: `node stripe-sync.js` (Vormonat), `node stripe-sync.js 2025-06` (einzelner Monat), `node stripe-sync.js 2024-01 2024-12` (Bereich)
- `steuerberater/.env` — STRIPE_SK (Secret Key, gitignored)
- Historische Daten vollständig exportiert (Aug 2023 – März 2026): 289 Zahlungen, 33.725,00 € Bruttoumsatz, 674,50 € Stripe-Gebühren (als Betriebsausgaben absetzbar)
- Crontab-Eintrag gesetzt: läuft am **1. jeden Monats um 02:07 Uhr**, lädt automatisch den Vormonat
  - Log: `~/Library/Logs/stripe-sync.log`
- `.gitignore` ergänzt: `steuerberater/` ausgeschlossen (keine Belege im Repo)

## 2026-03-05

### Bestätigung / PDF-Workflow (Eltern-Kommunikation)
- **Kritischer Bugfix:** `bestaetigung.html` war abgebrochen (Zeile 384, `doc.save()` fehlte) → komplette Neuerstellung, PDF-Download jetzt funktionsfähig.
- `ci/logo.png` in beide PDFs (vor und nach Zahlung) integriert.
- Deutsche Umlaute (ä, ö, ü, ß) in PDFs korrekt dargestellt (ISO-8859-1 Encoding-Helper).
- **Auto-PDF beim Stripe-Klick:** Wenn Eltern auf „Jetzt bezahlen" klicken, wird das PDF automatisch gespeichert, danach Weiterleitung zu Stripe.
- Pre-Payment-PDF ergänzt: Eltern können Anmeldedaten bereits vor der Zahlung herunterladen (gelber Statusbalken „ZAHLUNG AUSSTEHEND").
- Buchungsnummer wird im Success-Overlay von `anmeldung.html` prominent angezeigt.
- Buchungsnummer-Lookup auf `bestaetigung.html`: Wenn localStorage leer (anderes Gerät / Browser), kann die Bestätigung per vollständiger UUID erneut abgerufen werden.
- Backups angelegt: `anmeldung.html.bak`, `bestaetigung.html.bak`.

### Google Kontakte Sync (`code.gs`)
- Kontakt-Format geändert: **Kind als Name**, **Elternteil als Unternehmen** (vorher: Elternteil als Name).
- Eingehende Anrufe zeigen jetzt Kindname + Elternname im Unternehmsfeld.
- `fullResync()`-Funktion ergänzt: löscht alle TALENTEXPERTE-Kontakte, setzt Synced-Spalte zurück, liest alle Zeilen neu ein.
- `deleteAllTalentexperteContacts()`: Stapelweises Löschen per People API (max. 500 pro Request).
- `resetSyncedColumn()`: Setzt alle „JA"-Einträge auf leer für erneuten Sync-Durchlauf.

## 2026-02-12

### Anmeldung / Firmenprozess
- `firmen-anmeldung.html` an Live-Schema von `firmen_anmeldungen` angepasst.
- Insert-Flow stabilisiert (inkl. kompatibler Feldzuordnung).
- Firmenanmeldungen werden als nicht-zahlungspflichtig behandelt.

### Bestätigung / PDF
- `bestaetigung-firma.html` auf kurze, klare Bestätigung reduziert.
- Professionelle PDF-Ausgabe ergänzt:
  - Logo aus `ci/logo.png`
  - strukturierte Footer-Angaben (Kontakt + Trainingsadresse)
- FAQ-Download für Mitarbeiter ergänzt: `/pdf/faq-camps-mitarbeiter.pdf`
- FAQ-Download für normale Anmeldungen ergänzt: `/pdf/faq-camps.pdf`

### Admin-Dashboard
- Datenzusammenführung aus Supabase-Quellen robuster gemacht.
- Statistik-Karten für `Bezahlt`, `Offen`, `Umsatz` mit Fokus auf zahlungspflichtige Privat-Anmeldungen.
- Mitarbeiter-Filter (`👔 Mitarbeiter`) ergänzt.
- Offen-Schnellfilter über Stat-Karte verbessert.
- **Löschfunktion** ergänzt (`🗑`), inkl. Sicherheitsabfrage und Reload-Verifikation.

### Betrieb / Debugging
- SQL-Troubleshooting für ENUM-Feld `zahlungsstatus` dokumentiert.
- Hinweise zu RLS-Policies für `DELETE` ergänzt.
