# QA — Sık Sorulan Sorular (CADM-LPM-2825)

## 1. Burada ne yaptık, wide_range / narrow_range nedir?

Test case'te "Custom Criteria alanlarını doldur, sonuç gelsin, haritada
görünsün" deniyordu ama hangi değerleri gireceğimiz belirtilmemişti.
Rastgele sayı uydurmak yerine, gerçek uygulamaya girip:

1. Gerçek filtre alanlarının sınırlarını
   (`GET /api/cadm-lpm/bsa-custom-criteria-filter-options`) çektik →
   örn. TxPower gerçekte 12 ile 80.68 arası, Antenna Latitude 19.03-64.97
   arası vs.
2. Gerçek bir BSA hücre kaydını (`POST /internal/search/opensearch`
   cevabından) yakaladık — TxPower=64.48, NetworkBand="13", AntLat=46.45,
   AntLong=-122.84 gibi gerçek değerlere sahip somut bir satır.

Bu ikisinden **iki farklı senaryo** kurgulandı (bkz.
`test_data/CADM-LPM-2825.criteria.json`):

### `wide_range` — Geniş aralık

Filtre sınırlarını neredeyse tüm gerçek min/max aralığına yakın açıyoruz
(örn. TxPower 15-78, Latitude 20-64...). Amaç: "filtre gevşek tutulursa
sistem büyük bir sonuç kümesini doğru şekilde döndürüyor mu?" sorusunu test
etmek. Çalıştırıldığında **205.730 kayıt** eşleşti — yani filtre neredeyse
hiçbir şeyi elemiyor, geniş bir kesit test ediliyor.

### `narrow_range` — Dar aralık

Yakalanan **tek gerçek kaydın** değerlerinin hemen etrafında çok dar bir
aralık kuruluyor (örn. Latitude 46-47, TxPower 60-70). Amaç: "filtre sıkı
tutulursa sistem az sayıda, kesin doğru kaydı buluyor mu?" sorusunu test
etmek. Bu, bilinen gerçek kaydı garanti içeriyor — **104 kayıt** eşleşti (o
bilinen kayıt + ona yakın birkaç benzer kayıt).

### Neden ikisi de gerekli

- Sadece geniş aralıkla test edersen: filtre mantığının "sıkılaştığında
  doğru daralttığını" göremezsin.
- Sadece dar aralıkla test edersen: filtre mantığının "büyük veri
  setlerinde de bozulmadığını" göremezsin.

İkisi birlikte, filtrelemenin hem uçlarda (çok kayıt) hem de hassas noktada
(tek kayıt) doğru çalıştığını kanıtlıyor — ve en önemlisi, **hiçbir değer
tahmin/uydurma değil**, hepsi uygulamanın kendi gerçek verisinden
(API'lerden) türetildi.

Her iki senaryoda da dönen her kaydın `_source` alanları (TxPower,
NetworkBand, AntLat/AntLong, vs.) kod ile tek tek kriterlere uyup
uymadığı kontrol edildi — sadece "sonuç geldi mi" değil, "gelen sonuç
gerçekten doğru mu" diye de doğrulandı.

---

## 2. Testi tekrar çalıştırmak istediğimde nasıl yapacağım?

**1. Proje dizinine gidin:**

```powershell
cd "c:\Users\ardaa\OneDrive - Orion Systems Integrators, LLC\Desktop\Agentic Test"
```

**2. `.env` dosyasının dolu olduğundan emin olun** (zaten oluşturulmuş
durumda — `OPENSEARCH_USERNAME` ve `OPENSEARCH_PASSWORD` içinde duruyor,
tekrar girmeye gerek yok).

**3. Testleri çalıştırın:**

```powershell
python -m pytest tests/test_cadm_lpm_2825.py -v
```

Bu tek komut, `wide_range` ve `narrow_range` senaryolarını + Reference Date
belgeleme testini baştan sona çalıştırır (login → BSA Finder'a git →
filtreleri uygula → sonuçları/haritayı doğrula).

### İsteğe bağlı — Keşfi de tazelemek isterseniz

Uygulama tarafında değişiklik olduysa (yeni alan, değişen locator vb.) önce
keşfi yeniden çalıştırıp `artifacts/CADM-LPM-2825-discovery.json` dosyasını
güncelleyebilirsiniz:

```powershell
python scripts/discover_cadm_lpm_2825.py
```

### Bağımlılıklar eksikse (yeni bir makinede vb.)

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Normalde sadece 3. adım (pytest komutu) yeterli — diğerleri sadece ortam
sıfırdan kuruluyorsa gerekir.
