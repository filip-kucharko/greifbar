// Zentrale Einstellungen der Seite
export const SEITE = {
  name: 'Greifbar',
  claim: 'Die Menschen hinter den Robotern.',
  beschreibung: 'Robotik aus Österreich, Deutschland und der Schweiz: wer Roboter baut, wie sie Arbeit verändern und wie du selbst in die Branche kommst.',
  // Filips LinkedIn-Profil für „Über Greifbar“. Leer (''): kein Knopf.
  linkedinFilip: 'https://www.linkedin.com/in/filip-kucharko-9649b0285/',
  // Newsletter: Adresse des Brevo-Formulars (https://….sibforms.com/serve/…).
  // Leer (''): keine Anmeldung möglich, auf der echten Seite steht dann der LinkedIn-Hinweis.
  newsletterFormular: 'https://8c7abb6d.sibforms.com/serve/MUIFAC5RYB-6QkScxDVXstHJj-aogniHdq7ELDq06M8F5XpnYeF7ZkJb0PgEo21urRJuUnqVDJ9L9kMzZpZghfYV2gOozth7oXA36kVk1eqChtxNdIXFX73Hf9U33_x1Pw3b9lOGNiAvboF1UFLDeLcwv5jH0USp1JzzZnKDDSaE0ImEZ2Q_vaA-z4e_JHRGJzeJYODx7KcAbB_iYA==',
  // „Die Zahl“ ist seit 21.12.2026 ausgeblendet. Zum Einschalten: hier true setzen und
  // src/pages/_die-zahl.astro wieder in die-zahl.astro umbenennen, dazu /die-zahl/ in sitemap.xml.ts und den Punkt in ueber.astro ergänzen (Inhalte: src/content/zahl/).
  dieZahl: false as boolean,
  // GoatCounter-Code (alte Besucherstatistik). Leer lassen ('') schaltet sie ab.
  // Läuft nach dem Launch noch ein paar Wochen parallel zur eigenen Statistik.
  goatcounter: 'greifbar',
  // Eigene Statistik (Cloudflare-Worker „greifbar-statistik“ im Cockpit-Repo).
  // Leer lassen ('') schaltet sie ab.
  statistik: process.env.STATISTIK_URL ?? 'https://greifbar-statistik.filip-kucharko.workers.dev/e',
};

// Vorschau-Bau (Cloudflare Pages setzt CF_PAGES=1, oder VORSCHAU=1 von Hand):
// Seite ist dann für Suchmaschinen gesperrt und zählt als „vorschau“ in der Statistik.
export const VORSCHAU = process.env.CF_PAGES === '1' || process.env.VORSCHAU === '1';
