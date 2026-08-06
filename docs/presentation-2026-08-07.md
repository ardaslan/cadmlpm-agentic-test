# Manuel Test Case'lerin Otomatik Test'e Dönüştürülmesi — Sunum Metni

*Bu sistemi hiç bilmeyen bir dinleyici kitlesi için hazırlanmıştır. Klasör referansları
sunum sırasında ekranda proje ağacını açık tutup gösterebilmen için eklendi.*

---

## 1. Problem ne, bu sistem neyi çözüyor?

Elimizde manuel test case'ler var (bir QA'nın adım adım yazdığı "şuraya git, şunu
tıkla, şunu doğrula" formatındaki dokümanlar). Bunları elle Playwright/pytest koduna
çevirmek hem zaman alıyor hem de kişiden kişiye tutarsız oluyor (farklı locator
seçimi, farklı bekleme stratejisi, farklı assertion kalitesi).

Bu sistem, bir manuel test case'i **4 ayrı AI ajanının sırayla çalıştığı bir zincirle**
otomatik Playwright testine dönüştürüyor — keşif, kod yazma, çalıştırma ve
raporlama adımlarını birbirinden ayırarak.

> Tek cümlelik özet: **"Markdown test case içeri girer, çalışan bir pytest dosyası
> ve okunabilir bir rapor dışarı çıkar."**

---

## 2. Baştan sona veri akışı (bir test case'in hayat hikayesi)

```
test_cases/<ID>.md
        │
        ▼
 ┌─────────────────┐   canlı uygulamayı gezer, gerçek locator/veri toplar
 │  discover-agent  │──▶ artifacts/discovery/<ID>-discovery.json
 └─────────────────┘──▶ test_data/<ID>.json
        │
        ▼
 ┌─────────────────┐   sadece discovery + test_data'dan kod üretir
 │ test-writer-agent│──▶ tests/test_<id>.py
 └─────────────────┘──▶ pages/*.py (gerekirse page object)
        │
        ▼
 ┌─────────────────┐   testi gerçekten çalıştırır
 │ test-runner-agent│──▶ artifacts/execution/<ID>-execution.json
 └─────────────────┘──▶ (başarısızlıkta) artifacts/screenshots/, artifacts/traces/
        │
        ▼
 ┌─────────────────┐   sadece üretilmiş artifact'ları okur, kod çalıştırmaz
 │  report-agent    │──▶ reports/<ID>-report.md
 └─────────────────┘
```

Bu zincir `.claude/commands/automate-test-case.md` dosyasında tanımlı
`/automate-test-case` komutuyla tetikleniyor. Komut her adımın çıktısını
doğrulamadan bir sonrakine geçmiyor — bir adım bozuksa zincir orada duruyor,
"belki iyidir" diye devam etmiyor.

---

## 3. Klasör klasör: ne, kim üretiyor, ne zaman

### `test_cases/` — girdi
- İçinde her test case için bir `.md` dosyası (`CADM-LPM-2773.md` gibi).
- YAML frontmatter'da `id`, hangi uygulamaya karşı çalışacağı, hangi env
  değişkenlerinin (`base_url_env`, `username_env`, `password_env`) kullanılacağı var.
