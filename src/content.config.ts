import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';
import { RUBRIKEN } from './rubriken';

const slugs = RUBRIKEN.map((r) => r.slug) as [string, ...string[]];

const artikel = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/artikel' }),
  schema: z.object({
    titel: z.string(),
    lead: z.string(),
    datum: z.coerce.date(),
    rubrik: z.enum(slugs),
    autor: z.string().default('Filip Kucharko'),
    bild: z.string().optional(),
    bildAlt: z.string().optional(),
    bildQuelle: z.string().optional(),
    // „Was heißt das für dich?“: ein bis zwei Sätze für Leute, die in die Robotik wollen
    fuerDich: z.string().optional(),
    einordnung: z.string().optional(),
    aktualisiert: z.string().optional(),
    quellen: z
      .array(z.object({ name: z.string(), url: z.string().url() }))
      .default([]),
    // Art des Beitrags: normaler Artikel oder „Greifbar Gespräch“ (Interview)
    art: z.enum(['artikel', 'gespraech']).default('artikel'),
    // Nur für Gespräche
    gast: z.string().optional(),
    gastRolle: z.string().optional(),
    gastBild: z.string().optional(),
    zitat: z.string().optional(),
    punkte: z.array(z.string()).default([]),
    aufmacher: z.boolean().default(false),
    entwurf: z.boolean().default(false),
    muster: z.boolean().default(false),
  }),
});

// „Die Zahl“: eine Zahl pro Woche mit Quelle
const zahl = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/zahl' }),
  schema: z.object({
    zahl: z.string(),
    text: z.string(),
    frage: z.string().optional(),
    quelle: z.string(),
    quelleUrl: z.string().url().optional(),
    datum: z.coerce.date(),
    entwurf: z.boolean().default(false),
  }),
});

export const collections = { artikel, zahl };
