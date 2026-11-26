# Jota Express · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `robots.txt` e `sitemap.xml` a partir de `assets-src/index.src.html`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW`.
- `python3 assets-src/make_og.py`: gera a imagem de prévia do link (`og-image.jpg`).
- WhatsApp: variável `WHATSAPP_NUMBER`, no fim de `assets-src/index.src.html`. Vazia na prévia.
- Fotos em `img/`: tiradas de vídeos públicos do Instagram da loja. São só para a prévia; trocar por fotos enviadas pela loja.
