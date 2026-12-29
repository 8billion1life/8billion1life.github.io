# 8 Milyar 1 Hayat – Katkı ve Görsel Kuralları

Bu depoya kim (veya hangi yapay zeka) dosya eklerse aynı kurallara uyar.

## Görsel adlandırma
- **Sahne resmi** (olay üstündeki büyük görsel): `assets/scenes/{olayId}.webp`
  - İsteğe bağlı cinsiyet varyantı: `{olayId}_m.webp` (erkek), `{olayId}_f.webp` (kadın)
- **Seçenek resmi** (A/B/C/D kartları): `assets/choices/{olayId}_{a|b|c|d}.webp`
- Dosya adı **küçük harf, rakam ve alt çizgi** içerir. Boşluk, büyük harf, Türkçe karakter yok.
- Uzantı **tek** `.webp` olmalı. Windows'ta uzantı gizliyse adı yazarken `.webp` eklemeyin (çift uzantı oluşur).
- Boyut: sahne 16:9, seçenek 4:3.

## Yüklemeden önce
1. Dosya adlarını Excel'deki "Dosya adı" sütunuyla birebir karşılaştır.
2. Resmin içeriği o olayın metniyle uyuşuyor mu? (Seri halinde adlandırırken kayma olabiliyor.)
3. GitHub web arayüzü tek seferde en fazla 100 dosya alır; parça parça yükle.

## Otomatik kontrol
Her yüklemede `tools/check.py` çalışır (Actions → Kontrol). Çift uzantı, geçersiz ad ve JS sözdizimi hatalarını yakalar; olay kimliği bulunamayan resimleri uyarı olarak listeler.
Yerelde çalıştırmak için: `python3 tools/check.py`

## Değişiklik akışı
- Canlı site `main` dalından yayınlanır. Büyük değişiklikleri ayrı dalda hazırlayıp Pull Request ile birleştirin.
- Oyun mantığına dokunan her değişiklikten sonra `tools/check.py` yeşil olmalı ve oyun bir kez elle oynanmalı.
- Ölüm dengesi (yaşam süresi, sürpriz ölümler) bilerek zor tutulur; sahibinin onayı olmadan değiştirilmez.
