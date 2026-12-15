# Digital Twin Türkiye

Türkiye ekonomisi için küçük, deterministik bir makro simülasyon denemesi. Python ve FastAPI ile yazıldı.

Amaç: politika faizinin enflasyon, tüketim, yatırım, işsizlik ve kur üzerindeki etkisini yıl yıl izlemek.

> **Durum: v0.1, deneme aşamasında.** Katsayılar gerçek veriyle kalibre edilmedi ve başlangıç değerleri sabit yazılı.
> Sonuçlar ekonomik tahmin değildir.

## Bugün çalışanlar

- Yıllık adımlarla ilerleyen simülasyon motoru (`backend/app/simulation/`)
- Üç uç noktalı FastAPI servisi
- Simülasyon servisi için bir birim testi

| Uç nokta | Ne döner |
|---|---|
| `GET /health` | Servis durumu |
| `GET /simulate?years=10` | Yıl yıl simülasyon sonucu |
| `GET /real-data/latest` | Örnek (mock) başlangıç değerleri |

## Çalıştırma

Python 3.12 ile denendi.

```bash
git clone https://github.com/MKaganUlker/digital_twin_turkey
cd digital_twin_turkey/backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

```bash
curl "localhost:8000/simulate?years=6"
```

Etkileşimli API belgesi: `http://localhost:8000/docs`

Test (`backend/` içinde):

```bash
pip install pytest
python -m pytest
```

## Örnek çıktı

Başlangıç: 2023, faiz %42,5, enflasyon %52, USD/TRY 38. Faiz simülasyon boyunca sabit kalır.

| Yıl | GDP (milyar ₺) | Enflasyon | USD/TRY |
|---|---|---|---|
| 2024 | 18.724 | %35,1 | 42,67 |
| 2025 | 17.265 | %23,7 | 46,21 |
| 2026 | 16.374 | %16,0 | 48,79 |
| 2027 | 15.818 | %10,8 | 50,64 |
| 2028 | 15.474 | %7,3 | 51,93 |
| 2029 | 15.273 | %4,9 | 52,82 |

## Model

Her `step()` çağrısı bir yılı şu sırayla hesaplar:

1. Faiz enflasyonu düşürür.
2. Enflasyon tüketimi, faiz yatırımı azaltır.
3. GDP, tüketim ve yatırımın toplamından sabit bir çarpanla hesaplanır.
4. %20'nin üzerindeki enflasyon işsizliği artırır.
5. Enflasyon kura yansır.

Katsayılar: [`backend/app/simulation/parameters.py`](backend/app/simulation/parameters.py)

## Proje yapısı

```
backend/
  app/
    main.py          FastAPI uygulaması
    api/v1/          uç noktalar
    services/        simülasyon ve örnek veri servisleri
    simulation/      model ve katsayılar
    models/          durum ve şema sınıfları
    core/            ayar, log ve hata sınıfları
    repositories/    veri erişimi için boş iskelet
  tests/unit/        birim testi
```

Kök dizindeki `main.py`, `macro_model.py` ve benzeri dosyalar ilk sürümden kaldı ve bu haliyle çalışmaz. Şok ve senaryo
karşılaştırma uç noktaları yalnız orada, `backend/` sürümüne henüz taşınmadı. `schema.sql` de kullanılmayan bir taslak.

## Henüz yok

- Gerçek TCMB ve TÜİK verisi
- Faizi değiştirme, dışsal şok ve senaryo karşılaştırması (`backend/` içinde)
- Veritabanı kaydı
- Arayüz
- Docker kurulumu
