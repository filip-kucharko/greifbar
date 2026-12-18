# Greifbar – Robotik aus dem DACH-Raum

Statische Nachrichtenseite (Astro) mit Redaktionsoberfläche (Sveltia CMS).
Kosten: 0 € Hosting (GitHub Pages) + Domain (ca. 10–15 € / Jahr).

## Aufbau

| Ordner / Datei | Inhalt |
|---|---|
| `src/content/artikel/` | Alle Artikel als Markdown-Dateien |
| `public/bilder/` | Alle Bilder |
| `src/rubriken.ts` | Liste der Rubriken |
| `src/styles/global.css` | Das gesamte Design |
| `public/admin/config.yml` | Felder der Redaktionsoberfläche |

Die Artikel mit `muster: true` sind Musterartikel. Vor dem Start löschen.

## Einmalige Einrichtung

1. **GitHub-Konto** anlegen (falls noch keines) und ein neues Repository `greifbar` erstellen.
2. Diesen Ordner hochladen:
   ```
   git init && git add . && git commit -m "Erste Version"
   git branch -M main
   git remote add origin https://github.com/DEIN-NAME/greifbar.git
   git push -u origin main
   ```
3. Im Repo: **Settings → Pages → Source: GitHub Actions**. Nach ca. 2 Minuten ist die Seite online.
4. In `public/admin/config.yml` bei `repo:` deinen GitHub-Namen eintragen.
5. **Domain verbinden** (greifbar.eu, bei United Domains): Im DNS-Bereich der Domain diese Einträge anlegen:
   | Typ | Name | Wert |
   |---|---|---|
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | CNAME | www | DEIN-GITHUB-NAME.github.io |
   Danach auf GitHub unter Settings → Pages → Custom domain `greifbar.eu` eintragen und „Enforce HTTPS“ anhaken (kann bis zu 24 h dauern).
6. Impressum (`src/pages/impressum.astro`) und Kontaktadresse (`src/pages/ueber.astro`) ausfüllen.

## Artikel schreiben

1. `https://DEINE-DOMAIN/admin/` öffnen.
2. **Sign in with Token** wählen. Beim ersten Mal führt dich die Seite durch das Erstellen eines GitHub-Tokens
   (Fine-grained Token, nur für das Repo `greifbar`, Berechtigung *Contents: Read and write*).
3. **Neuer Artikel** → Titel, Lead, Rubrik, Bild + Bildquelle, Text, Einordnung, Quellen ausfüllen → **Speichern**.
4. Nach ca. 2 Minuten ist der Artikel online.

Tipp: „Entwurf“ anhaken, solange ein Artikel nicht fertig ist. Entwürfe erscheinen nicht auf der Seite.

## Lokal testen (optional)

```
npm install
npm run dev     # → http://localhost:4321
```

## Social-Pakete

Für jeden neuen Artikel legt das Morgen-Briefing `public/social/<slug>/paket.json` an
(Texte für LinkedIn und Instagram, Folientexte) und erzeugt daraus die Bilder:

```
npm ci
pip install playwright   # falls nötig; nutzt google-chrome/chromium, sonst: python3 -m playwright install chromium
python3 scripts/social/render.py public/social/<slug>/paket.json
```

Ergebnis: `1.jpg`–`4.jpg` (Instagram-Karussell, 1080 × 1350) und `story.jpg` (1080 × 1920),
online unter `https://greifbar.eu/social/<slug>/`.

Design seit 4.12.2026: Foto mit Firmen-Pillen und Schlagzeile, Einordnung, drei Punkte, Zahlen.
Die Folientexte stehen in `paket.json` unter `post` (Felder siehe Kopf von `scripts/social/render.py`),
`*Wort*` wird hellblau hervorgehoben. Pakete ohne `post` werden aus den alten Feldern erzeugt.
Drei Varianten (`nacht`, `hell`, `vollbild`) wechseln automatisch ab; fest wählen mit `post.variante`.
Zum Testen: `python3 scripts/social/render.py <paket.json> hell`.

## Neues Design (Zweig `neu`, Launch etwa 11.1.2027)

Das neue Design (Violett/Rosa, Magazin-Startseite, Gespräche, „Die Zahl“, eigene Statistik) liegt im Zweig `neu`.
Die Seite auf greifbar.eu (Zweig `main`) bleibt bis zum Launch unverändert. Artikel weiter wie gewohnt im CMS schreiben;
vor dem Launch wird `main` in `neu` übernommen und dann `neu` nach `main`.

**Vorschau:** Cloudflare Pages baut den Zweig `neu` automatisch (Build `npm run build`, Ausgabe `dist`).
Dort setzt Cloudflare `CF_PAGES=1`; die Seite ist dann für Suchmaschinen gesperrt (`noindex`, `robots.txt`)
und zählt in der Statistik als „vorschau“. Lokal: `VORSCHAU=1 npm run build`.

**Neue Felder im CMS:** Art (Artikel / Greifbar Gespräch), „Was heißt das für dich?“, bei Gesprächen Gast, Rolle,
Porträt, Zitat und drei Punkte „Was du im Interview erfährst“. Neue Sammlung „Die Zahl“ (`src/content/zahl/`).
