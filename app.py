"""
California Housing Price Prediction - Flask Web Application

Bu uygulama, eğitilmiş çoklu doğrusal regresyon modelini kullanarak
ev fiyatı tahmini yapar.

Yazar: Eren Ali Koca
Öğrenci No: 2212721021
"""

from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import os

# Flask uygulaması oluştur
app = Flask(__name__)

# Model ve scaler dosyalarının yolu
MODEL_PATH = 'house_price_model.pkl'
SCALER_PATH = 'scaler.pkl'
FEATURES_PATH = 'selected_features.pkl'

# Global değişkenler
model = None
scaler = None
selected_features = None


def load_model():
    """
    Eğitilmiş modeli, scaler'ı ve seçilen özellikleri yükler.

    Returns:
        tuple: (model, scaler, selected_features)
    """
    global model, scaler, selected_features

    try:
        # Model yükleme
        with open(MODEL_PATH, 'rb') as file:
            model = pickle.load(file)
        print(f"✓ Model başarıyla yüklendi: {MODEL_PATH}")

        # Scaler yükleme
        with open(SCALER_PATH, 'rb') as file:
            scaler = pickle.load(file)
        print(f"✓ Scaler başarıyla yüklendi: {SCALER_PATH}")

        # Seçilen öznitelikleri yükleme
        with open(FEATURES_PATH, 'rb') as file:
            selected_features = pickle.load(file)
        print(f"✓ Öznitelikler başarıyla yüklendi: {selected_features}")

        return True

    except FileNotFoundError as e:
        print(f"✗ Hata: Model dosyaları bulunamadı - {e}")
        print("Lütfen önce Jupyter Notebook'u çalıştırarak modeli eğitin.")
        return False
    except Exception as e:
        print(f"✗ Model yüklenirken hata oluştu: {e}")
        return False


@app.route('/')
def home():
    """
    Ana sayfa - Tahmin formu gösterir
    """
    if model is None:
        return render_template('error.html',
                             message="Model yüklenemedi. Lütfen önce Jupyter Notebook'u çalıştırın.")

    # Öznitelik açıklamaları
    feature_descriptions = {
        'MedInc': 'Medyan Gelir (yüz bin dolar)',
        'HouseAge': 'Evin Yaşı (yıl)',
        'AveRooms': 'Ortalama Oda Sayısı',
        'AveBedrms': 'Ortalama Yatak Odası Sayısı',
        'Population': 'Nüfus',
        'AveOccup': 'Ortalama Oturma Sayısı',
        'Latitude': 'Enlem',
        'Longitude': 'Boylam'
    }

    # Sadece seçilen özellikleri gönder
    features_to_display = {k: v for k, v in feature_descriptions.items() if k in selected_features}

    return render_template('index.html', features=features_to_display)


@app.route('/predict', methods=['POST'])
def predict():
    """
    POST isteği ile gelen verileri kullanarak tahmin yapar

    Returns:
        JSON: Tahmin sonucu ve detaylar
    """
    try:
        # Form verilerini al
        input_features = []
        input_dict = {}

        for feature in selected_features:
            value = float(request.form.get(feature, 0))
            input_features.append(value)
            input_dict[feature] = value

        # Numpy array'e çevir
        input_array = np.array(input_features).reshape(1, -1)

        # Veriyi ölçekle
        input_scaled = scaler.transform(input_array)

        # Tahmin yap
        prediction = model.predict(input_scaled)[0]

        # Tahmin sonucunu yüz bin dolara çevir
        prediction_dollars = prediction * 100000

        return jsonify({
            'success': True,
            'prediction': round(prediction, 4),
            'prediction_dollars': round(prediction_dollars, 2),
            'input_features': input_dict
        })

    except ValueError as e:
        return jsonify({
            'success': False,
            'error': f'Geçersiz veri girişi: {str(e)}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Tahmin yapılırken hata oluştu: {str(e)}'
        })


@app.route('/model-info')
def model_info():
    """
    Model hakkında bilgi döndürür
    """
    if model is None:
        return jsonify({'error': 'Model yüklenmedi'})

    return jsonify({
        'selected_features': selected_features,
        'n_features': len(selected_features),
        'model_type': 'Multiple Linear Regression',
        'coefficients': {feature: round(coef, 4)
                        for feature, coef in zip(selected_features, model.coef_)},
        'intercept': round(model.intercept_, 4)
    })


@app.route('/health')
def health():
    """
    Uygulama sağlık kontrolü
    """
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'scaler_loaded': scaler is not None,
        'features_loaded': selected_features is not None
    })


if __name__ == '__main__':
    # Uygulama başlatılırken modeli yükle
    print("=" * 60)
    print("🏠 California Housing Price Prediction API")
    print("=" * 60)

    if load_model():
        print(f"\n🚀 Flask uygulaması başlatılıyor...")
        print(f"📊 Kullanılan öznitelik sayısı: {len(selected_features)}")
        print(f"🔗 Uygulama adresi: http://127.0.0.1:5000")
        print("=" * 60)

        # Flask uygulamasını başlat
        # debug=True: Geliştirme modu (otomatik yenileme)
        # host='0.0.0.0': Tüm ağ arabirimlerinden erişim
        # port=5000: Port numarası
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("\n✗ Uygulama başlatılamadı!")
        print("Lütfen önce 'house_price_prediction.ipynb' dosyasını çalıştırın.")
