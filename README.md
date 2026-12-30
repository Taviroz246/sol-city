# Suryanaut

Game nambang dan jelajah luar angkasa buat HP. Mulai dari Pluto, bergerak planet demi planet ke arah Matahari, nyari kota yang hilang: Sol City.

**Status:** prototipe 0.39 (dulu bernama "Sol City"; alamat dan nama repo tetap). Pluto bisa dimainkan dari mendarat sampai lepas landas. Planet kedua (Io) belum dibuat.

## Cara main
Buka `index.html` di browser. Satu file, tanpa internet, tanpa instalasi.

- HP: geser jempol di mana saja buat jalan, berhenti di samping ore buat nambang.
- Laptop: WASD atau panah.
- Menu → Test Lab: lompat ke bagian tertentu, pakai save terpisah.

## Isi repo
| Folder | Isi |
|---|---|
| `index.html` | Game-nya |
| `manifest.webmanifest`, `sw.js`, `icons/` | Ikon Home Screen dan mode offline |
| `music/` | Musik permukaan dan gua (dibuat `tools/make_music.py`) |
| `docs/DESIGN.md` | Aturan game yang berlaku sekarang dan keputusan yang jangan diubah |
| `tests/` | Tes otomatis di browser (`python3 tests/run_all.py`) |
| `tools/simulate.py` | Bot yang namatin Pluto, buat ngukur waktu |
| `CLAUDE.md` | Panduan buat Claude Code |

Tiap versi lama ada di riwayat commit, dari "Pluto prototype A" sampai yang terbaru.
