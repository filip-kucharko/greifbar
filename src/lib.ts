import { getCollection } from 'astro:content';

// Alle veröffentlichten Artikel, neueste zuerst.
// Ausgeblendet: Entwürfe und Artikel mit Datum in der Zukunft (z. B. Wochenrückblick
// mit Datum Sonntag, der schon am Samstag freigegeben wird). Die Seite wird jeden
// Morgen automatisch neu gebaut (.github/workflows), dann erscheinen sie.
export async function alleArtikel() {
  const jetzt = Date.now();
  const liste = await getCollection(
    'artikel',
    ({ data }) => !data.entwurf && data.datum.valueOf() <= jetzt,
  );
  return liste.sort((a, b) => b.data.datum.valueOf() - a.data.datum.valueOf());
}

// Freigegebene Artikel mit Datum in der Zukunft: Ihre Seite wird schon gebaut
// (nur unter dem Link erreichbar, mit noindex), damit LinkedIn beim Planen am Vortag
// die Vorschau laden kann. Startseite, Rubriken, Archiv, RSS und Sitemap zeigen sie
// erst ab dem Erscheinungstag (alleArtikel).
export async function vorabArtikel() {
  const jetzt = Date.now();
  return getCollection('artikel', ({ data }) => !data.entwurf && data.datum.valueOf() > jetzt);
}

// Nur „Greifbar Gespräche“ (Interviews)
export async function alleGespraeche() {
  return (await alleArtikel()).filter((a) => a.data.art === 'gespraech');
}

// „Die Zahl“: veröffentlichte Einträge, neueste zuerst
export async function alleZahlen() {
  const jetzt = Date.now();
  const liste = await getCollection('zahl', ({ data }) => !data.entwurf && data.datum.valueOf() <= jetzt);
  return liste.sort((a, b) => b.data.datum.valueOf() - a.data.datum.valueOf());
}
