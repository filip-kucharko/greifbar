import type { APIRoute } from 'astro';
import { VORSCHAU } from '../config';

// robots.txt: In der Vorschau ist alles für Suchmaschinen gesperrt.
export const GET: APIRoute = () => {
  const text = VORSCHAU
    ? 'User-agent: *\nDisallow: /\n'
    : 'User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /intern/\n\nSitemap: https://greifbar.eu/sitemap.xml\n';
  return new Response(text, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
