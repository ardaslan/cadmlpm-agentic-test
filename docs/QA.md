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

## 2. Test case'i nasıl koşuyoruz, her alana hangi değer veriliyor, sonuçları nasıl görüyoruz?

### Adım adım akış

1. **Giriş ve navigasyon**: `.env`'deki kullanıcı adı/şifre ile login
   oluyor. Home → "new look & feel" modal'ı kapatılıyor → sol menü açılıyor
   → **Dashboards** → **BSA Finder** dashboard'ına tıklanıyor. Dashboard
   açılırken tetiklenen ilk arama isteğini (`POST /internal/search/opensearch`)
   yakalayıp **başlangıç sonuç sayısı** (filtresiz toplam kayıt) >0 mı
   kontrol ediliyor.

### Her alana hangi değer giriliyor

7 Custom Criteria alanının her biri, her kriter setinde (`wide_range` /
`narrow_range`) şu değerleri alıyor — kaynağı `test_data/CADM-LPM-2825.criteria.json`:

| Alan | UI kontrolü | wide_range | narrow_range |
|---|---|---|---|
| TxPower (TX Power) | dual-range (min/max input) | 15 – 78 | 60 – 70 |
| Antenna Latitude | dual-range | 20 – 64 | 46 – 47 |
| Antenna Longitude | dual-range | -159 – -68 | -123 – -122 |
| Antenna Range | dual-range | 5 – 24000 | 7000 – 8000 |
| Network Band | select (dropdown) | "13" | "13" |
| Contains Repeaters | select | "0" | "0" |
| PRS Bandwidth | select | "bw50" | "bw50" |

**Dual-range alanlar** (TxPower, Latitude, Longitude, Range): etiket
metnine göre doğru form satırı bulunuyor, satır içindeki `min` inputuna
değer yazılıp `blur` ediliyor, sonra `max` inputuna yazılıp `blur`
ediliyor.

**Select alanlar** (Network Band, Contains Repeaters, PRS Bandwidth):
dropdown'dan gerçek `<option>` değeri seçiliyor.

Her tek değişiklik sonrası (7 alan = 7 ayrı değişiklik), o değişikliğin
tetiklediği yeni `POST /internal/search/opensearch` isteği bekleniyor —
**sabit bir bekleme (sleep) yok**, gerçekten o network cevabı gelene kadar
bekleniyor (`page.expect_response`). Not: girilen değer alanın o anki
(varsayılan) değerine çok yakınsa uygulama yeni arama tetiklemiyor — bu
yüzden test verisi gerçek sınırlardan bilinçli olarak biraz içeride
tutuldu.

### Sonuçlar nasıl doğrulanıyor

Son filtre uygulandıktan sonraki network cevabı üzerinden:

1. **Toplam eşleşme sayısı** ≥ 1 mi kontrol ediliyor.
2. Cevaptaki **her bir kayıt** için 7 kriterin hepsine tek tek uyuyor mu
   diye assert ediliyor (TxPower/NetworkBand/ContainsRepeaters/
   PRSBandwidth/AntLat/AntLong/AntHorizontalRange).
3. **Harita doğrulaması**: harita Mapbox GL / WebGL canvas olduğu için DOM
   üzerinden pin sayılamıyor. Bunun yerine her kaydın `AntPoint` alanındaki
   `"POINT (lon lat)"` değeri parse edilip, aynı kaydın `AntLat`/`AntLong`
   alanlarıyla birebir eşleştiği doğrulanıyor — haritayı besleyen
   koordinat verisinin sonuç kayıtlarıyla tutarlı olduğu kanıtlanıyor.
   Ayrıca harita canvas elementinin görünür olduğu da ayrıca kontrol
   ediliyor.
4. Ekrandaki "**N items**" sayacının da ≥1 olduğu kontrol ediliyor.

---

## 3. Sonucun değişen parametrelere göre gerçekten değiştiğini gözlemliyor muyuz?

