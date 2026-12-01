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
