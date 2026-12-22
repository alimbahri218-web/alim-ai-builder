# Alim AI Builder

Agent pembuat website profesional untuk Mistral Studio, plus aplikasi generator website gratis yang berjalan di browser.

## Versi gratis tanpa Mistral Studio

`index.html` adalah aplikasi generator rule-based yang berjalan sepenuhnya di browser. Tidak perlu Python, API key, server, atau Mistral Studio. Semua proses generate berlangsung lokal dan tidak mengirim data ke mana pun.

### Di HP atau laptop

1. Buka file `index.html` dengan browser modern seperti Chrome, Safari, atau Edge.
2. Isi nama, jenis, deskripsi, dan warna website.
3. Klik **Buat Website**.
4. Gunakan tab **Preview**, **Copy kode**, atau **Download** untuk memakai hasilnya.

Versi ini rule-based, bukan model AI. Hasilnya berupa satu file HTML lengkap dengan CSS dan JavaScript, dark mode, animasi halus, responsif, serta menu dan formulir yang berfungsi.

### Hosting statis gratis

- **GitHub Pages**: setelah perubahan masuk ke `main`, buka **Settings → Pages → Deploy from a branch → main / (root) → Save**.
- **Netlify Drop**: drag file `index.html` ke Netlify Drop untuk mendapatkan link gratis.

## Development

Prasyarat: Python 3.12, uv, dan Mistral CLI. Node.js opsional untuk test generate browser.

```bash
uv sync --frozen
uv run python -m unittest discover -s tests -v
```

## Deploy ke Mistral Studio (opsional)

Pastikan repository sudah terhubung ke GitHub connector di Mistral Studio dan akun memiliki akses Workflows serta managed deployment.

```bash
git push
mistral agents deploy
mistral agents chat alim-ai-builder
```

Agent Mistral tidak memakai connector, secret, schedule, atau trigger.