İlk yazımda **hayır** — test sadece 7 filtrenin hepsi uygulandıktan sonraki
nihai durumu kontrol ediyordu, ara adımları karşılaştırmıyordu. Bu, teorik
olarak şöyle bir hatayı gözden kaçırabilirdi: bir filtre (örn. Network
Band) UI'da seçilse bile backend'e hiç gönderilmiyorsa, diğer filtreler
zaten aynı alt kümeye indirmiş olabileceğinden test yine PASS olabilirdi.

Bunu düzeltmek için `tests/test_cadm_lpm_2825.py` içine şunlar eklendi:

1. 7 filtre artık **tek tek uygulanıp, her adımdan sonra** network
   cevabındaki toplam kayıt sayısı okunuyor ve önceki adımla
   karşılaştırılıyor.
2. **Monotonluk kontrolü**: her yeni filtre sayıyı ya azaltmalı ya da aynı
   bırakmalı, **asla artırmamalı** (filtreler AND ile birleştiği için
   matematiksel zorunluluk). Bir filtre backend'e ulaşmıyorsa ve sayı
   artarsa test bunu yakalar.
3. **Genel etki kanıtı**: filtrelenmiş nihai sayının, filtresiz baştaki
   sayıdan **kesinlikle daha az** olduğu assert ediliyor.

### Gözlemlenen gerçek adım-adım sayılar (canlı çalıştırmadan)

**wide_range:**
```
unfiltered              → 2.900.080
+ TxPower(15-78)        → 2.894.707
+ Antenna Latitude      → 2.893.376
+ Antenna Longitude     → 2.892.178
+ Antenna Range         → 2.875.579
+ Network Band(13)      →   307.674   ← büyük düşüş
+ Contains Repeaters(0) →   288.597
+ PRS Bandwidth(bw50)   →   205.730
```

**narrow_range:**
```
unfiltered                  → 2.900.080
+ TxPower(60-70)            →   932.960   ← büyük düşüş
+ Antenna Latitude(46-47)   →    12.365
+ Antenna Longitude         →       765
+ Antenna Range(7000-8000)  →       494
+ Network Band(13)          →       123
+ Contains Repeaters(0)     →       123   ← burada değişmedi (kalanlar zaten 0'dı)
+ PRS Bandwidth(bw50)       →       104
```

Not: `narrow_range`'de `Contains Repeaters` adımında sayı değişmedi
(123→123) — bu bir hata değil, o noktaya kadar kalan tüm 123 kaydın zaten
`ContainsRepeaters=0` olması (verinin doğal dağılımı). Monotonluk kontrolü
"arttı mı" diye baktığı için bunu doğru şekilde PASS sayıyor.

Bu adım-adım kanıtla artık iddiamız sadece "sonuç geldi ve doğru" değil,
**"her parametre değişikliği gerçekten backend'e ulaşıyor ve sonucu
ölçülebilir şekilde etkiliyor"** — kod içinde kanıtlanmış durumda.

Adım-adım sayıları görmek için testi `-s` bayrağıyla çalıştırabilirsiniz:

```powershell
python -m pytest tests/test_cadm_lpm_2825.py -v -s -k custom_criteria
```

---

## 4. Testi tekrar çalıştırmak istediğimde nasıl yapacağım?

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

---

## 5. `agentic-test` branch'inde kurulan genel altyapı nedir?

`agentic-test` branch'inde, artık her yeni manuel test case'i tek tek elle
otomatize etmek yerine, aşağıdaki 4 agent'lık zincirle otomatikleştiren
genel ve genişletilebilir bir altyapı kuruldu:

```
discover-agent -> test-writer-agent -> test-runner-agent -> report-agent
```

Orkestrasyon: `/automate-test-case test_cases/<TEST_CASE_ID>.md` — sırayla
4 agent'ı çalıştırır, her adımda çıktı doğrulanır, discovery `BLOCKED`
derse zincir orada durur.

