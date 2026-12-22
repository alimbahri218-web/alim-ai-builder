# Alim AI Builder

Agent pembuat website profesional untuk Mistral Studio. Agent ini menghasilkan satu file HTML lengkap dengan CSS dan JavaScript, dark mode, animasi halus, desain responsif, serta tombol yang berfungsi.

## Development

Prasyarat: Python 3.12, uv, dan Mistral CLI.

```bash
uv sync --frozen
uv run python -m unittest discover -s tests -v
```

## Deploy ke Mistral Studio

Pastikan repository sudah terhubung ke GitHub connector di Mistral Studio dan akun memiliki akses Workflows serta managed deployment.

```bash
git push
mistral agents deploy
mistral agents chat alim-ai-builder
```

Agent tidak memakai connector, secret, schedule, atau trigger.
