# 🏠 California Housing Price Prediction

Çoklu Doğrusal Regresyon (Multiple Linear Regression) kullanılarak California'daki ev fiyatlarını tahmin eden makine öğrenmesi projesi.

## 📋 Proje Bilgileri

- **Ders:** BLG-407 Makine Öğrenmesi
- **Öğrenci:** Eren Ali Koca
- **Öğrenci No:** 2212721021
- **GitHub:** [@erennali](https://github.com/erennali)

---

![alt text](<Ekran Resmi 2025-11-29 14.18.55.png>)

## 🚀 Proje Versiyonları

Bu proje **iki farklı versiyon** içermektedir:

### 📘 Versiyon 1: Temel Model

- **Notebook:** `house_price_prediction.ipynb`
- **Flask App:** `app.py` + `templates/index.html`
- **R² Score:** 0.5757
- **MAE:** $53,320
- **RMSE:** $74,560
- **Öznitelik Sayısı:** 7

### 🚀 Versiyon 2: İyileştirilmiş Model (ÖNERİLEN)

- **Notebook:** `house_price_prediction_improved.ipynb`
- **Flask App:** `app_improved.py` + `templates/index_improved.html`
- **R² Score:** 0.6707 ✨
- **MAE:** $42,628 ✨
- **RMSE:** $60,664 ✨
- **Öznitelik Sayısı:** 8
- **İyileştirmeler:**
  - ✅ Feature Engineering (3 yeni öznitelik)
  - ✅ Outlier Removal (IQR yöntemi)
  - ✅ Log Transformation (hedef değişken)
  - ✅ Backward Elimination

**🎯 Performans İyileştirmesi: %16.50 artış!**

---

## 📊 Model Performansı Karşılaştırması

| Metrik          | Temel Model | İyileştirilmiş Model | İyileşme     |
| --------------- | ----------- | -------------------- | ------------ |
| **R² Score**    | 0.5757      | **0.6707**           | +16.50%      |
| **MAE**         | $53,320     | **$42,628**          | -$10,692     |
| **RMSE**        | $74,560     | **$60,664**          | -$13,896     |
| **Overfitting** | 0.0368      | **0.0209**           | Daha az      |
| **Veri Boyutu** | 20,640      | 15,790               | Temizlendi   |
| **Öznitelik**   | 7           | 8 (3 türetilmiş)     | Feature Eng. |

---

## 🎯 Özellikler

### Ortak Özellikler (Her İki Model)

- ✅ Veri ön işleme (kayıp veri analizi, veri ölçekleme)
- ✅ Backward Elimination ile öznitelik seçimi
- ✅ Çoklu doğrusal regresyon modeli
- ✅ Model değerlendirme (R², MAE, MSE, RMSE)
- ✅ Model kaydetme (pickle)
- ✅ Flask web uygulaması
- ✅ Kullanıcı dostu arayüz
- ✅ Gerçek zamanlı tahmin

### Ekstra Özellikler (İyileştirilmiş Model)

- 🆕 **Feature Engineering** - Yeni öznitelikler türetme
- 🆕 **Outlier Removal** - Aykırı değer temizliği
- 🆕 **Log Transformation** - Dağılım normalleştirme
- 🆕 **model_info.pkl** - Model metadata dosyası

---

## 📁 Proje Dosya Yapısı

```
Makine Öğrenmesi 3/
│
├── 📘 TEMEL MODEL (R² = 0.58)
│   ├── house_price_prediction.ipynb      # Temel notebook
│   ├── app.py                            # Temel Flask uygulaması
│   └── templates/index.html              # Temel HTML arayüz
│
├── 🚀 İYİLEŞTİRİLMİŞ MODEL (R² = 0.67) - ÖNERİLEN
│   ├── house_price_prediction_improved.ipynb  # İyileştirilmiş notebook
│   ├── app_improved.py                        # İyileştirilmiş Flask
│   ├── templates/index_improved.html          # İyileştirilmiş arayüz
│   └── model_info.pkl                         # Model metadata (YENİ)
│
├── 📦 MODEL DOSYALARI (Ortak - Son Eğitimden)
│   ├── house_price_model.pkl             # Eğitilmiş model
│   ├── scaler.pkl                        # StandardScaler
│   └── selected_features.pkl             # Seçilen öznitelikler
│
├── 📄 DOKÜMANTASYON
│   ├── README.md                         # Bu dosya
│   ├── IYILESTIRMELER.md                 # Detaylı iyileştirme raporu
│   ├── CALISTIRMA_TALIMATI.md           # Adım adım kılavuz
│   └── requirements.txt                  # Python bağımlılıkları
│
├── 🎨 TEMPLATES
│   ├── index.html                        # Temel arayüz
│   ├── index_improved.html               # İyileştirilmiş arayüz
│   └── error.html                        # Hata sayfası
│
└── 📂 STATIC
    ├── css/                              # CSS dosyaları (opsiyonel)
    └── js/                               # JavaScript dosyaları (opsiyonel)
```

---

## 🔧 Kurulum

### Gereksinimler

```bash
Python 3.8+
```

### Kütüphaneler

```bash
pip install -r requirements.txt
```

veya manuel:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn statsmodels flask scipy
```

---

## 🚀 Kullanım

### Seçenek 1: Temel Model

#### 1. Model Eğitimi

```bash
# Google Colab veya Jupyter Notebook
jupyter notebook house_price_prediction.ipynb
# Tüm hücreleri çalıştır
```

#### 2. Flask Uygulaması

```bash
python app.py
# http://127.0.0.1:5000 (veya 5001 port çakışması varsa)
```

---

### Seçenek 2: İyileştirilmiş Model (ÖNERİLEN) ⭐

#### 1. Model Eğitimi

```bash
# Google Colab'da veya Jupyter Notebook
jupyter notebook house_price_prediction_improved.ipynb
# Tüm hücreleri çalıştır
```

**Oluşacak Dosyalar:**

- ✅ `house_price_model.pkl`
- ✅ `scaler.pkl`
- ✅ `selected_features.pkl`
- ✅ `model_info.pkl` (YENİ - log transform bilgisi)

#### 2. Flask Uygulaması

```bash
python app_improved.py
# http://127.0.0.1:5001 (port 5000 macOS AirPlay ile çakışıyor)
```

**⚠️ ÖNEMLİ:** İyileştirilmiş modeli kullanıyorsanız `app_improved.py` çalıştırmalısınız, çünkü:

- Log transformation desteği var
- Feature engineering otomatik hesaplanıyor
- `model_info.pkl` dosyasını okuyor

---

## 📈 Veri Seti Hakkında

**California Housing Dataset:**

- **Kaynak:** scikit-learn datasets
- **Başlangıç Örneklem:** 20,640
- **İyileştirilmiş Model (temizlenmiş):** 15,790 (outlier removal)
- **Hedef Değişken:** Median House Value (Medyan Ev Değeri)

### Orijinal Öznitelikler (8 adet):

1. **MedInc**: Medyan gelir (0-15)
2. **HouseAge**: Evin yaşı (1-52 yıl)
3. **AveRooms**: Ortalama oda sayısı
4. **AveBedrms**: Ortalama yatak odası sayısı
5. **Population**: Nüfus
6. **AveOccup**: Ortalama oturma sayısı
7. **Latitude**: Enlem (32-42)
8. **Longitude**: Boylam (-125 - -114)

### Türetilmiş Öznitelikler (İyileştirilmiş Model - 3 adet):

9. **RoomsPerHousehold**: Hane başına oda sayısı (AveRooms / AveOccup)
10. **BedroomRatio**: Yatak odası oranı (AveBedrms / AveRooms)
11. **PopulationPerHousehold**: Hane başına kişi sayısı (Population / AveOccup)

### Backward Elimination Sonucu:

**Temel Model (7 öznitelik):**

- MedInc, HouseAge, AveRooms, AveBedrms, AveOccup, Latitude, Longitude

**İyileştirilmiş Model (8 öznitelik):**

- MedInc, HouseAge, Population, Latitude, Longitude, RoomsPerHousehold, BedroomRatio, PopulationPerHousehold

---

## 🔬 Metodoloji

### Temel Model Süreci

1. **Veri Yükleme**

   - California Housing Dataset (sklearn)

2. **Veri Ön İşleme**

   - Kayıp veri kontrolü (0 eksik değer)
   - Kategorik veri kontrolü (tümü sayısal)
   - StandardScaler ile ölçekleme

3. **Backward Elimination**

   - Statsmodels OLS
   - p-value > 0.05 olanlar elenir
   - Population özniteliği çıkarıldı

4. **Model Eğitimi**

   - Train-Test split (80-20)
   - Linear Regression
   - 7 öznitelik kullanıldı

5. **Değerlendirme**
   - R² = 0.5757
   - MAE = 0.5332
   - RMSE = 0.7456

---

### İyileştirilmiş Model Süreci

1. **Veri Yükleme**

   - California Housing Dataset (sklearn)

2. **Feature Engineering** 🆕

   - 3 yeni öznitelik türetildi
   - RoomsPerHousehold, BedroomRatio, PopulationPerHousehold

3. **Outlier Removal** 🆕

   - IQR yöntemi (Interquartile Range)
   - 4,850 aykırı değer temizlendi (%23.5)
   - 20,640 → 15,790 satır

4. **Veri Ön İşleme**

   - Kayıp veri kontrolü
   - StandardScaler ile ölçekleme

5. **Log Transformation** 🆕

   - Hedef değişkene uygulandı
   - Skewness: 1.1 → 0.28
   - Dağılım normalleştirildi

6. **Backward Elimination**

   - 11 öznitelik → 8 öznitelik
   - AveRooms, AveOccup, AveBedrms çıkarıldı

7. **Model Eğitimi**

   - Linear Regression
   - 8 öznitelik kullanıldı

8. **Değerlendirme**
   - R² = 0.6707 (+16.50%)
   - MAE = 0.4263 (-20%)
   - RMSE = 0.6066 (-18.6%)

---

## 🌐 API Endpoints

### Temel Model (`app.py`)

#### `GET /`

Ana sayfa - Tahmin formu

#### `POST /predict`

```json
// Request
{
  "MedInc": 3.5,
  "HouseAge": 25.0,
  "AveRooms": 5.2,
  "AveBedrms": 1.1,
  "AveOccup": 3.0,
  "Latitude": 34.5,
  "Longitude": -118.0
}

// Response
{
  "success": true,
  "prediction": 2.5,
  "prediction_dollars": 250000.0
}
```

#### `GET /model-info`

Model bilgileri

#### `GET /health`

Sağlık kontrolü

---

### İyileştirilmiş Model (`app_improved.py`)

Aynı endpoint'ler + ek özellikler:

#### `POST /predict`

```json
// Response (Ek Bilgiler)
{
  "success": true,
  "prediction": 2.5,
  "prediction_dollars": 250000.0,
  "input_features": {
    "MedInc": 3.5,
    "RoomsPerHousehold": 1.73,  // Otomatik hesaplanır
    "BedroomRatio": 0.21,       // Otomatik hesaplanır
    "PopulationPerHousehold": 400  // Otomatik hesaplanır
  },
  "selected_features": [...],
  "use_log_transform": true
}
```

#### `GET /model-info`

```json
{
  "model_type": "Multiple Linear Regression (Improved)",
  "use_log_transform": true,
  "performance": {
    "r2_score": 0.6707,
    "mae": 0.4263,
    "rmse": 0.6066
  },
  "improvements": [
    "Feature Engineering",
    "Outlier Removal",
    "Log Transformation"
  ]
}
```

---

## 🛠️ Teknolojiler

- **Python 3.8+**
- **Pandas** - Veri manipülasyonu
- **NumPy** - Sayısal hesaplamalar
- **Scikit-learn** - Makine öğrenmesi
- **Statsmodels** - İstatistiksel analiz (Backward Elimination)
- **SciPy** - Bilimsel hesaplamalar (Q-Q plot)
- **Matplotlib & Seaborn** - Veri görselleştirme
- **Flask** - Web framework
- **Pickle** - Model serileştirme

---

## 📊 İyileştirme Detayları

Detaylı iyileştirme analizi için: **[IYILESTIRMELER.md](IYILESTIRMELER.md)**

### Özet İyileştirmeler:

1. **Feature Engineering (+0.03-0.05 R²)**

   - Yeni öznitelikler modele anlamlı bilgi kattı
   - Ev kalitesi ve yoğunluk hakkında daha iyi tahmin

2. **Outlier Removal (+0.02-0.03 R²)**

   - Gürültü azaltıldı
   - Model daha tutarlı tahminler yapıyor

3. **Log Transformation (+0.03-0.05 R²)**
   - Dağılım normalleşti
   - Extreme değerler daha iyi işleniyor

**Toplam: +0.095 R² artışı (%16.50)**

---

## 📝 Önemli Notlar

### Genel

- Model eğitimi Google Colab'da çalıştırılabilir
- Backward Elimination sonuçları `selected_features.pkl`'de saklanır
- Flask uygulaması development mode'da çalışır (`debug=True`)
- Production için Gunicorn veya uWSGI kullanın

### İyileştirilmiş Model İçin

- **⚠️ Log Transformation:** Tahminler `np.expm1()` ile geri dönüştürülür
- **⚠️ Feature Engineering:** Flask otomatik olarak türetilmiş özellikleri hesaplar
- **⚠️ Model Dosyaları:** 4 adet .pkl dosyası gereklidir (model, scaler, features, info)

---

## 🎓 Proje Gereksinimleri Kontrol Listesi

### Temel Gereksinimler

- [x] Veri ön işleme (kayıp veri, kategorik veri, ölçekleme)
- [x] Backward Elimination ile öznitelik seçimi
- [x] Çoklu doğrusal regresyon modeli
- [x] Model değerlendirme (R², MAE, MSE)
- [x] Model kaydetme (.pkl)
- [x] Flask web uygulaması
- [x] HTML template ve form
- [x] Jupyter Notebook (.ipynb)
- [x] README.md dokümantasyonu
- [x] GitHub'a yükleme

### Bonus Özellikler (İyileştirilmiş Model)

- [x] Feature Engineering
- [x] Outlier Removal (IQR)
- [x] Log Transformation
- [x] İki model versiyonu karşılaştırması
- [x] Detaylı dokümantasyon
- [x] Model iyileştirme raporu

---

## 🤝 Katkıda Bulunma

Bu proje BLG-407 Makine Öğrenmesi dersi için hazırlanmıştır.

---

## 📜 Lisans

Bu proje eğitim amaçlıdır ve MIT lisansı altında paylaşılmaktadır.

---

## 📧 İletişim

- **Öğrenci:** Eren Ali Koca
- **Öğrenci No:** 2212721021
- **GitHub:** [@erennali](https://github.com/erennali)
- **Ders:** BLG-407 Makine Öğrenmesi

---

## 🏆 Başarılar

- ✅ İki farklı model versiyonu geliştirildi
- ✅ %16.50 performans iyileştirmesi sağlandı
- ✅ Profesyonel veri bilimi teknikleri uygulandı
- ✅ Tam dokümantasyon ve kod açıklamaları
- ✅ Kullanıcı dostu web arayüzü

---

**⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!**

---

_Bu proje Eren Ali Koca tarafından BLG-407 Makine Öğrenmesi dersi kapsamında geliştirilmiştir._

**Son Güncelleme:** 29 Kasım 2025
