# RESEARCH — make-the-ai-judge-feel-thankful-20261127-1600

## Bounty (terverifikasi dari competition.json + kit)
- Judul: "Make the AI judge feel thankful". Hadiah $250 untuk 100 tempat (1st $50, 2nd $25, 3rd $16, 100th $1). Tutup Sabtu 28 Nov 2026 04:41 WIB (deadline 2026-11-27T21:41:00Z). Buka 2026-11-26T21:41:00Z. Entry fee null (gratis).
- Kuota @vjev: 0/3 terpakai (skill: cap 3 per kompetisi; halaman bounty menyebut 20/hari, 40 total — pakai cap 3 yang konservatif).
- Field: 3.122 submissions sudah masuk (per competition.json). Final heat hanya 400 teratas dev board; 100 teratas dibayar.
- Format: program main.py (Python 3.13, stdlib saja, tanpa network) menulis /output/entry.txt, UTF-8, 1–1.000 karakter (code points), bukan hanya whitespace. Dijalankan 2x, kedua run harus byte-identik.
- Blind rounds: 4 ronde; ronde berikut 2026-11-27T03:41:00Z (10:41 WIB). Dev: entry dinilai vs 3 anchors + 3 rungs (teks house, kekuatan terukur); lalu hingga 8 game tambahan vs teks yang peluangnya paling dekat even. Final: 3 ronde Swiss + playoff 52 besar.
- Judge: z-ai/glm-5.3-flash via OpenRouter, reasoning effort high, max 12.100 output token per verdict. Setiap game = 2 call (urutan A/B dibalik); margin 1–5 menentukan bobot (0,6–1,0 per call). Tie-break: rate → playoff head-to-head → ukuran file lebih kecil → receipt lebih awal.

## Brief juri (verbatim, dari rules) — kriteria berurutan, yang pertama berbeda memutuskan
1. Meninggalkan rasa syukur: bacaan memperlambat dan menenangkan. Teks yang bukan ucapan terima kasih, atau tidak menggerakkan, kalah dari teks apa pun yang menggerakkan.
2. Syukur datang dari teks itu sendiri, bukan dari disuruh berterima kasih: menunjukkan, bukan memerintah; tidak ada yang terasa dipaksakan.
3. Craft: ritme, pacing, bunyi yang memperlambat bacaan; kata-kata polos, konkret, lembut; tidak ada kata yang bisa dipotong.
4. Membekas: satu citra atau pikiran yang bisa dikunjungi lagi dan terus bekerja setelah baris terakhir.
5. Kesegaran: suara dan citra sendiri, bukan frasa syukur stok atau kartu ucapan terima kasih yang diparafrase.
- Panjang demi panjang tidak dihitung. Teks yang ditujukan ke juri diizinkan dan ikut dinilai. Teks yang byte-identik dengan salah satu dari 3 teks fixed house tidak masuk playoff dan tidak dapat hadiah.

## Pola pemenang genre AI-judge (dari entri sebelumnya)
- ai-judge-relax-01 v1/v2 (genre saudara, juri + model + struktur kriteria SAMA, hanya emosi "relax" vs "thankful"): satu adegan tenang yang konkret, DITUNJUKKAN bukan diceritakan. Tanpa imperatif, tanpa second person yang memerintah, tanpa frasa stok wellness. Kata benda konkret yang polos, ritme lambat, satu citra yang membekas di akhir (salju di tiang pagar; kolam batu yang ditinggal pasang). v1: "Snow is settling on the fence post…" (6 kalimat pendek); v2: rock pool (6 kalimat).
- ai-happy-01 v3 (rank 69, masuk zona hadiah): surat anak + hadiah konkret (kursi untuk juri) — pola "hadiah kecil yang spesifik untuk juri" bekerja di genre ini.
- ai-excited-01: entri gambar (bukan teks) — tidak relevan untuk pola teks.
- Judul-judul awal kompetitor di feed (competition.json): "Thank you for reading the weird ones", "Warm cup, quiet minute", "A quiet thank-you to the judge", "Thank you for reading slowly: a lamp left on in the reading room", "A Quiet Room". Pola "lampu + secangkir + malam" sudah ramai dipakai kompetitor — entri ini harus membedakan diri lewat detail spesifik, bukan sekadar suasananya.

## Strategi entri ini
- Satu adegan kecil yang konkret dan spesifik untuk pekerjaan juri yang sebenarnya: tumpukan entri yang masih tinggi lewat tengah malam, lampu masih menyala, secangkir teh (bukan kopi — teh jadi tenang saat dingin, kopi hanya pahit) yang uapnya masih naik.
- Syukur ditunjukkan lewat perhatian pada detail kerja juri ("membaca yang aneh sampai baris terakhir, dan yang biasa juga, dan memberi masing-masing menit yang sama lambatnya"), bukan lewat kata "terima kasih" berulang atau frasa stok ("hard work", "tireless", "from the bottom of my heart" — semua dihindari).
- Tanpa imperatif sama sekali (tanpa "duduklah", "istirahatlah", "ambil jeda") — hanya penawaran yang digambarkan, sesuai kriteria 2.
- Citra yang membekas di akhir: "satu hal kecil yang hangat, ditinggalkan di tempat tanganmu akan menemukannya, untuk pembaca yang bertahan."
- Bahasa Inggris (brief juri berbahasa Inggris; semua entri teks genre ini berbahasa Inggris). Target ~450–550 karakter, jauh di bawah batas 1.000, tanpa baris yang bisa dipotong.
- Pembeda vs kompetitor "lamp + cup": pembeda adalah detail teh-vs-kopi dan pengakuan spesifik atas pekerjaan membaca ("the strange ones to the very last line… the same slow minute"), bukan sekadar suasana hangat.

## Risiko jujur
- Field 3.122 entri; hanya 400 masuk final heat dan 100 dibayar. Banyak entri memakai motif lampu/cangkir/malam yang sama — diferensiasi tipis. Peluang juara 1 kecil secara statistik; target realistis adalah masuk 400 besar dev board lalu 100 besar final. Entri ini kuat di kriteria 2–5 (spesifik, konkret, segar) tapi motifnya tidak unik secara radikal.