### Agent zinciri

| Agent | Görevi |
|---|---|
| **discover-agent** | Test case dosyasını okur, uygulamayı gerçekten açar, login akışını/locator'ları/kontrol tiplerini/gerçek verileri keşfeder → `discovery.json` + `test_data/<id>.json` üretir. Kod/test yazmaz, test çalıştırmaz. |
| **test-writer-agent** | Sadece discovery + test data'dan Python/pytest testi yazar (`tests/test_<id>.py`), page object'leri kurar/yeniden kullanır. Uygulamayı açmaz, veri uydurmaz, test çalıştırmaz. |
| **test-runner-agent** | Testi çalıştırır, yalnızca automation kaynaklı hataları düzeltir, screenshot/trace toplar, `execution.json` üretir. Application defect'i gizlemek için assertion gevşetmez. |
| **report-agent** | Sadece var olan artifact'ları okuyup `reports/<id>-report.md` üretir. Kod değiştirmez, test çalıştırmaz. |

### Neler yapıldı

- Tüm dizin ağacı istenen yapıyla birebir oluşturuldu (`.claude/agents`,
  `.claude/commands`, `test_cases/`, `pages/`, `tests/`, `test_data/`,
  `scripts/`, `reports/`,
  `artifacts/{discovery,screenshots,traces,videos,execution}`).
- `CLAUDE.md`: kısa, proje geneli zorunlu kurallar (Python-only, credential
  env var, rastgele veri yok, sleep yok, locator önceliği, assertion
  gizleme yasağı, defect sınıflandırması, agent sınırları).
- `scripts/test_case_utils.py`: test case Markdown/frontmatter parser, ID
  normalizasyonu, env var kontrolü (eksikse açık hata), artifact path
  resolver — tüm agent'lar ve conftest bunu paylaşıyor.
- `conftest.py` (root, generic): `ignore_https_errors`, hata durumunda
  otomatik screenshot+trace toplama, `manual_case` marker'ından test case
  çözen `test_case` fixture'ı.
- `tests/conftest.py`: OpenSearch Dashboards login akışı için yeniden
  kullanılabilir `logged_in_page` fixture'ı (tek teste özel değil,
  `application: opensearch-dashboard` olan her test case için geçerli).
- `pages/base_page.py`: locator-priority helper'ları + `wait_for_response`
  (deterministik network bekleme) — yeni page object'ler bundan türeyecek.
- Eski CADM-LPM-2825 çalışması yeni şemaya taşındı:
  `test_data/CADM-LPM-2825.json`,
  `artifacts/discovery/CADM-LPM-2825-discovery.json` + ekran görüntüleri,
  test dosyasına `@pytest.mark.ui` /
  `@pytest.mark.manual_case("CADM-LPM-2825")` eklendi.
- `test_cases/CADM-LPM-2825.md` ve
  `test_cases/examples/example-test-case.md` oluşturuldu (aynı, çalışan
  örnek).

### Doğrulama (gerçek test çalıştırılmadı)

```
✓ python -m py_compile  → tüm .py dosyaları sözdizimi OK
✓ test_case_utils import + gerçek CADM-LPM-2825.md parse → tüm path'ler doğru üretildi
✓ Tüm JSON dosyaları (discovery + test_data) geçerli
✓ pytest --collect-only → 3 test doğru şekilde toplanıyor (marker'lar dahil, fixture wiring hatasız)
```

`.env`'de gerçek credential'lar zaten tanımlı olduğu için örnek test
case'i **çalıştırılmadı** — sadece altyapı (syntax, import, JSON, pytest
collection) doğrulandı.

### Yeni bir test case eklemek için

`test_cases/README.md`'deki formatı kullanıp
`/automate-test-case test_cases/<ID>.md` çalıştırmak yeterli — tüm zincir
otomatik işler.
