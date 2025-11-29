# ⚡ Hızlı Başlangıç Kılavuzu

## ⚠️ NumPy Versiyon Uyumsuzluğu Çözümü

Google Colab'da eğitilmiş modeller NumPy 1.x ile oluşturulmuş, ancak sisteminizde NumPy 2.x var.

### ✅ Çözüm 1: NumPy Downgrade (Hızlı)

```bash
pip install "numpy<2.0"
```

Sonra Flask'ı çalıştır:
```bash
python app_improved.py
```

---

### ✅ Çözüm 2: Yerel Ortamda Model Eğitimi (Önerilen)

#### Adım 1: Sanal Ortam Oluştur
```bash
# Sanal ortam oluştur
python -m venv venv

# Aktive et (Mac/Linux)
source venv/bin/activate

# veya Windows
venv\Scripts\activate
```

#### Adım 2: Kütüphaneleri Yükle
```bash
pip install pandas numpy matplotlib seaborn scikit-learn statsmodels scipy jupyter
```

#### Adım 3: Jupyter Notebook Çalıştır
```bash
jupyter notebook house_price_prediction_improved.ipynb
```

#### Adım 4: Tüm Hücreleri Çalıştır
- Kernel > Restart & Run All
- .pkl dosyaları otomatik oluşacak

#### Adım 5: Flask Çalıştır
```bash
pip install flask
python app_improved.py
```

---

## 🚀 Test Flask Uygulaması

### İyileştirilmiş Model
```bash
python app_improved.py
# http://127.0.0.1:5000
```

### Temel Model
```bash
python app.py
# http://127.0.0.1:5000
```

---

## 📋 Örnek Test Verileri

Flask arayüzünde test etmek için:

```
MedInc: 3.5
HouseAge: 25
AveRooms: 5.2
AveBedrms: 1.1
Population: 1200
AveOccup: 3.0
Latitude: 34.5
Longitude: -118.0
```

**Beklenen Tahmin:** ~$200,000-250,000

---

## 🐛 Sorun Giderme

### Problem: "Model dosyası bulunamadı"
**Çözüm:** Önce notebook'u çalıştırıp .pkl dosyalarını oluştur

### Problem: "ModuleNotFoundError"
**Çözüm:**
```bash
pip install -r requirements.txt
```

### Problem: "numpy.core.multiarray failed to import"
**Çözüm:**
```bash
pip install "numpy<2.0"
# veya
pip uninstall numpy
pip install numpy==1.24.3
```

### Problem: "Port 5000 already in use"
**Çözüm:**
```bash
# Mac/Linux
lsof -ti:5000 | xargs kill -9

# veya app.py'de portu değiştir
app.run(debug=True, host='0.0.0.0', port=5001)
```

---

## ✅ Kontrol Listesi

Çalıştırmadan önce:

- [ ] Python 3.8+ yüklü
- [ ] Kütüphaneler yüklü (`pip install -r requirements.txt`)
- [ ] .pkl dosyaları mevcut (4 adet)
  - [ ] house_price_model.pkl
  - [ ] scaler.pkl
  - [ ] selected_features.pkl
  - [ ] model_info.pkl
- [ ] NumPy uyumluluk sorunu çözüldü

---

## 🎯 Hangi Model Dosyası?

- **İyileştirilmiş Model (R² = 0.67):** `app_improved.py` + 4 .pkl dosyası
- **Temel Model (R² = 0.58):** `app.py` + 3 .pkl dosyası

---

**İyi çalışmalar!** 🚀

*Not: Herhangi bir sorun yaşarsanız IYILESTIRMELER.md ve CALISTIRMA_TALIMATI.md dosyalarına bakın.*
