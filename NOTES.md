# news-image-20261128 — build notes (v1)

## Gambar
Halaman depan koran "THE WORLD TODAY — SATURDAY · 28 NOVEMBER 2026",
1024x1024 PNG, digambar dengan PIL lewat `build-image.py` (bukan AI image
generator — teks tajam, tanpa risiko teks kacau). Semua teks diperiksa
visual: tidak ada yang meluber atau tertabrak garis.

## Berita yang dirangkum (Sabtu 28 Nov 2026, diverifikasi via pencarian 29 Nov 2026)
Sumber: AP/Reuters (via ringkasan berita 28 Nov), Reuters news schedule,
OneTurn, Horizon. Angka korban Kunar berbeda antar sumber (7 tewas/99 luka
menurut AP-Reuters vs 10/110 menurut OneTurn) — dipakai angka AP/Reuters
(7 tewas, 99 luka).

1. LEAD — Afghanistan: ledakan di samping sekolah di Asadabad, Kunar —
   7 siswa tewas, 99 luka.
2. Rusia–Ukraina: Rusia klaim tembak jatuh 1.246 drone Ukraina semalam
   (klaim rekor, tak terverifikasi independen); Kyiv tawarkan gencatan
   senjata Laut Hitam untuk ekspor gandum.
3. Arab Saudi: pertahanan Saudi cegat rudal jelajah Houthi menuju Riyadh —
   serangan ketiga dalam 72 jam.
4. Taiwan: pemilu lokal + referendum nuklir; Tiongkok kirim 33 pesawat
   tempur dan 8 kapal perang mengelilingi pulau.
5. Australia: konservatif menang telak di pemilu negara bagian Victoria,
   akhiri 12 tahun pemerintahan Labor.
6. Kenya: pemimpin sekte Paul Mackenzie divonis bersalah atas kematian
   123 pengikut (Shakahola).
7. AS: belanja online Black Friday capai rekor $13,1 miliar (+11%);
   token kripto yang didukung Trump anjlok ~50% semalam.
8. Ticker: serangan udara Myanmar tewaskan puluhan, termasuk 20 orang di
   pesta pernikahan; Spanyol pemilu dadakan hari Minggu; Jerman sahkan
   anggaran rekor €556 miliar.

## Uji lokal
- `main.ts` dijalankan 2x (MAKEFUN_OUTPUT_DIR berbeda): exit 0, tanpa
  peringatan gate, sha256 identik:
  `0820217ab13040b6734de5333a3e257e4bc35b2d630f4d1be7be3dccadc968aa`
- Output: PNG 1024x1024, 130.886 byte (batas 1.048.576) — lolos gate.
- `package.json` ({"type":"module"}) ditambahkan agar Node tidak memberi
  peringatan module-type.

## Kuota (angka terendah yang berlaku)
- competition.yaml: maks 10/hari, 20 total. Skill: hard limit 20.
  Brief parent: situs menyebut 6 hari ini, hard 40.
- Terendah yang berlaku: **6 hari ini, 20 total**. Dipakai 0 sejauh ini.
- v1 ini adalah satu-satunya versi; belum ada submit untuk kompetisi ini.

## Yang masih di tangan parent
- Buat repo GitHub (dibuat setelah kompetisi dibuka 28 Nov 00:00 UTC),
  bundle transcripts sesi ini + usage rows, submit via CLI.
  Subagent ini TIDAK submit dan TIDAK menjalankan `makefun record`.
