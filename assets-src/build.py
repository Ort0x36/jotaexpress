"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml. Uso: python3 assets-src/build.py"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://jotaexpress.vercel.app/"   # trocar pelo domínio real da Vercel
OG_VER = 1
PREVIEW = True
I = {
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "CESTA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9h18l-2 11H5L3 9z"/><path d="M8 9l4-6 4 6"/><path d="M9 13v4M15 13v4"/></svg>',
 "I_CAFE": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M5 12h17v8a7 7 0 0 1-7 7h-3a7 7 0 0 1-7-7z" fill="#7A3410"/><path d="M22 14h2a4 4 0 0 1 0 8h-2" fill="none" stroke="#7A3410" stroke-width="2.4"/><path d="M10 4c-1 2 1 3 0 5M15 4c-1 2 1 3 0 5" stroke="#B04E08" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
 "I_SALG": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C11 9 6 15 6 21a10 8 0 0 0 20 0c0-6-5-12-10-18z" fill="#E08A2E"/><path d="M16 3c-2 4-6 9-7 14" stroke="#F6B56B" stroke-width="2" fill="none" stroke-linecap="round"/><ellipse cx="16" cy="27" rx="9" ry="2.4" fill="#B04E08"/></svg>',
 "I_BEB": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M13 2h6v4l2 3v19a2 2 0 0 1-2 2h-6a2 2 0 0 1-2-2V9l2-3z" fill="#2B7A25"/><rect x="11" y="14" width="10" height="7" fill="#fff"/><rect x="13" y="1" width="6" height="3" rx="1" fill="#17181A"/></svg>',
 "I_MERC": '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 12h24l-3 16H7z" fill="#5C5048"/><path d="M10 12l6-8 6 8" fill="none" stroke="#5C5048" stroke-width="2.4" stroke-linejoin="round"/><circle cx="12" cy="20" r="2" fill="#FFF6EC"/><circle cx="20" cy="20" r="2" fill="#FFF6EC"/></svg>',
 "STARS": '<svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.3 6.9.7-5.2 4.6 1.5 6.8L12 17l-6.1 3.4 1.5-6.8L2.2 9l6.9-.7z" fill="#E66A12"/></svg>' * 5,
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("https://jotaexpress.vercel.app/", SITE).replace("og-image.jpg?v=1", f"og-image.jpg?v={OG_VER}")
if not PREVIEW: t = t.replace('<meta name="robots" content="noindex">\n', "")
for k, v in I.items(): t = t.replace("{{%s}}" % k, v)
assert "{{" not in t
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#E66A12"/><circle cx="31" cy="35" r="17" fill="none" stroke="#fff" stroke-width="5"/><path d="M38 20c4-7 11-8 15-7-1 5-7 10-15 7z" fill="#3FA535"/></svg>', encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
