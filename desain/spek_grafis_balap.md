# Spesifikasi grafis — Kota Sikepo: Balap Kota (Babylon.js)

Gaya: kota berdebu pasca-kiamat (desain orisinal), bukan piksel. 6 pembalap (1 pemain + 5 komputer). Tanpa Udin.
Pembalap: Bimo Badak, Bayu Sirene, Rina Bara, Neng Petir, Topan Sawah, Joko Karat, Ojan Kilat, Sari Serigala, Laut Hiu.

| Efek | HD (desktop/HP kuat) | Ringan (HP biasa) |
|---|---|---|
| Noise prosedural (pasir, karat, aspal, debu) | ya | ya |
| Normal map | ya | ya |
| Roughness map | ya | ya |
| Ambient occlusion | ya | ya (dipanggang) |
| Cahaya directional lembut + soft shadow | ya | bayangan resolusi rendah |
| Subsurface scattering (kulit karakter) | ya | mati |
| Planar reflection (genangan, kaca) | ya | mati |
| Water caustic | ya | ya |
| Fresnel rim light | ya | ya |
| Volumetric fog + god rays | ya | kabut lapis + sprite asap |
| Emissive bloom (NOS, lampu) | ya | ya, lebih lemah |
| ACES filmic tone mapping | ya | ya |

## Map (tema Indonesia)
| # | Map | Lokasi inspirasi | Suasana |
|---|---|---|---|
| 1 | Kota Sikepo | kota utama | jalan kota berdebu, gedung berkarat, sore oranye |
| 2 | Kota Tua Lautan Pasir | Lautan Pasir Bromo + gumuk pasir Parangkusumo | kota tua kayu ala koboi, badai pasir, kaktus & kuda |
| 3 | Salju Abadi Cartenz | Puncak Jaya / Cartenz, Papua | es & salju, jalan licin, angin dingin, aurora tipis |
| 4 | Merapi Membara | Gunung Merapi, Yogyakarta | lava mengalir, abu vulkanik turun, batu panas, langit merah |

## Kontrol (auto jalan)
Mobil maju sendiri. Pemain cuma: KIRI, KANAN, NOS (Nitro Kopi), REM.
HP: tombol kiri/kanan di bawah kiri, REM & NOS di bawah kanan. Desktop: panah/A-D, Spasi = NOS, S/panah bawah = rem.

## Rintangan per map
- Kota Sikepo: genangan oli (licin), tong berguling, kerucut, rambu roboh, lompatan jembatan runtuh.
- Kota Tua Lautan Pasir: gundukan pasir (lompat), semak bergulir, gerobak rusak, badai pasir (pandangan kabur).
- Salju Abadi Cartenz: es licin, longsoran salju, balok es, genangan beku.
- Merapi Membara: kolam lava (pelan + mobil goyang), batu panas jatuh, tanah retak, asap tebal.
Pickup: kaleng Nitro Kopi (isi NOS), kunci inggris (perbaiki mobil).

## Mode balapan (sedikit, biar tidak bosan)
- Sprint 3 lap (±2 menit)
- Klasik 6 lap (±4 menit)
Tiap map bisa dipilih untuk kedua mode = 8 balapan.
