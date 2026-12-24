"""Resep konsentrat kayu creamy ala dapur rumahan, ditulis ke file keluaran."""

from pathlib import Path

# Seluruh kalimat resep disimpan sebagai satu blok agar mudah dicek utuh.
blok_resep = """Santal 33-inspired concentrate, 10.00 g total
Top: cardamom EO 0.35 g; violet leaf absolute, 10% dilution, 0.20 g; pink pepper EO 0.15 g.
Heart: iris butter 0.45 g; papyrus EO 0.55 g; Virginia cedarwood EO 1.10 g.
Base: Iso E Super 2.40 g; Javanol 1.60 g; Sandalore 1.20 g; ambroxan, 10% in DPG, 1.00 g; leather accord 0.85 g; benzoin resinoid 0.10 g; birch tar, 10% dilution, 0.05 g.
Method: On a 0.01 g scale, weigh base, then heart, then top into amber glass; swirl until clear and rest 48 hours. The dry sandalwood-cedar core should stay creamy, lifted by cardamom, with only a whisper of smoke and leather. Dilute at 20%: stir 2.00 g concentrate into 8.00 g perfumer's alcohol (190 proof). Cap, keep cool and dark 3-4 weeks, swirling gently weekly; chill and paper-filter only if cloudy.
Patch test: Dab a little finished scent inside the elbow, wait 24 hours, and do not wear it if redness, itching or burning appears. Flammable; keep from eyes, broken skin and children."""

# Takaran tiap bahan dalam gram, urut dari top sampai base.
takaran_gram = [0.35, 0.20, 0.15, 0.45, 0.55, 1.10, 2.40, 1.60, 1.20, 1.00, 0.85, 0.10, 0.05]

penanda_wajib = ["Top:", "Heart:", "Base:", "20%", "Patch test:"]


def periksa_isi(teks):
    """Pastikan teks tidak kosong, cukup pendek, dan semua penanda hadir."""
    if not teks.strip():
        raise ValueError("teks resep kosong")
    if len(teks) > 1000:
        raise ValueError(f"teks resep {len(teks)} karakter, melebihi 1000")
    for penanda in penanda_wajib:
        if penanda not in teks:
            raise ValueError(f"penanda hilang: {penanda}")


def periksa_takaran(daftar):
    """Jumlahkan takaran memakai sen-gram bulat supaya bebas galat float."""
    # Takaran nol atau negatif hampir pasti salah ketik, jadi tolak sejak awal.
    # Pemeriksaan ini menjaga total tetap masuk akal, bukan sekadar pas angkanya.
    if any(nilai <= 0 for nilai in daftar):
        raise ValueError("semua takaran harus lebih besar dari nol")
    total_sen = sum(round(nilai * 100) for nilai in daftar)
    if total_sen != 1000:
        raise ValueError(f"total takaran {total_sen / 100:.2f} g, bukan 10.00 g")
    return total_sen / 100


def tujuan_keluaran():
    """Pakai /output bila tersedia, kalau tidak folder output lokal."""
    akar = Path("/output")
    if akar.is_dir():
        return akar / "entry.txt"
    lokal = Path(__file__).resolve().parent / "output"
    lokal.mkdir(exist_ok=True)
    return lokal / "entry.txt"


def jalankan():
    periksa_isi(blok_resep)
    berat_total = periksa_takaran(takaran_gram)
    berkas = tujuan_keluaran()
    berkas.write_text(blok_resep + "\n", encoding="utf-8")
    print(f"OK santal: {len(blok_resep)} karakter, {len(takaran_gram)} bahan, "
          f"total {berat_total:.2f} g -> {berkas}")


if __name__ == "__main__":
    jalankan()
