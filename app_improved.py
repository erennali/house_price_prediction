"""
California Housing Price Prediction - Flask Web Application (İyileştirilmiş)

Bu uygulama, iyileştirilmiş çoklu doğrusal regresyon modelini kullanarak
ev fiyatı tahmini yapar.

İyileştirmeler:
- Feature Engineering
- Outlier Removal
- Log Transformation

Yazar: Eren Ali Koca
Öğrenci No: 2212721021
"""

from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
import os

# Flask uygulaması oluştur
app = Flask(__name__)

# Model dosyalarının yolu
MODEL_PATH = 'house_price_model.pkl'
SCALER_PATH = 'scaler.pkl'
MODEL_INFO_PATH = 'model_info.pkl'

# Global değişkenler
model = None
scaler = None
model_info = None


def load_model():
    """
    Eğitilmiş modeli, scaler'ı ve model bilgilerini yükler.
    """
    global model, scaler, model_info

    try:
        # Model yükleme
        with open(MODEL_PATH, 'rb') as file:
            model = pickle.load(file)
        print(f"✓ Model başarıyla yüklendi: {MODEL_PATH}")

        # Scaler yükleme
        with open(SCALER_PATH, 'rb') as file:
            scaler = pickle.load(file)
        print(f"✓ Scaler başarıyla yüklendi: {SCALER_PATH}")

        # Model bilgilerini yükleme
        with open(MODEL_INFO_PATH, 'rb') as file:
            model_info = pickle.load(file)
        print(f"✓ Model bilgileri yüklendi: {model_info['selected_features']}")
        print(f"✓ Log Transform: {model_info['use_log_transform']}")
        print(f"✓ Model R² Score: {model_info['r2_score']:.4f}")

        return True

    except FileNotFoundError as e:
        print(f"✗ Hata: Model dosyaları bulunamadı - {e}")
        print("Lütfen önce 'house_price_prediction_improved.ipynb' dosyasını çalıştırın.")
        return False
    except Exception as e:
        print(f"✗ Model yüklenirken hata oluştu: {e}")
        return False


def create_engineered_features(input_data):
    """
    Feature engineering: Yeni öznitelikler türetir

    Args:
        input_data (dict): Kullanıcıdan gelen veriler

    Returns:
        dict: Türetilmiş öznitelikler eklenmiş veri
    """
    # Yeni öznitelikler hesapla
    if 'AveRooms' in input_data and 'AveOccup' in input_data and input_data['AveOccup'] != 0:
        input_data['RoomsPerHousehold'] = input_data['AveRooms'] / input_data['AveOccup']

    if 'AveBedrms' in input_data and 'AveRooms' in input_data and input_data['AveRooms'] != 0:
        input_data['BedroomRatio'] = input_data['AveBedrms'] / input_data['AveRooms']

    if 'Population' in input_data and 'AveOccup' in input_data and input_data['AveOccup'] != 0:
        input_data['PopulationPerHousehold'] = input_data['Population'] / input_data['AveOccup']

    return input_data


@app.route('/')
def home():
    """
    Ana sayfa - Tahmin formu gösterir
    """
    if model is None:
        return render_template('error.html',
                             message="Model yüklenemedi. Lütfen önce İyileştirilmiş Notebook'u çalıştırın.")

    # Tüm olası öznitelikler (feature engineering öncesi) - min/max ve örnek değerlerle
    base_features = {
        'MedInc': {'label': 'Medyan Gelir (0-15)', 'min': 0, 'max': 15, 'placeholder': '3.5'},
        'HouseAge': {'label': 'Evin Yaşı (1-52 yıl)', 'min': 1, 'max': 52, 'placeholder': '25'},
        'AveRooms': {'label': 'Ortalama Oda Sayısı (1-10)', 'min': 1, 'max': 10, 'placeholder': '5.2'},
        'AveBedrms': {'label': 'Ortalama Yatak Odası (0.5-3)', 'min': 0.5, 'max': 3, 'placeholder': '1.1'},
        'Population': {'label': 'Nüfus (100-5000)', 'min': 100, 'max': 5000, 'placeholder': '1200'},
        'AveOccup': {'label': 'Ortalama Oturma Sayısı (1-6)', 'min': 1, 'max': 6, 'placeholder': '3.0'},
        'Latitude': {'label': 'Enlem (32-42)', 'min': 32, 'max': 42, 'placeholder': '34.5'},
        'Longitude': {'label': 'Boylam (-125 - -114)', 'min': -125, 'max': -114, 'placeholder': '-118.0'}
    }

    # Model tarafından kullanılan öznitelikleri belirle
    selected_features = model_info['selected_features']

    # Base features'dan seçilenleri al
    features_to_display = {}
    for feature in base_features:
        # Engineered features değilse ekle
        if feature in selected_features or \
           'RoomsPerHousehold' in selected_features or \
           'BedroomRatio' in selected_features or \
           'PopulationPerHousehold' in selected_features:
            features_to_display[feature] = base_features[feature]

    return render_template('index_improved.html',
                         features=features_to_display,
                         model_r2=model_info['r2_score'],
                         model_mae=model_info['mae'],
                         use_log=model_info['use_log_transform'])


