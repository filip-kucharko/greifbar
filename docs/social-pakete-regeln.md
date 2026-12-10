# Greifbar Social-Pakete – Regeln

Stand: 10. Dezember 2026 (Varianten reihum, Markieren nur mit Nennung im Text)

Das Morgen-Briefing (Mo–Fr) erstellt für jeden neu veröffentlichten Artikel ein Social-Paket: Instagram-Karussell (4 Bilder), Instagram-Story, LinkedIn-Text, Instagram-Caption, Alt-Text. Filip öffnet das Briefing am Handy, speichert die Bilder, kopiert die Texte und plant die Posts selbst ein. Claude postet nie selbst.

Strategie-Dokument: https://claude.ai/artifact/Y6BDk3iWvbdH8xxNNhkzb2

## 1. Welche Artikel

- Repo `filip-kucharko/greifbar` (Schreibzugriff), Artikel in `src/content/artikel/*.md`.
- Ein Paket bekommt jeder Artikel mit `entwurf: false`, `datum` ab 2026-12-01 und **ohne** Ordner `public/social/<slug>/`. (`<slug>` = Dateiname ohne `.md`.) Ältere Artikel bekommen kein Paket.
- Nur Fakten aus dem veröffentlichten Artikel (Titel, Lead, Text, Einordnung). Nichts dazurecherchieren, nichts dazuerfinden.

## 2. Texte

Die Schreibregeln der Artikel gelten auch hier (sachlich, keine Superlative, keine Emojis außer „→“, „soll/geplant“ bleibt so, nichts behaupten, was nicht im Artikel steht). Greifbar spricht neutral, nicht als „wir“ oder „ich“.

**LinkedIn (Greifbar-Seite)**
- Zeile 1: die Nachricht in einem Satz (nah am Lead).
- 3–4 Eckdaten als Zeilen mit „→ “, klein beginnend.
- „Warum das wichtig ist: “ + 1–3 Sätze **wörtlich aus Filips Einordnung** (nicht umformulieren).
- „Ganzer Artikel: https://greifbar.eu/artikel/<slug>/“
- 3 Hashtags: #Robotik + Rubrik + Land.

**Instagram-Caption**
- 2–3 Sätze, endet mit „Mehr auf greifbar.eu (Link in der Bio).“
- Wenn ein Foto verwendet wird: Leerzeile, dann „Foto: <bildQuelle aus dem Artikel>“.
- Leerzeile, dann 3–5 Hashtags.

