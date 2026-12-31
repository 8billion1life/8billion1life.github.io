# Resim denetimi – 2026-12-31

Kaynak: `hayat-cizgileri-revizyon.xlsx` (olay + seçeneğe özel prompt'lar). Tüm olay (112) ve seçenek (212 mevcut) resimleri tek tek prompt'larıyla karşılaştırıldı.

## Sonuç
- **Olay resimleri (assets/scenes): 112/112 doğru.** Eksik, kopya, yanlış boyut yok.
- **Seçenek resimleri:** 58 dosya yanlış isimdeydi, bu PR ile doğru isme taşındı ve görsel olarak tek tek doğrulandı.
- Yeniden üretilmesi gereken / eksik resimler aşağıda.

## Bu PR'da yer değiştirenler (58)
spo/tek serisi (28 dosya karışıktı), esn_1–4 + goc_7 (10 dosya kaymıştı), goc_2/4/5 b (3), gez_1–4 + nen_7 (9), top_3–7 (10), nen_1 + tek_4_b/tek_7_b (3 dosya zincire dahil).
Eşleşme listesi: PR açıklaması.
`tek_6_b` ve `tek_7_a` dosyaları `tek_5_b` ile neredeyse aynı sahneydi; fazlalık olarak `assets/_karisik/` içine alındı.

## Eksik dosyalar (yüklenmemiş) – 16
dag_1_a, dag_1_b, yuv_5_a, yuv_5_b, yuv_6_a, yuv_6_b, yuv_7_a, yuv_7_b, var_1_a, var_1_b, var_2_a, var_2_b, **tek_5_a** (market torbalarıyla merdiven çıkan genç), **tek_6_b** (yatak odası kapısını kapatan genç).

## Dosya var ama prompt'la uyuşmuyor – yeniden üretilmeli
- **den_4_a, den_4_b, den_5_a, den_5_b, den_6_a, den_6_b, den_7_b**: eski sürümden kalma görünüyor (tekne/fırtına/balık sahneleri; prompt'lar fener-iskele, kafe, tekne satışı vb. istiyor). den_7_a doğru.
- **nen_6_b**: prompt "ebeveynlerle mutfak masasında tartışma, nine arada"; resim boş bir odada tek başına genç.
- Hafif uyumsuz (isteğe bağlı): nen_3_a (prompt "gözyaşlı", resim neşeli çocuk), nen_6_a (prompt "iki ebeveyn", resim büyükanneye sarılma).
- Kullanılmayan fazlalıklar `assets/_karisik/` içinde.