@app.route('/predict', methods=['POST'])
def predict():
    """
    POST isteği ile gelen verileri kullanarak tahmin yapar
    """
    try:
        # Form verilerini al
        input_dict = {}
        for key in request.form:
            input_dict[key] = float(request.form.get(key, 0))

        # Feature engineering uygula
        input_dict = create_engineered_features(input_dict)

        # Sadece modelin ihtiyaç duyduğu özellikleri al
        input_features = []
        for feature in model_info['selected_features']:
            if feature not in input_dict:
                return jsonify({
                    'success': False,
                    'error': f'Eksik öznitelik: {feature}'
                })
            input_features.append(input_dict[feature])

        # Numpy array'e çevir
        input_array = np.array(input_features).reshape(1, -1)

        # Veriyi ölçekle
        input_scaled = scaler.transform(input_array)

        # Tahmin yap (log scale'de)
        prediction_log = model.predict(input_scaled)[0]

        # Log transformation kullanıldıysa, geri dönüştür
        if model_info['use_log_transform']:
            prediction = np.expm1(prediction_log)  # exp(x) - 1
        else:
            prediction = prediction_log

        # Tahmin sonucunu yüz bin dolara çevir
        prediction_dollars = prediction * 100000

        return jsonify({
            'success': True,
            'prediction': round(prediction, 4),
            'prediction_dollars': round(prediction_dollars, 2),
            'input_features': {k: round(v, 4) for k, v in input_dict.items()},
            'selected_features': model_info['selected_features'],
            'use_log_transform': model_info['use_log_transform']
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
def model_info_route():
    """
    Model hakkında detaylı bilgi döndürür
    """
    if model is None:
        return jsonify({'error': 'Model yüklenmedi'})

    return jsonify({
        'selected_features': model_info['selected_features'],
        'n_features': len(model_info['selected_features']),
        'model_type': 'Multiple Linear Regression (Improved)',
        'use_log_transform': model_info['use_log_transform'],
        'performance': {
            'r2_score': round(model_info['r2_score'], 4),
            'mae': round(model_info['mae'], 4),
            'rmse': round(model_info['rmse'], 4)
        },
        'coefficients': {feature: round(coef, 4)
                        for feature, coef in zip(model_info['selected_features'], model.coef_)},
        'intercept': round(model.intercept_, 4),
        'improvements': [
            'Feature Engineering',
            'Outlier Removal',
            'Log Transformation'
        ]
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
        'model_info_loaded': model_info is not None,
        'version': 'improved'
    })


if __name__ == '__main__':
    # Uygulama başlatılırken modeli yükle
    print("=" * 70)
    print("🏠 California Housing Price Prediction API (İYİLEŞTİRİLMİŞ)")
    print("=" * 70)

    if load_model():
        print(f"\n🚀 Flask uygulaması başlatılıyor...")
        print(f"📊 Kullanılan öznitelik sayısı: {len(model_info['selected_features'])}")
        print(f"📈 Model R² Score: {model_info['r2_score']:.4f}")
        print(f"🔬 Log Transform: {'Evet' if model_info['use_log_transform'] else 'Hayır'}")
        print(f"🔗 Uygulama adresi: http://127.0.0.1:5001")
        print("=" * 70)

        app.run(debug=True, host='0.0.0.0', port=5001)
    else:
        print("\n✗ Uygulama başlatılamadı!")
        print("Lütfen önce 'house_price_prediction_improved.ipynb' dosyasını çalıştırın.")
