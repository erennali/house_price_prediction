# 🚀 Projeyi Çalıştırma Talimatı

## Adım 1: Gerekli Kütüphaneleri Yükleyin

Terminalden aşağıdaki komutu çalıştırın:

```bash
pip install -r requirements.txt
```

## Adım 2: Jupyter Notebook'u Çalıştırın

### Google Colab'da Çalıştırma (Önerilen)

1. [Google Colab](https://colab.research.google.com/) adresine gidin
2. `house_price_prediction.ipynb` dosyasını yükleyin
3. `Runtime` > `Run all` seçeneğine tıklayın
4. Tüm hücreler çalıştırıldıktan sonra şu dosyalar oluşacaktır:
   - `house_price_model.pkl`
   - `scaler.pkl`
   - `selected_features.pkl`
5. Bu 3 dosyayı indirip proje klasörüne koyun

### Yerel Bilgisayarda Çalıştırma

```bash
jupyter notebook house_price_prediction.ipynb
```

1. Notebook açıldıktan sonra `Kernel` > `Restart & Run All` seçeneğine tıklayın
2. Tüm hücreler çalıştığında `.pkl` dosyaları otomatik oluşacaktır

## Adım 3: Model Dosyalarını Kontrol Edin

Proje klasöründe şu dosyaların bulunduğundan emin olun:

```
✅ house_price_model.pkl
✅ scaler.pkl
✅ selected_features.pkl
```

## Adım 4: Flask Uygulamasını Başlatın

Terminalde aşağıdaki komutu çalıştırın:

```bash
python app.py
```

Şu çıktıyı görmelisiniz:

```
============================================================
🏠 California Housing Price Prediction API
============================================================
✓ Model başarıyla yüklendi: house_price_model.pkl
✓ Scaler başarıyla yüklendi: scaler.pkl
✓ Öznitelikler başarıyla yüklendi: [...]

🚀 Flask uygulaması başlatılıyor...
📊 Kullanılan öznitelik sayısı: X
🔗 Uygulama adresi: http://127.0.0.1:5000
============================================================
```

## Adım 5: Web Arayüzünü Açın

Tarayıcınızda şu adresi açın:

```
http://127.0.0.1:5000
```

## Adım 6: Tahmin Yapın

1. Formdaki tüm alanları doldurun
2. "Fiyat Tahmini Yap" butonuna tıklayın
3. Tahmin sonucu ekranda görünecektir

## ⚠️ Yaygın Hatalar ve Çözümleri

### Hata: "Model dosyaları bulunamadı"

**Çözüm:** Jupyter Notebook'u çalıştırıp model dosyalarını oluşturun.

### Hata: "ModuleNotFoundError: No module named 'flask'"

**Çözüm:** Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

### Hata: "Address already in use"

**Çözüm:** Port 5000 kullanımda. app.py'de portu değiştirin veya kullanımdaki uygulamayı kapatın.

## 📝 Test Değerleri

Sistemi test etmek için örnek değerler:

- **MedInc**: 3.5
- **HouseAge**: 25.0
- **AveRooms**: 5.2
- **AveBedrms**: 1.1
- **Population**: 1200
- **AveOccup**: 3.0
- **Latitude**: 34.5
- **Longitude**: -118.0

## 🎯 Beklenen Sonuç

Yukarıdaki değerlerle tahmin yaptığınızda, yaklaşık 2-3 yüz bin dolar aralığında bir ev fiyatı tahmini almalısınız.

## 📞 Sorun mu Yaşıyorsunuz?

1. Tüm `.pkl` dosyalarının oluşturulduğundan emin olun
2. Kütüphanelerin en son versiyonlarını yüklediğinizden emin olun
3. Python 3.8 veya üzeri kullandığınızdan emin olun

---

**İyi Çalışmalar!** 🎓