- Bunu insan yazıyor (ya da PDF'ten `pdf-testcase-agent` çıkarıyor).
- `test_cases/README.md` format şartnamesi, `test_cases/examples/` örnek dosya.

### `artifacts/discovery/` — 1. adımın çıktısı
- `discover-agent` canlı uygulamayı Playwright ile gezer, gerçek locator'ları,
  ekran yapısını, olası belirsizlikleri (`ambiguities`) ve engelleyici sorunları
  (`blocking_issues`) JSON olarak kaydeder.
- **Kural:** discovery hiçbir zaman test/assertion kodu yazmaz, sadece gözlem kaydeder.
- Eğer `blocking_issues` doluysa zincir burada durur — sahte bir test yazılmaz.

### `test_data/` — yine 1. adımın çıktısı
- Testte kullanılacak gerçek veri (`CADM-LPM-2773.json`).
- **Kural: rastgele/uydurma veri yasak.** Her değer uygulamadan ya da API
  yanıtından gözlemlenerek alınıyor.

### `tests/` — 2. adımın çıktısı
- `test-writer-agent`'ın ürettiği asıl pytest dosyaları (`test_cadm_lpm_2773.py`).
- Sadece discovery + test_data'dan yazılıyor; test-writer canlı uygulamaya
  **hiç girmiyor**, kendi locator'ını uydurmuyor.
- `tests/conftest.py`: bu klasöre özel paylaşılan fixture'lar (örn. login akışı).

### `pages/` — Page Object Model
- `base_page.py`: genel, uygulamadan bağımsız locator/wait yardımcıları.
- `login_page.py`, `bsa_finder_page.py`: uygulamaya özel sayfa objeleri —
  discovery sırasında doğrulanan gerçek locator'ları içeriyor.
- Amaç: aynı sayfa elemanının locator'ı 10 farklı test dosyasında tekrar
  tekrar yazılmasın.

### `artifacts/execution/` — 3. adımın çıktısı
- `test-runner-agent`'ın testi gerçekten çalıştırdıktan sonra yazdığı
  makine-okunur sonuç (`CADM-LPM-2773-execution.json`): PASSED / FAILED / BLOCKED
  ve **hata sınıflandırması** (Application defect, Automation defect, Test data
  problem, Authorization problem, Environment problem, Test case ambiguity,
  Network problem, Unknown).
- Bu sınıflandırma önemli: "test kırmızı" demek yetmiyor, **neden kırmızı**
  olduğunu ayırt ediyoruz — uygulamanın kendisi mi bozuk, yoksa test kodu mu
  kırılgan, yoksa ortam mı (örn. credential eksik)?

### `artifacts/screenshots/` ve `artifacts/traces/` — sadece başarısızlıkta
- `conftest.py` (proje kökünde) her testte otomatik çalışan iki fixture içeriyor:
  - Trace her zaman başlatılır, ama test **geçerse silinir**, **başarısız olursa**
    `artifacts/traces/<test>.zip` olarak kaydedilir (Playwright Trace Viewer'da
    açılabilir — DOM snapshot + network + kaynak kod).
  - Screenshot sadece **başarısızlıkta** alınır, `artifacts/screenshots/<test>.png`.
- Amaç: başarılı koşumlarda gereksiz artifact birikmesin, ama bir şey kırıldığında
  debug için elimizde tam kanıt olsun.
- `artifacts/videos/` şu an tanımlı ama bağlı değil — henüz aktif değil (klasör
  hazır, kayıt mekanizması ileride eklenebilir).

### `reports/` — 4. adımın çıktısı, insan için son ürün
- `report-agent`'ın ürettiği okunabilir Markdown rapor (`CADM-LPM-2773-report.md`).
- Bu ajan **hiçbir şey çalıştırmıyor, hiçbir şey değiştirmiyor** — sadece yukarıdaki
  3 artifact'ı okuyup insan diline çeviriyor.
- Sunumda gösterilecek en "demo-friendly" dosya burası.

### `.claude/agents/` ve `.claude/commands/` — sistemin "beyni"
- Her ajanın (`discover-agent.md`, `test-writer-agent.md`, `test-runner-agent.md`,
  `report-agent.md`) ne yapabileceği, ne yapamayacağı kesin sınırlarla burada
  tanımlı — bu sınırlar prompt seviyesinde, kod seviyesinde değil, ama zincir
  bunlara sıkı sıkıya uyuyor.
- `automate-test-case.md`: orkestrasyon mantığının kendisi — hangi adımdan sonra
  ne doğrulanacak, ne zaman durulacak.

### `scripts/test_case_utils.py` — ortak altyapı
- Test case ID normalizasyonu (`CADM-LPM-2773` → `cadm_lpm_2773`), Markdown
  frontmatter parse, env var kontrolü. Tüm ajanlar ve `conftest.py` bunu paylaşıyor.

### `CLAUDE.md` — proje anayasası
- Tüm bu kuralların (Python-only, credential'ları asla hardcode etme, rastgele
  veri yasak, `time.sleep()` yasak, assertion zayıflatma yasak, hata
  sınıflandırması zorunlu) tek kaynağı. Her ajan buna uymak zorunda.

---

## 4. "Neden 4 ayrı ajan, tek ajan yapsa olmaz mıydı?"

Bilinçli bir tasarım kararı — **sorumluluk ayrımı**:

| Ajan | Yapar | Asla yapmaz |
|---|---|---|
| `discover-agent` | Canlı uygulamayı gezer, gerçek veri toplar | Test kodu yazmaz, test çalıştırmaz |
| `test-writer-agent` | Discovery'den kod üretir | Uygulamaya girmez, locator uydurmaz |
| `test-runner-agent` | Testi çalıştırır, otomasyon hatalarını düzeltir | Assertion'ı zayıflatmaz, uygulama hatasını gizlemez |
| `report-agent` | Var olan artifact'ları okur, rapor yazar | Uygulamayı açmaz, kod değiştirmez, tekrar test çalıştırmaz |

Bu ayrım sayesinde:
- Bir test-writer "hayali" bir locator uyduramaz — elinde sadece discovery'nin
  gözlemlediği gerçek veri var.
- Bir test-runner, testi geçirmek için assertion'ı zayıflatamaz — o yetkisi yok.
- Bir uygulama hatası (bug) ile bir otomasyon hatası (kırılgan locator) birbirine
  karışmıyor, çünkü sınıflandırma zorunlu.

---

## 5. Canlı demo için: `--from=run` kısayolu

Bir test case için discovery + yazım zaten yapıldıysa (yani `tests/test_<id>.py`
zaten var), her seferinde baştan keşfe gerek yok. Dün eklediğimiz kısayol:

```
/automate-test-case test_cases/CADM-LPM-2773.md --from=run
```

Bu, discovery ve test-writer adımlarını atlayıp doğrudan **çalıştır + raporla**
adımlarına gider — ama önce gerekli 3 dosyanın (discovery JSON, test_data JSON,
test dosyası) gerçekten var olduğunu doğruluyor; yoksa tam pipeline'a
yönlendiriyor, asla tahmin yürütmüyor.

**Demo senaryosu:** CADM-LPM-2773'ü bu şekilde çalıştırdık:
1. İlk denemede `.env` dosyasında `OPENSEARCH_USERNAME`/`PASSWORD` boştu →
   sistem testi **çalıştırmayı reddetti**, "Environment problem" diye
   sınıflandırıp `BLOCKED` raporu üretti. (Sahte bir PASSED/FAILED üretmedi.)
2. Credential'lar dolduruldu → aynı komut tekrar çalıştırıldı, 7 senaryo da
   `PASSED`, rapor otomatik güncellendi.

Bu, sistemin "asla tahmin yürütme, asla sahte sonuç üretme" ilkesinin canlı
kanıtı — sunumda vurgulanmaya değer bir nokta.

---

## 6. Kapanış — sunulacak temel mesajlar

1. **Ayrılmış sorumluluklar** → her ajanın net sınırı var, biri diğerinin işini
   yapamaz.
2. **Her şey diskte iz bırakıyor** → `artifacts/` altında discovery'den
   execution'a kadar her adımın kanıtı var, hiçbir şey "kara kutu" değil.
3. **Başarısızlık gizlenmiyor, sınıflandırılıyor** → uygulama hatası mı,
   otomasyon hatası mı, ortam sorunu mu — hep ayrı ayrı işaretleniyor.
4. **Tekrar çalıştırma ucuz** → `--from=run` ile keşif/yazım tekrarlanmadan
   sadece çalıştır+raporla yapılabiliyor.