**Hashtags (feste Liste)**
- immer: #Robotik
- Rubrik: Industrie → #Industrie40 · Logistik → #Logistik · Medizin → #Medizintechnik · Mobilität → #AutonomesFahren · Forschung → #Forschung · Startups & Kapital → #Startups
- Land: #Österreich, #Deutschland, #Schweiz
- auf Instagram zusätzlich bis zu 2 passende (z. B. Firmenname, #KI)

**Markieren und Standort**
- `markieren`: die Firmen/Institutionen, um die es geht (höchstens 3), als Namen. **Jede Firma in `markieren` muss im jeweiligen Post-Text (LinkedIn-Text bzw. Caption) namentlich vorkommen** – auf LinkedIn kann man nur im Text markieren. Kommt eine Firma nur im Artikel vor, sie im Text an passender Stelle nennen (z. B. „ein Transportfahrzeug (MP2000 von PUDU Robotics)“) oder aus `markieren` streichen. Einen Instagram-Handle nur angeben, wenn er auf der offiziellen Website der Firma verlinkt ist; sonst nur den Namen.
- Vorsicht bei Verwechslungen (z. B. EMAG Maschinenbau ≠ eMAG Online-Händler).
- `standort` (Instagram): Ort der Meldung, wenn eindeutig (z. B. Salach, Zermatt), sonst leer.

**Alt-Text:** beschreibt das Foto in einem Satz + „Text: <Schlagzeile ohne Sternchen>“. Ohne Foto: „Grafik in Navy-Blau mit dem Text: <Schlagzeile>“.

## 3. Folien-Design (seit 4.12.2026, Vorbild: traded)

Aufbau des Karussells:
1. **Titel:** Artikelfoto oben, weiße Pillen mit den Firmen, darunter Rubrik · Land, Schlagzeile mit einem hellblau hervorgehobenen Schlüsselwort, Unterzeile, „Wischen →“.
2. **Einordnung:** Kicker, optional kurzer Satz oben links, Bildausschnitt im Kreis, eine große Kernaussage, 1–2 Sätze Erklärung.
3. **Drei Punkte:** Kicker, Überschrift, 3 nummerierte Kästen (fett + kleine Erklärung). Gut für „So funktioniert es“, „Die Fakten“, „Was geplant ist“.
4. **Zahlen:** bis zu zwei große Zahlen aus dem Artikel mit Erklärung, darunter „Ganzer Artikel auf greifbar.eu – Link in der Bio“. Ohne Zahlen im Artikel `folie4` weglassen (dann kommt ein Standardtext).
**Drei Varianten**, die sich automatisch abwechseln: `nacht` (dunkel, Foto oben mit Verlauf), `hell` (cremefarben, Foto als Karte, Schrift navy), `vollbild` (Foto über die ganze Titelfolie, Schlüsselwort als Textmarker, Fotostreifen auf Folie 2). Das Skript wählt reihum (immer die Variante nach der des zuletzt erstellten Pakets) und schreibt `post.variante` ins Paket. **`variante` nie selbst setzen und kein altes Paket als Vorlage samt `variante`/`varianteZugeteilt`/`erstellt` kopieren.** Nur wenn Filip ausdrücklich eine bestimmte Variante will: `variante` plus `"varianteFest": true`. Bei `hell` besonders auf Lesbarkeit achten.

Story = Titelfolie im Hochformat, unten Platz für den Link-Sticker. Keine Quiz- oder Umfrage-Sticker vorschlagen (Filip will das erst bei mehr Followern).

Inhalt in `paket.json` unter `post` (zusätzlich zu den Textfeldern) und `land`:

```json
"land": "Schweiz",
"post": {
  "pillen": ["sereact", "MS Direct", "BESTSECRET"],
  "schlagzeile": "Roboter übernehmen *Mode-Retouren* in St. Gallen",
  "unterzeile": "KI-gesteuerte Zweiarm-Roboter prüfen, falten und sortieren zurückgeschickte Kleidung – im Live-Betrieb.",
  "foto": "/bilder/<Dateiname aus bild: im Artikel>",
  "fotoPos": "center",
  "fotoQuelle": "Sereact",
  "fotoStatus": "Pressefoto, keine Nutzungsbedingungen angegeben – vor dem Posten bei press@… nachfragen",
  "folie2": {"kicker": "Warum das schwierig ist", "oben": "Beim Lagern sind Roboter schon weit.\n*Bei Retouren nicht.*", "aussage": "Retouren gelten als *besonders schwer* zu automatisieren.", "text": "Jedes Teil ist anders, weich und oft zerknittert."},
  "folie3": {"kicker": "So lernen die Roboter", "titel": "Die Stationen bilden eine *Datenfarm*", "punkte": [{"t": "Jede echte Retoure liefert Daten", "d": "Die KI-Software Cortex lernt laufend daraus."}, {"t": "…", "d": "…"}, {"t": "…", "d": "…"}]},
  "folie4": {"kicker": "Der Plan", "zahl": "25", "zahlText": "Stationen sind geplant – St. Gallen ist die erste Stufe.", "zahl2": "116 Mio.", "zahl2Einheit": "US-Dollar", "zahl2Text": "hat Sereact zuletzt in einer Series-B-Runde eingesammelt."}
}
```

Vollständiges Beispiel: `public/social/roboter-falten-retouren-stuttgarter-startup-sereact-startet-live-betrieb-in-st-g/paket.json` im Repo.

Regeln für die Folientexte:
- `*Wort*` = hellblaue Hervorhebung. Pro Text höchstens eine Hervorhebung, das wichtigste Wort (nicht ein ganzer Satz). `\n` = Zeilenumbruch.
- `schlagzeile`: höchstens ca. 60 Zeichen, aktiv, ohne Doppelpunkt-Konstruktion. Darf vom Artikeltitel abweichen, aber nichts behaupten, was nicht im Artikel steht.
- `unterzeile`: höchstens ca. 110 Zeichen.
- `pillen`: 1–3 Firmen/Institutionen, Schreibweise wie die Firma selbst (z. B. „sereact“, „BESTSECRET“, „ETH Zürich“).
- `folie2.aussage` und `folie2.text` sinngemäß aus Filips Einordnung; Kernaussagen nicht zuspitzen. Ist die Einordnung kurz, `aussage` weglassen und `text` wörtlich aus der Einordnung nehmen.
- `folie3.punkte`: genau 3, `t` höchstens ca. 40 Zeichen, `d` höchstens ca. 70 Zeichen.
- `folie4`: nur Zahlen, die so im Artikel stehen. „soll/geplant“ beibehalten.
- **Foto:** das Artikelbild (`bild:` im Front-Matter). `fotoQuelle` = `bildQuelle` des Artikels. `fotoPos` so wählen, dass das Motiv im oberen Teil sichtbar ist (z. B. „40% center“). Ist das Artikelbild eine Grafik/Illustration (z. B. `/bilder/*.svg`) oder ein Stockfoto ohne Bezug, `foto` leer lassen – dann gibt es eine Titelfolie ohne Foto.
- **Bildrechte:** Prüfe in der Primärquelle des Artikels (Pressemitteilung/Pressebereich), ob Nutzungsbedingungen für die Bilder angegeben sind. Ergebnis kurz in `fotoStatus`: „freigegeben für redaktionelle Nutzung inkl. Social Media“ / „nur redaktionell, Social Media nicht erwähnt – nachfragen bei <Pressekontakt>“ / „keine Bedingungen angegeben – nachfragen bei <Pressekontakt>“. Unsplash/Pexels: „frei (Unsplash-Lizenz)“.

## 4. Zeiten

- Standard: **12:00** am Tag des Briefings.
- Mehrere neue Artikel: der erste heute 12:00, der nächste am nächsten Werktag 12:00 usw. (höchstens 1 Post pro Kanal und Tag). Instagram und LinkedIn bekommen dieselbe Zeit.
- Format `JJJJ-MM-TTT12:00`.

## 5. Bilder erzeugen

Im geklonten Repo `greifbar`:

```
npm ci
python3 -c "import playwright, PIL" || pip install --break-system-packages playwright pillow
# nur falls weder google-chrome noch chromium vorhanden: python3 -m playwright install chromium
python3 scripts/social/render.py public/social/<slug>/paket.json
```

- `paket.json` (vorher anlegen): `slug, rubrik, land, titel, post` plus `linkedin{text,markieren,termin}`, `instagram{caption,alt,markieren,standort,termin}`, `story{link,stickerText:"Zum Artikel"}`. Die alten Felder `fakten`, `hinweis`, `warum` sind nicht mehr nötig.
- Ergebnis: `1.jpg`–`4.jpg`, `story.jpg`. **Alle vier Folien** mit dem Read-Tool ansehen: kein Text abgeschnitten, nichts überlappt, Schlagzeile höchstens 4 Zeilen, Motiv im Foto sichtbar. Gibt das Skript „WARNUNG: Schrift nicht geladen“ aus oder sieht die Schrift nach Times aus, `npm ci` wiederholen. Sonst Texte kürzen oder `fotoPos` ändern und neu erzeugen.
- Commit „Social-Paket: <slug> (Briefing <Datum>)“, Push auf `main`, mit `gh run list` prüfen, dass „Veröffentlichen“ durchläuft. Bilder sind dann unter `https://greifbar.eu/social/<slug>/` online.
- Story-Link: `https://greifbar.eu/artikel/<slug>/?ref=instagram`

## 6. Ins Briefing schreiben

Feld `social` im Dokument `briefings/<heute>` (Liste, ein Eintrag pro Artikel):

```json
{
  "slug": "…",
  "titel": "…",
  "rubrik": "Forschung",
  "artikelUrl": "https://greifbar.eu/artikel/<slug>/",
  "bilderBasis": "https://greifbar.eu/social/<slug>/",
  "bilder": ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "story.jpg"],
  "linkedin": {"text": "…", "markieren": ["…"], "termin": "2026-12-02T12:00"},
  "instagram": {"caption": "…", "alt": "…", "markieren": ["…"], "standort": "…", "termin": "2026-12-02T12:00"},
  "story": {"link": "https://greifbar.eu/artikel/<slug>/?ref=instagram", "stickerText": "Zum Artikel"},
  "hinweis": "Bild: <fotoStatus>"
}
```

Die Seite zeigt `social` als Block „Social-Pakete“ unter dem Postfach, mit Knöpfen zum Öffnen der Bilder und zum Kopieren der Texte. Kein neuer Artikel: `social` weglassen.

Schlägt etwas fehl (Repo, Bilder, Deploy): Texte trotzdem ins Briefing schreiben, `bilder` leer lassen und den Fehler in `hinweis` nennen. In der Push-Nachricht erwähnen.

## 7. Wochenrückblick

Gleiches Design für Folie 2–4; Folie 1 und Story bleiben das Kartenmotiv (Felder `nr`, `zeitraum`). `post.schlagzeile` trotzdem setzen (wird für Alt-Text gebraucht), `foto` leer. Folie 2: die wichtigste Meldung der Woche, Folie 3: drei weitere Meldungen als Punkte, Folie 4: eine Zahl der Woche, falls vorhanden.
